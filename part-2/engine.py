"""Run DAX against the Insurance model that is open in Power BI Desktop.

    from engine import run_dax
    run_dax('EVALUATE ROW("Policies", [Policy Count])')
    -> {"columns": ["[Policies]"], "rows": [[3000]]}

    python engine.py "EVALUATE ..."        prints the same thing as JSON
    python engine.py --port                prints the port of the model

- Column names are the engine's own: Policy[Policy Number], [Total Premium].
- Values are plain Python: None for blank, bool, int, float, str. Dates are ISO text,
  "2019-06-01", or "2019-06-01T13:45:00" when there is a time of day.
- A query that fails raises DaxError with the engine's own message.
  A query that runs too long raises DaxTimeout (a kind of DaxError).
- Every call opens its own connection, so threads and processes can call at once.
- Only queries are sent. Commands that could change the model (JSON or XML) are refused.
"""
import datetime
import json
import os
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "lib")
# The model is recognised by these tables, not by its port or file name.
SIGNATURE = {"Insurance Measures", "Coverage Year", "Policy Holder", "Insured Location"}

_lock = threading.Lock()
_port = None
_adomd = None


class DaxError(RuntimeError):
    """The engine refused or failed the query. The text is the engine's own message."""


class DaxTimeout(DaxError):
    """The query ran longer than the timeout and was cancelled."""


class ModelNotFound(RuntimeError):
    """The Insurance model is not open in Power BI Desktop, or it has no engine yet."""


def _client():
    """Load the .NET client library once per process."""
    global _adomd
    with _lock:
        if _adomd is None:
            from pythonnet import load
            load("coreclr", runtime_config=os.path.join(LIB, "engine.runtimeconfig.json"))
            import clr
            sys.path.append(LIB)
            clr.AddReference(os.path.join(LIB, "Microsoft.AnalysisServices.AdomdClient.dll"))
            import Microsoft.AnalysisServices.AdomdClient as client
            _adomd = client
        return _adomd


def _candidate_ports():
    """Every local port on which an Analysis Services engine listens."""
    import psutil
    ports = set()
    for proc in psutil.process_iter(["name"]):
        if (proc.info["name"] or "").lower() != "msmdsrv.exe":
            continue
        try:
            for conn in proc.net_connections(kind="tcp"):
                if conn.status == psutil.CONN_LISTEN:
                    ports.add(conn.laddr.port)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return sorted(ports)


def _plain(value):
    if value is None:
        return None
    if isinstance(value, (bool, int, float, str)):
        return value
    kind = value.GetType().FullName
    if kind == "System.DBNull":
        return None
    if kind == "System.DateTime":
        d = datetime.datetime(value.Year, value.Month, value.Day, value.Hour, value.Minute, value.Second)
        return d.date().isoformat() if d.time() == datetime.time(0) else d.isoformat()
    if kind == "System.Decimal":
        from System import Decimal
        return float(Decimal.ToDouble(value))
    return str(value.ToString())


def _execute(port, query, timeout):
    client = _client()
    # Connect Timeout is for opening the connection, CommandTimeout for the query.
    conn = client.AdomdConnection(f"Data Source=localhost:{port};Connect Timeout=10;")
    try:
        conn.Open()
        cmd = client.AdomdCommand(query, conn)
        cmd.CommandTimeout = max(1, int(timeout))
        reader = cmd.ExecuteReader()
        try:
            width = reader.FieldCount
            columns = [str(reader.GetName(i)) for i in range(width)]
            rows = []
            while reader.Read():
                rows.append([None if reader.IsDBNull(i) else _plain(reader.GetValue(i)) for i in range(width)])
            return {"columns": columns, "rows": rows}
        finally:
            reader.Close()
    finally:
        conn.Dispose()


def find_port(refresh=False):
    """Port of the Insurance model. Looked up once per process, and again if Desktop restarts."""
    global _port
    if _port is not None and not refresh:
        return _port
    _client()
    for port in _candidate_ports():
        try:
            names = {r[0] for r in _execute(port, "SELECT [Name] FROM $SYSTEM.TMSCHEMA_TABLES", 10)["rows"]}
        except Exception:
            continue
        if SIGNATURE <= names:
            _port = port
            return port
    _port = None
    raise ModelNotFound("The Insurance model is not open in Power BI Desktop. Open model/Insurance.pbip first.")


def run_dax(dax, timeout=30):
    """Run one query and return {"columns": [...], "rows": [[...], ...]}."""
    if not isinstance(dax, str) or not dax.strip():
        raise DaxError("The query is empty.")
    if dax.lstrip("\ufeff \t\r\n")[:1] in "{<":
        raise DaxError("Only DAX queries are allowed here. This looks like a command.")
    client = _client()
    for attempt in (1, 2):
        port = find_port(refresh=attempt == 2)
        try:
            return _execute(port, dax, timeout)
        except client.AdomdErrorResponseException as e:
            message = str(e.Message).strip()
            low = message.lower()
            if "request timed out" in low or "timeout value:" in low:
                raise DaxTimeout(f"The query ran longer than {timeout} seconds. {message}") from None
            raise DaxError(message) from None
        except client.AdomdConnectionException as e:
            # Desktop may have been closed and opened again on another port. Look once more.
            if attempt == 2:
                raise DaxError(str(e.Message).strip()) from None
        except client.AdomdException as e:
            raise DaxError(str(e.Message).strip()) from None


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if argv[1] == "--port":
            print(find_port())
        else:
            query = sys.stdin.read() if argv[1] == "-" else argv[1]
            print(json.dumps(run_dax(query), ensure_ascii=False))
        return 0
    except (DaxError, ModelNotFound) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

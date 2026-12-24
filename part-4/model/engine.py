"""Run DAX against the extended Insurance model of Part 4 that is open in Power BI Desktop.

    from engine import run, date_columns
    run('EVALUATE ROW("Policies", [Policy Count])')
    -> {"columns": ["[Policies]"], "rows": [[3000]]}

    python engine.py "EVALUATE ..."     prints the same thing as JSON
    python engine.py --port             prints the port of the model
    python engine.py --dates            prints the visible date and year columns

- The original of Part 2 may be open at the same time. This model is recognised by an annotation inside it
  (Pilot_Model = Insurance part 4), never by port, window or file name.
- Column names are the engine's own: Policy[Policy Number], [Total Premium].
- Values are plain Python: None for blank, bool, int, float, str. Dates are ISO text, "2019-06-01",
  or "2019-06-01T13:45:00" when there is a time of day.
- A query that fails raises DaxError with the engine's own message. A query that runs longer than 30 seconds,
  reading the rows included, is cancelled and raises DaxTimeout (a kind of DaxError).
- Every call opens its own connection, so many threads can call at once.
- Only queries are sent. Commands that could change the model (JSON or XML) are refused.
"""
import datetime
import json
import os
import re
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.abspath(os.path.join(HERE, "..", "..", "part-2", "lib"))   # the .NET client library of Part 2
MARK = "Insurance part 4"
NOT_OPEN = "The Insurance model of Part 4 is not open in Power BI Desktop. Open 'part-4/model/Insurance Part 4.pbip' first."
YEAR = re.compile(r"^(19|20)\d\d(-\d\d)?$")

_lock = threading.RLock()
_port = None
_adomd = None
_dates = None


class DaxError(RuntimeError):
    """The engine refused or failed the query. The text is the engine's own message."""


class DaxTimeout(DaxError):
    """The query ran longer than the timeout and was cancelled."""


class ModelNotFound(RuntimeError):
    """The model of Part 4 is not open in Power BI Desktop, or it has no engine yet."""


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
    end = time.monotonic() + timeout
    # Connect Timeout is for opening the connection, CommandTimeout for the query. The loop below watches the reading.
    conn = client.AdomdConnection(f"Data Source=localhost:{port};Connect Timeout=10;")
    try:
        conn.Open()
        cmd = client.AdomdCommand(query, conn)
        cmd.CommandTimeout = max(1, int(timeout))
        reader = cmd.ExecuteReader()
        width = reader.FieldCount
        columns = [str(reader.GetName(i)) for i in range(width)]
        rows = []
        while reader.Read():
            rows.append([None if reader.IsDBNull(i) else _plain(reader.GetValue(i)) for i in range(width)])
            if time.monotonic() > end:
                cmd.Cancel()
                raise DaxTimeout(f"The query ran longer than {timeout} seconds. It was still returning rows after {len(rows):,} of them.")
        reader.Close()
        return {"columns": columns, "rows": rows}
    finally:
        conn.Dispose()


def _is_ours(port):
    try:
        found = _execute(port, "SELECT [Value] FROM $SYSTEM.TMSCHEMA_ANNOTATIONS WHERE [Name] = 'Pilot_Model'", 10)
    except Exception:
        return False
    return any(row[0] == MARK for row in found["rows"])


def find_port(stale=None):
    """Port of the model of Part 4. Looked up once per process, and again when a call says that the known port is stale."""
    global _port
    with _lock:
        if _port is None or _port == stale:
            _port = next((p for p in _candidate_ports() if _is_ours(p)), None)
        if _port is None:
            raise ModelNotFound(NOT_OPEN)
        return _port


def run(dax, timeout=30):
    """Run one query and return {"columns": [...], "rows": [[...], ...]}."""
    if not isinstance(dax, str) or not dax.strip():
        raise DaxError("The query is empty.")
    if dax.lstrip("\ufeff \t\r\n")[:1] in "{<":
        raise DaxError("Only DAX queries are allowed here. This looks like a command.")
    client, port = _client(), find_port()
    for attempt in (1, 2):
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
            port = find_port(stale=port)
        except client.AdomdException as e:
            raise DaxError(str(e.Message).strip()) from None


run_dax = run   # the name it had in Part 2


def date_columns():
    """Every visible date column and every visible column that holds a year, as a list of (table, column).

    A column holds a year when each of its values is a calendar year, or a year and month such as 2019-06."""
    global _dates
    with _lock:
        if _dates is None:
            hidden = {r[0] for r in run('EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.TABLES(), [IsHidden]), "t", [Name])')["rows"]}
            columns = run('EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.COLUMNS(), NOT [IsHidden]), "t", [Table], "c", [Name], "d", [DataType])')["rows"]
            found = []
            for table, column, kind in columns:
                if table in hidden:
                    continue
                if kind.startswith("Date"):
                    found.append((table, column))
                    continue
                name = "'" + table.replace("'", "''") + "'[" + column.replace("]", "]]") + "]"
                sample = run(f"EVALUATE TOPN(500, FILTER(VALUES({name}), NOT ISBLANK({name})))")["rows"]
                if sample and all(YEAR.match(str(row[0])) for row in sample):
                    found.append((table, column))
            _dates = found
        return list(_dates)


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if argv[1] == "--port":
            print(find_port())
        elif argv[1] == "--dates":
            print(json.dumps(date_columns(), ensure_ascii=False))
        else:
            print(json.dumps(run(sys.stdin.read() if argv[1] == "-" else argv[1]), ensure_ascii=False))
        return 0
    except (DaxError, ModelNotFound) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

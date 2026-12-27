"""A small connection to Snowflake with a key pair. No secret stands in a file, a log or an output.

The private key is ~/.snowflake-blog/key.p8. Its passphrase and the account identifier are in the Windows Credential Manager
(service snowflake-blog, names key-passphrase and account). Nothing else in that store is read.
Another account: store its identifier under another name and set BLOG_SNOWFLAKE to that name.

    python snow.py              signs in and says as whom
    python snow.py --setup      prints what an ACCOUNTADMIN pastes into a new account, once. It holds the public key only
"""
import datetime
import decimal
import os
import re
import sys
import threading
import time
from pathlib import Path

ACCOUNT = os.environ.get("BLOG_SNOWFLAKE", "account")      # the name in the Credential Manager that holds the account identifier
USER, ROLE, WAREHOUSE, DATABASE = "BLOG_PILOT", "BLOG_ROLE", "BLOG_WH", "ACME"
KEY_FILE = Path.home() / ".snowflake-blog" / "key.p8"
SESSION = {"QUERY_TAG": "blog-part-7", "DATE_OUTPUT_FORMAT": "YYYY-MM-DD", "TIMEZONE": "UTC", "WEEK_START": 1,
           "USE_CACHED_RESULT": True, "ABORT_DETACHED_QUERY": True, "STATEMENT_TIMEOUT_IN_SECONDS": 900}
_key, _own = None, threading.local()


class SnowError(Exception):
    """What Snowflake said, without the account in it. number is its error number, gone is True when it did not answer at all."""

    def __init__(self, text, number=None, gone=False):
        super().__init__(clean(text))
        self.number, self.gone = number, gone


def secret(name):
    import keyring
    value = keyring.get_password("snowflake-blog", name)
    if not value:
        raise SnowError(f"'{name}' is missing in the Windows Credential Manager under snowflake-blog.")
    return value


def account():
    return secret(ACCOUNT).strip().upper().replace(".", "-")


def clean(text):
    """The account identifier and its address never leave this file."""
    text = str(text)
    try:
        text = re.sub(re.escape(account()), "<account>", text, flags=re.I)
    except Exception:
        pass
    return re.sub(r"[\w.-]+\.snowflakecomputing\.com", "<account>", text)


def private_key():
    global _key
    if _key is None:
        from cryptography.hazmat.primitives.serialization import load_pem_private_key
        try:
            _key = load_pem_private_key(KEY_FILE.read_bytes(), secret("key-passphrase").encode())
        except (ValueError, TypeError, OSError) as error:
            raise SnowError(f"The key file could not be opened ({type(error).__name__}).") from None
    return _key


def connect():
    import snowflake.connector as connector
    from cryptography.hazmat.primitives.serialization import Encoding, NoEncryption, PrivateFormat
    try:
        return connector.connect(account=account(), user=USER, private_key=private_key().private_bytes(Encoding.DER, PrivateFormat.PKCS8, NoEncryption()),
                                 role=ROLE, warehouse=WAREHOUSE, database=DATABASE, session_parameters=SESSION, login_timeout=30, network_timeout=960, client_session_keep_alive=False,
                                 application="blog_pilot")
    except connector.errors.Error as error:
        raise SnowError(error.msg or error, error.errno, gone=True) from None


def connection():
    """One connection for each thread."""
    if getattr(_own, "connection", None) is None or _own.connection.is_closed():
        _own.connection = connect()
    return _own.connection


def plain(value):
    """Whole numbers as int, decimals as float, dates as text, empty as None."""
    if isinstance(value, decimal.Decimal):
        return int(value) if value == value.to_integral_value() and value.as_tuple().exponent >= 0 else float(value)
    if isinstance(value, (datetime.date, datetime.datetime, datetime.time)):
        return value.isoformat()
    return value


def run(statement, values=None, most=None, seconds=None):
    """One statement. {"columns", "rows", "more", "ms", "id"}. A statement that fails raises SnowError."""
    import snowflake.connector as connector
    start = time.time()
    try:
        with connection().cursor() as cursor:
            cursor.execute(statement, values, timeout=seconds)
            rows = cursor.fetchall() if most is None else cursor.fetchmany(most + 1)
            names = [column.name for column in cursor.description or []]
            return {"columns": names, "rows": [[plain(v) for v in row] for row in rows[:most]], "more": most is not None and len(rows) > most,
                    "ms": round((time.time() - start) * 1000), "id": cursor.sfqid}
    except connector.errors.Error as error:
        lost = isinstance(error, (connector.errors.OperationalError, connector.errors.InterfaceError)) and not getattr(error, "sfqid", None)
        if lost:
            _own.connection = None
        raise SnowError(error.msg or error, error.errno, gone=lost) from None


def sql(statement, values=None):
    """The rows as dictionaries, with the names in lower case."""
    found = run(statement, values)
    names = [name.lower() for name in found["columns"]]
    return [dict(zip(names, row)) for row in found["rows"]]


def without_comments(text):
    """Our notes stay in the files. Lines that hold only a comment are left out."""
    return re.sub(r"^\s*--.*\n?", "", text, flags=re.M)


def script(text):
    """Many statements, one after the other. No statement of ours holds a semicolon inside quotes."""
    done = 0
    for statement in without_comments(text).split(";"):
        if statement.strip():
            run(statement)
            done += 1
    return done


def setup():
    """The lines for a new account. They need ACCOUNTADMIN, so a person runs them in Snowsight."""
    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    lines = private_key().public_key().public_bytes(Encoding.PEM, PublicFormat.SubjectPublicKeyInfo).decode().splitlines()
    return (Path(__file__).resolve().parent / "SETUP.sql").read_text(encoding="utf-8").replace("<public key>", "".join(lines[1:-1]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(setup() if "--setup" in sys.argv else sql("SELECT CURRENT_USER() AS who, CURRENT_ROLE() AS role, CURRENT_WAREHOUSE() AS warehouse, CURRENT_DATABASE() AS db, CURRENT_REGION() AS region, CURRENT_VERSION() AS version")[0])
    except SnowError as error:
        sys.exit(f"Not signed in: {error}")

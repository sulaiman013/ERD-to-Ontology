"""Load the data into the Insurance model that is open in Power BI Desktop.

    python reload_model.py

Only needed when the model comes up empty, or after the CSV files change.
Same as pressing Refresh in Desktop. Save the file in Desktop afterwards.
"""
import json
import time

import engine


def main():
    client = engine._client()
    port = engine.find_port()
    conn = client.AdomdConnection(f"Data Source=localhost:{port};")
    conn.Open()
    try:
        cmd = client.AdomdCommand("SELECT [CATALOG_NAME] FROM $SYSTEM.DBSCHEMA_CATALOGS", conn)
        reader = cmd.ExecuteReader()
        reader.Read()
        database = str(reader.GetValue(0))
        reader.Close()
        start = time.time()
        command = {"refresh": {"type": "full", "objects": [{"database": database}]}}
        refresh = client.AdomdCommand(json.dumps(command), conn)
        refresh.CommandTimeout = 300
        refresh.ExecuteNonQuery()
        print(f"Loaded in {time.time() - start:.1f} seconds.")
    finally:
        conn.Dispose()


if __name__ == "__main__":
    main()

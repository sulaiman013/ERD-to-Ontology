"""Load the data into the model of Part 4 that is open in Power BI Desktop.

    python reload_model.py

Only needed when the model comes up empty, or after the CSV files change.
Same as pressing Refresh in Desktop. Save the file in Desktop afterwards.
"""
import json
import time

import engine


def main():
    client, port = engine._client(), engine.find_port()
    database = engine.run("SELECT [CATALOG_NAME] FROM $SYSTEM.DBSCHEMA_CATALOGS")["rows"][0][0]
    conn = client.AdomdConnection(f"Data Source=localhost:{port};")
    conn.Open()
    try:
        start = time.time()
        command = client.AdomdCommand(json.dumps({"refresh": {"type": "full", "objects": [{"database": database}]}}), conn)
        command.CommandTimeout = 300
        command.ExecuteNonQuery()
        print(f"Loaded in {time.time() - start:.1f} seconds.")
    finally:
        conn.Dispose()


if __name__ == "__main__":
    main()

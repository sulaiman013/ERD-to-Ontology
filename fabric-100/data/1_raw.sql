-- One raw table per CSV file, exactly as the file arrives: every column, the
-- original names, everything as text. An empty cell becomes an empty value.
-- build.py fills in {table} and {columns} from the first line of each file. {table}_csv is the file, read by Spark.
CREATE OR REPLACE TABLE acme_raw.{table} USING DELTA AS
SELECT {columns}
FROM {table}_csv;

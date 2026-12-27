-- One raw table per CSV file, exactly as the file arrives: every column, the original names, everything as text.
-- An empty cell becomes an empty value. build.py fills in {table}, {columns} and {file} for each file.
CREATE OR REPLACE TABLE acme_raw.{table} ({columns});
COPY INTO acme_raw.{table} FROM @acme_raw.files/{table}.csv.gz
  FILE_FORMAT = (TYPE = CSV, SKIP_HEADER = 1, FIELD_OPTIONALLY_ENCLOSED_BY = '"', EMPTY_FIELD_AS_NULL = TRUE, ENCODING = 'UTF8')
  ON_ERROR = ABORT_STATEMENT;

-- One raw table per CSV file, exactly as the file arrives: every column, the
-- original names, everything as text. An empty cell becomes an empty value.
-- build.py fills in {table}, {columns} and {schema} from the first line of each file.
CREATE OR REPLACE TABLE acme_raw.{table} AS
SELECT {columns}
FROM read_files('/Volumes/workspace/acme_raw/files/{table}.csv',
                format => 'csv', header => true, schema => '{schema}');

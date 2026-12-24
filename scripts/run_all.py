"""Build everything from nothing: download, generate, load, count, answer, check.

    python -I scripts/run_all.py                 the full run, needs the internet once
    python -I scripts/run_all.py --no-download   keep the upstream files already here
"""
import hashlib
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CSV_DIR, SEED

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [("s1_fetch_upstream.py", "Download the public benchmark"),
         ("s2_generate.py", "Generate the larger set"),
         ("s3_load_duckdb.py", "Load DuckDB and check every key"),
         ("s4_hard_cases.py", "Count the hard cases"),
         ("s5_answer_key.py", "Compute the answer key in two ways"),
         ("s6_check_official_queries.py", "Run the benchmark's own queries")]
if "--no-download" in sys.argv:
    STEPS = STEPS[1:]
for script, title in STEPS:
    print(f"\n=== {title} ({script})", flush=True)
    code = subprocess.run([sys.executable, "-I", os.path.join(HERE, script)]).returncode
    if code:
        raise SystemExit(f"{script} stopped with an error")

digest = hashlib.sha256()
for name in sorted(os.listdir(CSV_DIR)):
    digest.update(name.encode())
    with open(os.path.join(CSV_DIR, name), "rb") as f:
        digest.update(f.read())
print(f"\nAll steps passed. Seed {SEED}. Fingerprint of the CSV files: {digest.hexdigest()[:16]}")

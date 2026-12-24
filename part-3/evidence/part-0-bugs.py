"""Shows the two bugs of Part 0 next to our engine, for the policy of Part 0. No AI model takes part.    python evidence/part-0-bugs.py"""
import pathlib
import re
import sys

import duckdb

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "layer"))
from engine import answer  # noqa: E402

con = duckdb.connect(str(HERE.parent.parent / "data/pilot.duckdb"), read_only=True)
line = lambda how, rows, loss, premium, percent: print(f"{how:34}{rows:>6}{loss:>10,.0f}{premium:>12,.0f}{percent:>8.1f} %")
print(f"{'policy 31003000336':34}{'rows':>6}{'loss':>10}{'premium':>12}{'ratio':>8}")
for query in re.sub(r"--[^\n]*", "", (HERE / "part-0-bugs.sql").read_text(encoding="utf-8")).split(";"):
    if query.strip():
        line(*con.execute(query).fetchone())
loss, premium, ratio = answer({"metrics": ["total_loss", "total_premium", "loss_ratio"], "filters": [{"field": "policy_number", "operator": "=", "value": "31003000336"}]})["rows"][0]
line("our engine: added up, then joined", 1, loss, premium, 100 * ratio)

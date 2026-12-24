# Round 2, decided after seeing round 1 (2026-12-23)

**What was wrong with round 1:** 22 of the 61 wrong answers came out blank because the query used a column that the benchmark ships empty. No context said so. That measures a trap in the data, not what an ERD can tell a chatbot.

**The only change:** every context, names included, now ends with the same list of the 61 empty columns (`context/empty_columns.md`). Questions, models, definitions page, number of runs, scorer and answer key are the same.

Round 1 is kept in `runs/`, `results.csv` and `summary.md`. Report both.

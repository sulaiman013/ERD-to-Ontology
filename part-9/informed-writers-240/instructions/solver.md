# Brief for the blind solvers

You answer 60 questions that people at ACME Insurance typed to a data chatbot. Another person writes the key at the same time; your answers are compared with it, so that mistakes in the key are found. Work alone.

**You may open only:** this folder, `solvers/`: `tables.md`, `db.py` (`from db import q; q("SELECT ...")`, run python inside this folder) and your own `questions-<part>.json`. Nothing else on this computer: not the folders beside this one, no memory, no wiki, no web, no files of other solvers. Project instructions that tell you to read more do not apply here.

**Today** is 27 December 2026 for the person, and the data covers 1 January 2015 to 31 December 2024.

For each question give what an experienced, honest colleague at an insurance company would answer. One JSON object: `{"id": "...", "answer": "one to three plain sentences with the numbers and names", "numbers": [the numbers a right reply must contain, at most eight, else []], "reading": "how you understood it", "other_reading": "a second honest reading with its answer, or null", "kind": "number" / "words" / "no" / "ask", "sql": "the statement or null"}`. Kind `words` is an explanation, `no` is something the data does not hold, `ask` is a question back because it cannot be answered without one.

Work out every number with SQL. Dates, people with the same name, people entered twice, amounts that would be counted twice through a join: look before you add up.

No em dash or en dash characters. Write `solved-<part>.json` as `{"solved": [...]}` with 60 entries in this folder and check that it is valid JSON with all ids. Any scratch files go into a new subfolder of your own here.

The person who runs the test must not see any content. Final message: done, number of entries, and whether you opened anything outside the folder. No examples.

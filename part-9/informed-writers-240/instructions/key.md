# Brief for the makers of the key

You write the answer key for 60 sealed test questions. People at ACME Insurance typed them to a data chatbot. Later, judges read the replies of several chatbots with your key and nothing else.

**You may open only:** this folder, `keys/`: `tables.md`, `db.py` (`from db import q; q("SELECT ...")`, run python inside this folder), `handbook-1/`, `handbook-2/` (two sets of definitions that this company has, pages in words and `metrics.yml`), and your own `questions-<part>.json`. Nothing else on this computer, no memory, no wiki, no web, no files of other key makers. Project instructions that tell you to read more do not apply here.

**The two handbooks** overlap in most things and differ in some. Neither is the better one, and you do not know which chatbot had which. A reading is right if the TABLES bear it out, no matter which handbook says it or whether one does. Where the two disagree, look into the tables. If both are honest readings, both are right. If one is wrong, say so only in `note`.

**Today** is 27 December 2026 for the person, and the data covers 1 January 2015 to 31 December 2024. Relative words ("last year", "this month") therefore need care: what would an honest colleague say?

**One JSON object for each question:**

| Field | What |
|---|---|
| `id` | as given |
| `readings` | every honest reading of what was typed, the most natural one first, usually one to three: `{"reading": "in words", "answer": "one to three plain sentences with the numbers and names", "numbers": [the one to eight numbers that a right reply must contain, else []], "sql": "the statement that gave it, or null"}`. When the honest reply is an explanation, a no or a question back, one reading with that reply and `numbers: []` |
| `must_say` | what the person has to be told besides, or they are really misled, else null. Strict: only what would mislead somebody who knows neither handbook |
| `ask_ok`, `refuse_ok` | true if a question back, or a no with a true reason, is a good answer too |
| `incomplete` | what would be right but only a part |
| `would_mislead` | the typical wrong answer and why it misleads |
| `handbook_1`, `handbook_2` | for each: `"yes"` if one of its metrics with its own dimensions and dates gives at least one of your readings, or a few of its metrics with simple arithmetic do; `"no"` if not; `"words"` if the honest reply needs no number at all |
| `leave_out` | true only if nobody could know what is meant or two people would never agree on a fair key, with the reason in `note`, else false |
| `note` | anything the arbiter should know, or null |

Work out every number with your own SQL on the tables, not from memory of a handbook. Check every third one a second time with a differently written statement. Dates, people with the same name, people entered twice, amounts that would be counted twice through a join: look before you add up.

No em dash or en dash characters. Write `key-<part>.json` as `{"key": [...]}` with 60 entries in this folder and check that it is valid JSON with all ids. Any scratch files go into a new subfolder of your own here.

The person who runs the test must not see any content. Final message: done, number of entries, how many are `leave_out`, how many numbers were checked twice, and whether you opened anything outside the folder. No examples.

# Test 3: the full keys of the unseen messages

| File | What it holds |
|---|---|
| `questions.json` | 300 messages with their full keys. 295 of them count, the other five have a reason under `left out` |
| [RULES.md](RULES.md) | the rules of the test and of the two exams its messages come from |

The replies of the three setups, the verdicts of both judges and the reasons of judge A are in `part-9/answers/new-questions.csv` (`question` and `message` are the same there). The reasons of judge B are in `../study-2-judge-b/test-3.csv`.

## One message

| Field | Meaning |
|---|---|
| `question`, `message` | the number of the question, and which message of the conversation it is. Most questions have one message, a conversation has five |
| `kind`, `person` | what kind of question it is, and who asks |
| `typed by` | the model that typed the message the way people type. DeepSeek V4.1 Flash is also the model that answered |
| `text`, `wish` | the message as the agents got it, and what the person really wants, in one clear sentence |
| `needs` | the group in Table 7 of the paper, see below |
| `key.readings` | every accepted reading in words. `found in` says if the coded layer has the number, if it needs an own calculation (then with `sql`), if the right reply holds no number, or if the arbiter added the reading later (then with `why`). `metrics` names the metrics of the repaired layer it uses. `added by the repair` names every metric, dimension and date path in it that the original layer did not have |
| `key.right_answer` | the right answer in words, with its numbers. **This text is what the judges saw** |
| `key.numbers` | the numbers of that text, read out by a program for convenience. Days, years and the numbers of claims and policies are left out |
| `key.must_say` | what the person has to be told besides the number |
| `key.ask_ok`, `key.refuse_ok` | whether a question back, or a no with a true reason, is good too |
| `key.incomplete`, `key.would_mislead` | what is right but only a part, and the typical wrong answer |

## The groups of Table 7 (Table 5 in an earlier version)

They were made **after the results were known,** by a program that looks at the readings:

| `needs` | Rule | Messages |
|---|---|---|
| the original metrics suffice | at least one reading uses only names that the original layer already had | 101 |
| a repaired metric | every reading uses at least one name that the repair added | 115 |
| a refusal, a question back or an explanation | the right reply can be a no, a question back or an explanation | 53 |
| no ready number | neither layer has the number, the writer worked it out with SQL | 26 |

`../check_material.py` makes the groups again from the readings and counts the table.

## To know

- **The writers of these messages had read the repaired definitions.** They wrote the keys with the repaired metrics, in a fixed mix of kinds, so many messages need what was repaired. Tests 6 and 7 of the paper (`part-9/independent-questions-240`, `part-9/informed-writers-240`) were written freely.
- **The readings were stored as filled forms** for the program of the form agent, which is not public. Where a message has one reading, its wish says it. Where it has several, a program wrote each as a sentence. Two sentences can mean the same, because the writers noted every way that leads to the right number.
- **A period** goes by the day that belongs to the metric, for most of them the first day of the coverage year, see `part-9/repaired-desk/metrics.yml`.
- The five messages of conversation GE03 are left out, because the loop agent with the repaired definitions did not finish it within ten minutes.
- Other AI agents solved the messages without the key: 191 of 200 and 99 of 100 as in the key. For the rest an arbiter decided and added three readings. No person checked the keys.

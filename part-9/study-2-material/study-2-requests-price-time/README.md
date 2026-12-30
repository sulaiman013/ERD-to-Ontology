# Study 2: requests of the loop agent, price and time of both agents

| File | What it holds |
|---|---|
| `test-1.zip` | 1,299 replies to the 100 known questions: `<platform>/<definitions>/<model>/<question>-<try>.json` |
| `test-2.zip` | 150 replies to the rewritten questions. Only the frontier model used the loop agent there |
| `test-3.zip` | 590 replies to the 295 unseen messages, `<definitions>/<question>.json`, whole conversations in one file |
| `test-5.zip` | 148 replies to the 74 unseen questions, `<model>/<question>-<try>.json` |
| `price-and-time.csv` | one row for each reply of both agents in tests 1, 2, 3 and 5 |

**One reply in a zip:** `message`, `reply` and `steps`. In each step `said` is what the model wrote (a request to the coded layer, or the final answer) and `back` is what it got, cut after 3,000 characters. `out` is the number of tokens the model wrote, `calls` how often it was asked.

The program of the coded layer (`part-9/repaired-desk/engine.py`, for the original definitions `part-7/layer/engine.py`) turns each request into SQL. That SQL was not saved with the replies.

**In the price list:** `US dollars` is what the model cost for this reply, `seconds` how long it took. The platform is not in the price.

## What is missing

- **The price of the frontier model.** It ran on a flat plan and its price was saved as zero, so the field is empty. The 416 to 442 cents in the paper are list prices from Study 1.
- **Ten replies that never came within ten minutes.** Nine are question Q092 in test 1 with the repaired definitions. They have 600 seconds, no steps and no price. The tenth is Q029 in the control for longer thinking. Nothing was saved for it, so it has no row.
- **The replies of Study 1** that test 1 compares with. They are in the raw answers of `part-7`, `databricks-100` and `fabric-100`.
- **Test 4 and the earlier test** have price, time and requests in their own folders. **Test 6** has them in `part-9/independent-questions-240/raw-answers.zip`.
- In test 3 the loop agent with the original definitions and the form agent answered some messages more than once. Only the first try counts in the paper, and only that one is here.
- For the form agent only price and time, no steps, because its program is not public.

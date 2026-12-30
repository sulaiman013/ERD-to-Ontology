# From ERD to Ontology: where does a chatbot get the meaning of a number from?

"What is our loss ratio?" A chatbot on your company data answers that in seconds. But the question has several right answers, and the data cannot say which one your company means. Somebody has to write that down.

This repository tests **where to write it down**: a page of text, a database diagram, a Power BI semantic model, a semantic layer in your own code, or an ontology. Same made-up insurance company, real AI models, harder questions from Part 3 on, and every answer saved.

It is the code behind a blog series on [sulaimanahmed.dev](https://sulaimanahmed.dev/blog).

| Part | What the chatbot gets | Result | Post |
|---|---|---|---|
| 0 | The problem: one policy, one question, four right answers | 7.7 to 68.0 percent, and no error | [read](https://sulaimanahmed.dev/blog/before-you-chat-with-your-data) |
| [1](part-1) | The ERD, then one page of definitions | right answers: names only 38%, ERD 40%, ERD + page 93% | [read](https://sulaimanahmed.dev/blog/what-an-erd-can-tell-a-chatbot) |
| [2](part-2) | A Power BI model with measures and descriptions | a cheap model got 29 of 30, a frontier model 30 of 30, at about 50 times the cost | [read](https://sulaimanahmed.dev/blog/what-a-semantic-model-adds) |
| [3](part-3) | A semantic layer in two files | 47% at first, 82% with a small calculator. Power BI with one check for empty results: 79% | [read](https://sulaimanahmed.dev/blog/build-your-own-semantic-layer) |
| [4](part-4) | An ontology | page 75%, Power BI 73%, ontology 71%: a draw. The same data without the meaning: 36% | [read](https://sulaimanahmed.dev/blog/what-an-ontology-adds) |
| 5 | What Fabric, Databricks and Snowflake call an ontology | a comparison from their documentation, no code here | [read](https://sulaimanahmed.dev/blog/fabric-databricks-snowflake-ontology) |
| [6](databricks-100) | Every piece of data work alone and mixed, in Databricks, with 100 questions ([first test](part-6) with 36 others) | good answers of 100, cheap model and expensive model: raw data 43 and 81, cleaned data 53 and 91, star schema with descriptions 58 and 93, with the ontology 62 and 96 | [read](https://sulaimanahmed.dev/blog/databricks-ontology-chatbot) |
| [7](part-7) | Every piece of data work alone and mixed, in Snowflake, with 100 questions | good answers of 100, cheap model and expensive model: raw data 44 and 80, cleaned data 55 and 88, star schema with descriptions 59 and 92, with the ontology 69 and 97 | [read](https://sulaimanahmed.dev/blog/snowflake-chatbot-data-model-semantic-layer-ontology) |
| [8](fabric-100) | Every piece of data work alone and mixed, in Microsoft Fabric, with an ontology of things, lines and rules | good answers of 100, cheap model: raw data 40, cleaned data 55, my layer 52, with the ontology 61, with the same pages as text 70. Expensive model: 82, 89, 85, 84, 95 | [read](https://sulaimanahmed.dev/blog/microsoft-fabric-ontology-chatbot) |
| [9](part-9) | The last part: the bad answers read one by one, the pages and the layer repaired, the same 100 questions again on all three platforms, and 150 of them in very different words | good answers of 100 on Databricks, Snowflake and Fabric, cheap model: 65, 68 and 67 before, 83, 87 and 85 with the repaired pages and layer, 93, 92 and 93 with a new way of asking. Expensive model: 93, 93 and 94 before, 100, 99 and 99 after. These questions are known to the pages: on new ones, whose writers knew the repaired pages, the cheap model had 80, 88 and 91, on [75 more](part-9/new-questions-75/RESULTS.md) the cheap one had 83 and the expensive one 100, and on [240 independent ones](part-9/independent-questions-240/RESULTS.md) the cheap one had 89 before the repair and 91 after it, which can be chance | [read](https://sulaimanahmed.dev/blog/better-data-or-better-ai-chatbot) |

**[The ebook](https://sulaimanahmed.dev/ebook/from-erd-to-ontology)** puts all parts into one report, as a free PDF. The programs that count its numbers are in [ebook](ebook).

**[The 100 questions](question%20bank.md)**, with their answers and four levels. **[How the test works](METHODOLOGY.md)**, with its weak spots.

Do not compare the parts with each other: the questions get harder and the models change. The exception is Parts 6, 7 and 8. They got the same 100 questions, and up to five points between them mean nothing. Part 9 asked them again and had the old answers judged again beside the new ones. All three side by side: [fabric-100](fabric-100).

## What is in here

| Folder | What it holds |
|---|---|
| `data/csv` | The insurance company: 22 tables, 3,000 policies, 60 agents, 2,397 claims. No person in it is real |
| `scripts` | Makes the data from the public benchmark, loads it into DuckDB, works out the answer key in two independent ways |
| `questions`, `answer_key` | The ten questions of Parts 1 and 2, their right answers, and 55 typical wrong ones, so that a mistake can be traced to its cause |
| `question bank.md`, `questions-100` | The 100 questions of Parts 6, 7 and 8, to read and as a file for a program |
| `part-1` to `part-4`, `part-6`, `databricks-100`, `part-7`, `fabric-100` | The runners, the scorers, the models and layers, the texts that the AI reads, the guesses written before each run, the results |
| `part-9` | The repaired pages and layer, the rules, the new questions, and every answer with its verdict as CSV files |
| `ebook` | The programs that count the tables and figures of the ebook, and a check against the published results |
| `raw-answers.zip` in Parts 1 to 8 | Every single answer, with the query, the rows that came back, the time and the cost |

## Set it up

You need Python 3.13. It was built on Windows, and Power BI Desktop only exists there. Part 1, the layer of Part 3 and the ontology of Part 4 do not need it.

```
git clone https://github.com/sulaiman013/ERD-to-Ontology
cd ERD-to-Ontology
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -I scripts/run_all.py --no-download
```

The last command takes a few seconds and builds `data/pilot.duckdb`. It must end with the fingerprint `8e21580aace8816c`, then you have exactly the data of the test.

### Try these three without any AI model or key

Use Git Bash or the old command prompt. PowerShell reads the quotes in the first two differently.

```
cd part-3/layer
python engine.py "{\"metrics\": [\"loss_ratio\"], \"group_by\": [\"year\"]}"
python engine.py "{\"metrics\": [\"loss_ratio\"], \"group_by\": [\"catastrophe\"]}"
```

The first one gives you ten loss ratios. The second one says no, and tells you why.

```
cd ../../part-4/ontology
python build.py both
```

This turns the database into 177,944 small facts and lets a machine conclude 79,295 more (the screen shows 89,288, because it adds what the hand-written rules conclude). It takes about three minutes. It finds two agents who sold a policy to themselves.

### For Power BI (Parts 2 to 4)

1. `python scripts/get_adomd.py` fetches Microsoft's client library from NuGet. It is not part of this repository.
2. Open `part-2/model/Insurance.pbip` or `part-4/model/Insurance Part 4.pbip` in Power BI Desktop, one at a time.
3. Change the parameter **Source Folder** to your own `data\csv\` folder, with the backslash at the end, and refresh.

### To ask the AI models yourself

- The Claude models are called through the `claude` command line, with your own account.
- DeepSeek is called through [OpenRouter](https://openrouter.ai). Put the key in a file outside this folder and set `OPENROUTER_KEY_FILE` to its path.
- Every runner has a budget and stops when it is reached. Every runner also wants `--freeze` once before the first run: it writes down the fingerprints of all files, so that nothing can be changed quietly in the middle of a test.

Expect other numbers than mine. AI models do not give the same answer twice.

### To score the saved answers again

Unpack `raw-answers.zip` inside its part, then run the scorer named in the README of that part. Do not start a scorer before: without the answers it writes empty result files.

### For Databricks (Part 6)

The layer can be tested without it. For the rest you need a workspace of your own: see [databricks-100](databricks-100) and [part-6](part-6).

### For Microsoft Fabric (Part 8)

You need a workspace of your own on a paid capacity, with a lakehouse. The ontology is a preview and has to be switched on for your organisation: see [fabric-100](fabric-100).

## How far you can trust this

It is a pilot, not a benchmark. One tidy, made-up company, and a second one with real orders in Part 9, 10 to 100 questions per part, more in Part 9, one builder for each form. The questions, the layers and the verdicts of Parts 3 and 4 were made with AI models. The judges were not told which setup an answer came from, and a second judge agreed on more than 90 percent. The guesses in the `PREDICTIONS.md` files were written before the runs, and about half of them were wrong. Every `RESULTS.md` ends with what to be careful with.

If you find a mistake, please open an issue.

## Licence

Apache 2.0, like the [public benchmark by data.world](https://github.com/datadotworld/cwd-benchmark-data) that the data is built on. One folder is under CC BY-NC-SA 4.0, because it is made from the data of Olist: `part-9/study-2-material/test-4-second-company`. See [NOTICE](NOTICE).

# Part 6, the first test: all of it together, in Databricks

**This test was asked again** with the 100 questions that every platform gets, and with the two faults below repaired: see [databricks-100](../databricks-100). The post shows the new numbers. Please do not put the two side by side: most of the questions are others.

**The question:** one chatbot climbs from raw tables to an ontology. Which step helps it most with questions as people really type them?

I had bet on the ontology. 36 new questions, six setups. DeepSeek V4.1 Flash answered each question three times, Opus 5.6 twice. Good answers, misleading ones in brackets:

| What the chatbot has | DeepSeek, of 108 | Opus, of 72 |
|---|---|---|
| Raw tables | 55 (44) | 55 (15) |
| Star schema | 72 (29) | 70 (2) |
| Star schema with descriptions | 80 (25) | 71 (1) |
| Semantic layer in code | 81 (25) | 71 (0) |
| Semantic layer and the ontology in Databricks | 94 (13) | 72 (0) |
| Semantic layer and the same 40 pages as plain text | 96 (10) | 72 (0) |

The star schema brought more than the ontology, so I lost the bet. The ontology and the plain text are a draw: the pages do the work. They helped most where the honest reply is "we do not have that".

## Files

- `data/`: the 22 raw tables become a star schema. `STAR.md` explains it, `star.svg` shows it, `test_star.py` checks it
- `descriptions/descriptions.json`: one or two sentences for every table and column
- `layer/`: **the semantic layer.** `metrics.yml` says what each number means, `engine.py` turns a request into SQL, `calculator.py` does the sums afterwards
- `ontology/pages.json`: **the 40 pages.** `publish.py` puts them into Databricks and can take them away again
- `questions-SEALED/`: the 36 questions with the right answers. `questions-open/` has the ones for trying out
- `runner/`: asks the questions, shuffles the answers for the judges, counts the verdicts
- `chat/`: the pages that play saved answers again for the screen recordings
- `raw-answers.zip`: every answer, every step, every verdict
- `TEST-DESIGN.md` was written before the runs, `RESULTS.md` and `RESULT-TABLES.md` after them

## Known faults, left in on purpose

- `total_coverage_limit` in `metrics.yml` adds up the same promise for every year of a policy. That is the trap from Part 3, and the test ran with it.
- The star has no column for the day a claim was reported, because it is empty in the raw tables. That cost the chatbot an honest answer.

## Run it

Without Databricks and without any key, after the set-up in the main README:

```
cd part-6/layer
python test_layer.py
```

Count the saved verdicts again: unpack `raw-answers.zip` inside `part-6`, then

```
cd part-6/runner
python tally.py
```

With your own Databricks workspace: set `DATABRICKS_HOST` to its address, put your token into the key store as `dbx.py` shows, then run `python data/build.py` and `python ontology/publish.py`. `python runner/runner.py --check` tells you what is missing.

The post: https://sulaimanahmed.dev/blog/databricks-ontology-chatbot

# How to build and run it

From the folder `databricks-100`. Address and key come from Part 6 and the Windows Credential Manager while running, nothing of it is saved here. No AI of Databricks is used.

## Build and test

| Step | Command | What it shows | Time |
|---|---|---|---|
| 1 | `python data/build.py` (`--again` over an old one) | raw, clean, star in the catalog `acme`, then 44 checks | 4 min |
| 2 | `python descriptions/apply.py` | 80 comments stand in Unity Catalog word for word | 1 min |
| 3 | `python layer/test_layer.py --databricks` | the layer equals Part 7, and Databricks equals DuckDB | 2 min |
| 4 | `python views/make_view.py`, then `python views/test_view.py` | six metric views, every number by every detail against the layer | 3 min |
| 5 | `python views/weak_points.py` | the weak points, with queries | 2 min |
| 6 | `python ontology/publish.py --check`, then `--learned`, then `python ontology/test_pages.py` | the 40 pages, whether anything was learned, and that all four setups read them as on Snowflake | 6 min |
| 7 | `python runner/build_context.py`, then `python runner/runner.py --check` | what the prompts are made of, and that the shared parts are the shared parts | 1 min |
| 8 | `python runner/test_all.py` | the runner with stand-ins, 47 tests | 5 s |

## Run

1. Snowflake is counted, and `../anchors/anchors.json` is there.
2. The tryout is done: 120 answers to the open questions, 15 cents. `python runner/estimate.py` once more when Snowflake is complete.
3. `python ontology/publish.py --learned` has to say 0 snippets. `python ontology/search_drift.py` saves how the search answers 74 fixed phrases. `python ontology/test_pages.py` has to say letter for letter.
4. `python runner/runner.py --freeze`, once. After that no `.py`, `.md`, `.json`, `.yml` or `.sql` file of this folder may change until the run is over, except `START.md`, `RESULTS.md` and `TRYOUT.md`.
5. `python runner/runner.py --set hundred --models deepseek,opus --patient 30 --budget-openrouter 6 --budget-claude 150`. The money stop holds the 15 cents of the tryouts too. Together with judge B (1.60) the account needs 7.60 dollars before the start
6. `python ontology/publish.py --learned` and `python ontology/search_drift.py` again, then `python runner/searches.py`.
7. At another hour: `python ontology/search_cost.py --ask` asks every different search of the run again, five times, without any AI. After the judges `python ontology/search_cost.py --count`: for how many searches the opened page, or the page the answer needed, would have been missing.

A run that was stopped and gets other questions: rename `runs-hundred` to `runs-hundred-stopped-1` and call `--reuse`. Answers are matched by text, history and prompt, never by id.

## Judge and count

The programs are those of every platform and stay as they are. Only `anchors.py` is ours. Judge B reads packets without anchors, so it does not matter who judges first.

| Step | Command |
|---|---|
| 1 | `python runner/packets.py --set hundred --judges 25 --second 200`, then `python runner/anchors.py --mix` |
| 2 | judge A, isolated: `python judging/judge_clean.py --folder judge-100-a` (repeat until it says complete) |
| 3 | `python runner/anchors.py --carry`, then `--count` |
| 4 | `python judging/judge_b.py --all 1 --budget 1.6` (DeepSeek, repeat until nothing is left) |
| 5 | `python runner/tally.py --set hundred`, then `python judging/compare.py` (needs judge B) |

## The round of its own, after the twelve

1. Rename `runner/FROZEN.json` to `runner/FROZEN-twelve.json`.
2. `python views/make_view.py --note`, `python runner/build_context.py`, `python runner/runner.py --check`, `--freeze`.
3. `python runner/runner.py --set hundred --setups star_note,layer_note,view_note --models deepseek,opus --patient 30`
4. `python runner/packets.py --set hundred --round 4 --judges 7 --second 60`, then `python judging/judge_clean.py --folder judge-4`, then judge B with `--folder judge-4`.

`tally.py` saves anchors for all platforms on Snowflake. Here it saves its own list as `runner/anchors.json`, and the one of Snowflake is not touched.
The line of `packets.py` about words that give a setup away does not know "Databricks" and "measure", so it counts too few here.

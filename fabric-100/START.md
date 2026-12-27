# How to build and run it

From the folder `fabric-100`. Set `FABRIC_WORKSPACE_ID` to the id of your own workspace and sign in with the Azure CLI (`az login`). Both are used only while running, nothing of it is saved here. (Our own run used the sign-in of the Fabric CLI.) No AI of Microsoft is used.

**Where it stands (2026-12-28, 03:20):** done. Frozen at 23:50, the twelve setups answered by 02:29 (4,800), the round with one more sentence by 03:02 (1,200), all judged and counted. No answer is missing.

| Read | What it is |
|---|---|
| `RESULTS.md` | the result, for readers outside |
| `numbers-for-the-post.md` | for the writer: three platforms side by side, answers to show, what may be said and what not |
| `runner/results-100/` | every answer with its verdict, the three checks, all tables of the three platforms (`three-platforms.md`), the extra round in `round-4/` |

**What it used:** OpenRouter 7.52 dollars of 8 (answers and tryouts 5.01, extra round 0.94, judge B 1.57). T-SQL about 7 CU-hours in a log with holes, about 12 if the holes are like the rest, Spark about 1, the Power BI model cannot be seen from outside. Never under pressure.

**Still standing in the workspace:** three semantic models, the notebook `acme_build`, the lakehouse with its tables, the ontology `acme_insurance_ontology` and the empty graph beside it. Nothing of it runs or is on a schedule. The Eventhouse is deleted. When the pictures are taken, `python ontology/live.py --remove` deletes the ontology.

## Build and test

| Step | Command | What it shows | Time |
|---|---|---|---|
| 1 | `python data/build.py` | raw, clean, star with descriptions and keys, helper tables of the model, then 44 checks | 10 min, about 1 CU-hour |
| 2 | `python descriptions/apply.py --check` | 80 comments stand in the lakehouse word for word | 20 s |
| 3 | `python layer/test_layer.py --fabric` | the layer equals Part 7, and its T-SQL equals DuckDB (141 queries) | 2 min |
| 4 | `python model/make_model.py`, then `python model/test_model.py` | three semantic models, every number by every detail against the layer | 4 min |
| 5 | `python model/weak_points.py` | the weak points, with queries | 1 min |
| 6 | `python runner/build_context.py`, then `python runner/runner.py --check` | what the prompts are made of, and that the shared parts are the shared parts | 1 min |
| 7 | `python runner/test_all.py` | the runner with stand-ins, 54 tests | 10 s |

## The ontology

| Step | Command | What it shows |
|---|---|---|
| 1 | `python data/build.py --things` | eight tables beside the star, one for each thing (80 s of Spark) |
| 2 | `python ontology/run_checks.py` | 75 checks and 24 practice questions on Fabric |
| 3 | `python ontology/live.py --make`, then `--read` | the ontology in Fabric, compared letter for letter, saved in `ontology/live.json` |
| 4 | `python ontology/live.py --state` | whether the live one is still the saved one |
| 5 | `python ontology/live.py --remove` | deletes it. The run does not need it any more after step 3 |

Fabric puts an Eventhouse beside a new ontology, billed while awake. Delete it in the workspace, the ontology works without it. `ontology/in_tables.py` is an older version in lakehouse tables, not used.

## Run

1. `--check` says "Ready.", the tryouts are done, `python runner/estimate.py` once more.
2. `python runner/runner.py --freeze`, once. After that no `.py`, `.md`, `.json`, `.yml` or `.sql` file of this folder may change until the run is over, except `START.md`, `RESULTS.md` and `TRYOUT.md`.
3. `python runner/runner.py --set hundred --models deepseek,opus --patient 30 --budget-openrouter 6 --budget-claude 150`
4. `python runner/searches.py`

**In one go.** T-SQL is billed while a node is awake, so a short run costs less than a slow one. When the capacity says no, nothing is counted as an answer, and `--patient 30` asks again every 30 minutes.

## Judge and count

| Step | Command |
|---|---|
| 1 | `python runner/packets.py --set hundred --judges 25 --second 200` |
| 2 | `python judging/judge_b.py --all 1 --budget 1.6` (DeepSeek, repeat until nothing is left) |
| 3 | `python runner/anchors.py --mix` |
| 4 | judge A, isolated: `python judging/judge_clean.py --folder judge-100-a` (repeat until it says complete) |
| 5 | `python runner/anchors.py --carry` |
| 6 | `python runner/tally.py --set hundred`, then `python judging/compare.py`, then `python runner/anchors.py --count` |

## The round of its own, after the twelve

1. `python runner/runner.py --set hundred --setups star_note,layer_note,view_note --models deepseek,opus --patient 30`
2. `python runner/packets.py --set hundred --round 4 --judges 7 --second 60`, then judge A and judge B with `--folder judge-4`
3. `python judging/round_4_fabric.py` counts it, `python judging/three_platforms.py` puts the three platforms side by side

## The load

`python runner/estimate.py` says it, from the tryout here and three totals of Databricks.

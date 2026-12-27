# Part 7: how to build and run all of it again

Everything runs from the folder `part-7`. No Snowflake AI and no credit card is needed.

## A new account, once

| Step | What | Time | Cost |
|---|---|---|---|
| 1 | `python snow.py --setup` prints the SQL with the public key. Paste it into a Snowsight worksheet as ACCOUNTADMIN | 2 min | nothing |
| 2 | Store the account identifier in the Windows Credential Manager: service `snowflake-blog`, name `account`. For a second account use another name and set `BLOG_SNOWFLAKE` to it | 1 min | |
| 3 | `python snow.py` says who is signed in | 5 s | |

## Build and test

All of it in one go: `python data/build.py && python descriptions/apply.py && python views/make_view.py && python ontology/load.py && python runner/build_context.py && python runner/runner.py --check`

| Step | Command | What it shows | Time |
|---|---|---|---|
| 1 | `python data/build.py` (`--again` over an old one) | raw, clean, star, and 42 checks against the CSV files and the answer key | 1 min |
| 2 | `python descriptions/apply.py` | the comments stand in Snowflake word for word | 10 s |
| 3 | `python layer/test_layer.py --snowflake` | our layer equals Part 6, except the repaired cover limit, and Snowflake equals DuckDB | 30 s |
| 4 | `python views/make_view.py`, then `python views/test_view.py` | both semantic views from `metrics.yml`, every number by every detail against our layer | 1 min |
| 5 | `python ontology/load.py`, then `python ontology/check_search.py` | 40 entries, 60 relationships, and how well the search finds things | 1 min |
| 6 | `python runner/build_context.py`, then `python runner/runner.py --check` | what the prompts are made of, and whether every part is there | 1 min |
| 7 | `python runner/test_all.py` | the runner with stand-ins, no AI, no warehouse | 5 s |

Without Snowflake: `python data/test_star.py --local` and `python layer/test_layer.py` prove the same on this PC in DuckDB.

`python ontology/check_native.py` tells whether Snowflake has switched on its own Business Ontology (exit code 0 yes, 4 no).

## Run

| Step | Command | Time | Cost |
|---|---|---|---|
| Tryout | `python runner/runner.py --set open --models deepseek` | 1.5 min | 7 cents for 72 answers |
| Freeze, once | `python runner/runner.py --freeze` | 1 min | |
| Sealed run | `python runner/runner.py --set sealed --models deepseek,opus` | 27 min | 86 cents, Opus from the plan |
| Packets | `python runner/packets.py --judges 6 --second 150` | seconds | |
| Judges | fresh AIs, one packet and its key each, see `runner/JUDGE-BRIEF.md` | | the Claude plan |
| Round 2 | without `--setups` the runner asks the three setups of round 2 | 6 min | 25 cents, Opus from the plan |
| Packets of round 2 | `python runner/packets.py --round 2 --judges 3 --again 60` | seconds | |
| Count | `python runner/tally.py` counts both rounds | seconds | |

**Round 3, the 100 questions and twelve setups.** About 100 minutes of asking, 4 dollars for DeepSeek, 1.35 for DeepSeek as judge B, Opus from the plan.

| Step | Command |
|---|---|
| Does a page lose its field names where it has to? | `python ontology/test_plain.py --snowflake` |
| Bring over the answers that exist | `python runner/runner.py --reuse` |
| Freeze, once | `python runner/runner.py --freeze` |
| Run | `python runner/runner.py --set hundred --models deepseek,opus --budget-openrouter 5.7 --budget-claude 120` |
| Packets, without what makes an AI look like itself | `python runner/packets.py --set hundred --judges 25 --second 200` |
| Judge A | fresh Opus 5.6, one packet and its key each, see `runner/JUDGE-BRIEF.md` |
| Judge B | `python judging/judge_b.py --all 1` |
| Where two judges of a rubric question differ | `python runner/packets.py --set hundred --third`, one more judge |
| Count | `python runner/tally.py --set hundred`, then `python judging/compare.py` with judge B and program C |

A run that stops goes on with the same command. After the freeze no `.py`, `.md`, `.json`, `.yml` or `.sql` file of this folder may change until the run is over (`START.md` and `RESULTS.md` may).

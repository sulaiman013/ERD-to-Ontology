# The data and the answer key

Ten business questions, one right answer each, and data in which a wrong query gives a wrong answer.

The public benchmark ([ACME Insurance](https://github.com/datadotworld/cwd-benchmark-data), Apache 2.0) holds only two claims, so a wrong query can look right. This folder makes the same tables bigger and plants hard cases in them.

## Run it from scratch

Needs Python 3.13 and `duckdb` 1.5.5. Run it from the main folder. It takes a few seconds.

```
python -I scripts/run_all.py
```

Add `--no-download` to keep the upstream files that are already here. The seed is fixed, so every run writes the same data. The last line must show the fingerprint `8e21580aace8816c`.

## What is here

| Folder | What it holds |
|---|---|
| `upstream/` | The benchmark as downloaded, with its licence. Never edited. |
| `scripts/` | The generator, the loader, the checks and `schema.sql`. |
| `data/` | `csv/` (22 tables), `pilot.duckdb`, `foreign_key_check.csv`, `hard_cases.csv`, the upstream licence and a notice of changes. |
| `questions/questions.json` | The ten questions and nothing else. This is the only file a chatbot runner should read. |
| `answer_key/` | `ANSWER-KEY.md` to read, `answer_key.json` for a program, full results in `results/`. **Never show it to a chatbot under test.** |

## The data

3,000 policies, 8,103 coverage years starting from 2015 to 2024, 2,397 claims, 9,222 claim amounts, 60 agents and 2,349 policy holders. The data stops on 31 December 2024. No claim happens, opens or closes after that day, so the claims of 2024 are not complete.

- **The two original policies are still in it, unchanged.** Policy 31003000336 still gives 68.0, 15.8, 7.7, 9.9, 8.5 and 33.0 percent, depending on the query.
- Everything else is invented. No person in it is real.
- Two gaps in the original were filled so that the keys work: the name of the key column in `Agreement.csv`, and the empty start date in `Agreement_Party_Role`.
- Left out, because no question needs them: organizations, assessments, underwriting and `FireClaim.csv`.

**Foreign keys.** The upstream DDL names 25. 22 pass with no broken row. The other 3 cannot be tested, because the table they point to was never published and the column is empty, as it is upstream. Four of the 22 point to unpublished payment and reserve tables, so they were checked against `Claim_Amount`. Seven more links that the DDL leaves out also pass.

## Hard cases

Counted from the loaded data by `s4_hard_cases.py`, with an example of each in `data/hard_cases.csv`.

| Case | Count | Tested by |
|---|---|---|
| Policies with claims in several coverage years | 423 | Q5 |
| Policies with two coverage years at the same premium | 214 | Q5 |
| Of those, with a claim in both years | 41 | Q5 |
| Policies with no claims | 1,871 | Q2, Q5 |
| People who are both an agent and a policy holder | 10 | Q8 |
| Of those, one record used in both roles | 6 | Q8 |
| Of those, typed in twice under two ids | 4 | Q8 |
| Claims that happened outside their coverage dates | 12 | Q10 |
| Of those, inside another year of the same policy | 7 | Q10 |
| Of those, outside the whole policy | 5 | Q10 |
| First names shared by two agents (Bob) | 1 | Q7, Q9 |

Added, because they catch other mistakes:

| Case | Count | Tested by |
|---|---|---|
| Coverage years with more than one claim | 463 | Q3, Q4, Q5, Q6 |
| Policy holders with an agent's name but another birth date | 3 | Q8 |
| Claims that happened on the last covered day | 9 | Q10 |
| Claims that miss one of the four amounts | 310 | Q3, Q5, Q6 |
| Claims with two loss payments | 82 | Q3, Q5, Q6 |
| Claims that happened in one year and were opened in the next | 112 | Q6 |

## The answer key

- Each right answer is computed in SQL and again in plain Python over the CSV files. The script stops if they disagree.
- 55 wrong versions are run as well. The script stops if one of them gives the right answer, or if two of them give the same answer. So a wrong answer can be traced to its cause.
- Where the answer is one number, every wrong version is at least 2 percent away from it.
- **One decision to know about.** For the running question (Q5), the key counts one ratio per policy over its whole life as right: 15.8 percent for the original policy. The benchmark's official answer is 68.0 percent, for the year of the claims only. The key stores both, as `right` and `claim_years_only`.

## What is wrong in the benchmark's own queries

Measured by `s6_check_official_queries.py`. The list per query is in `answer_key/official_queries_check.csv`.

- **Loss ratio (questions 16 and 21) groups by the premium amount.** Two years with the same premium become one row: both years of losses over one year of premium. It happens to 30 policies here. For policy 31003000395, 24.6 and 92.3 percent become 116.9 percent. The query also gives 356 policies several rows with no year to tell them apart, and leaves out every policy without a claim.
- **Sixteen queries join a claim to several of its amounts at once.** A claim that misses one disappears (310 here). A claim with two payments is repeated (82 here). Together, total loss comes out 5.5 percent too low.
- **Six queries drop claims that have no catastrophe.** Question 39 has two official queries, and only one of them does this.
- Question 17 asks for each policy but the query answers per agent. Question 6 returns the policy holder under the name AgentID.
- Two of the 45 queries do not run in DuckDB as written (one of the two for question 39, and question 5).
- **In the data:** original claim 12312702 is recorded against policy 31003000336, but the insured object it names belongs to policy 31003000337. The 68.0 percent depends on that link.

## Not here yet

- The control: one page of plain definitions to put next to the raw tables.
- The four foundations. The upstream DDL has no table for people or for the date a claim happened, so Q8 to Q10 need `schema.sql` instead (remove its comments first). The upstream ontology has no names, birth dates or event dates either, and its mapping makes an agent and a policy holder two different things even when they are one person.
- A runner and a scorer, an AI model with a key, and a budget.

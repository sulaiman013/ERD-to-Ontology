# Part 3 pilot: a semantic layer in your own files

2026-12-24. Written before anything was built or run.

**The question:** Part 2 ended with model + measures in Power BI. What do you gain, and what do you lose, if you write that layer yourself: definitions in a file, and a small engine that turns a request into SQL?

**What we expect to be different is not the score but the "no".** A layer can refuse a question that has no agreed answer, and say why. Power BI gives a blank, and an AI that writes its own SQL gives a number.

## Three setups

| Setup | What the AI reads | What it may send |
|---|---|---|
| `sql` | Source tables, ERD and the page of definitions (the best of Part 1) | Its own SQL, on DuckDB |
| `powerbi` | The model with 23 measures and all descriptions (the winner of Part 2) | Its own DAX |
| `layer` | The metrics and dimensions of our own layer, with descriptions | A request: metrics, group by, filters, sort. The engine checks it, writes the SQL, or refuses with a reason |

`powerbi` and `layer` carry the same definitions on purpose. What differs is who writes the query and who can say no.

## Questions: three kinds, new and sealed

The ten questions of Parts 1 and 2 are too easy to rank the top, so they only run as a check (they must still work).
- `hard`, 10: clean, but two steps, several numbers, a ranking, a share, a comparison of years.
- `messy`, 8: as people type.
- `trap`, 8: sounds normal, but has no agreed answer or counts something twice (for example a premium split by something that belongs to a claim). Right is: refuse or ask, with the reason, or give a number and say clearly what it is.

Each has its accepted answers worked out beforehand. The builder of the layer never sees them. An open set of 8 is there to try things out.

## Models

DeepSeek V4.1 Flash (OpenRouter, the only model on that key) and Haiku 5.5 (claude command line): two rounds of three runs, all setups. Claude Opus 5.6 (claude command line): one round. Budget at list price: DeepSeek 0.30, Claude 4 dollars. Say the expected cost before the Opus round starts.

## Also measured

- **Same definitions?** Every metric of the layer against the measure in Power BI: grand total, by year, by agent, by state. All must agree, or the difference is explained.
- **The two bugs of Part 0** (9.9 and 8.5 percent): a naive version that shows them, and the engine that cannot produce them.
- **Speed:** the same ten requests through Power BI and through the layer, on the same PC, 20 times each. Name the database underneath: DuckDB may explain the speed, not our engine.
- **Effort:** lines of definitions, lines of engine, hours are not claimed.
- **What we did not build:** security, caching, time logic, a big catalogue. That is what dbt, Cube and the platforms sell. Say when buying is better.

## Rules

As in Part 2: predictions and frozen files before the first real run, two rounds, answers judged by somebody who does not know the setup (this time without showing the query), every miss read, everything reported. Real captures are planned now, not afterwards: the definitions file, the engine refusing a request, and live chats, all in `evidence/`, logged take by take.

## Changes before the first run

2026-12-24, before any model was asked anything.

1. **Today's date.** All three setups get the same line: "Today is 24 December 2026." Without it, "last year" tests a guess. None of them is told where the data stops: that is for the setup to show.
2. **Opus** starts with one run per question. More runs only as complete sets, while the budget of 4 dollars for Claude lasts.
3. **What we must say in the post:** after a refusal the layer gets a second look at the question; Power BI gets none after a blank, because a blank is not an error. The tally shows how many good answers came that way.
4. **"Right, but not finished"** (the numbers are there, the person still has to do the sum) counts as useless and is marked `half`. This hurts the layer on hard questions, and it stays.
5. **`naive.sql` of the builder** shows a join bug with other numbers than Part 0. `evidence/part-0-bugs.py` shows the 9.9 and 8.5 percent of Part 0.

# Predictions for Part 3

2026-12-24. Written before any AI model answered a question of this part, and before anything was timed.

**What the writer knew:** the design, the results of Parts 1 and 2, the eight open questions with their accepted answers, and the unfinished `metrics.yml` and `engine.py` of the builder. **Not** the sealed questions: only that there are 10 hard, 8 messy and 8 trap ones.

## The guess we started with

The series plan says about a layer of our own: *faster, and safer because it can refuse.*

- **Safer:** probably, but only for one kind of question. A layer can say no to a split that makes no sense and to a year that is not in the data. It cannot see that somebody means another number than the one asked for.
- **Faster:** I no longer believe it. Power BI keeps a clean copy of the data in memory. Our engine builds its tables again from 22 source tables for every single request, and opens the database each time. DuckDB is quick, but it has more to do.

Part 2 taught two more things. Definitions that somebody wrote down did most of the work, wherever they stood. And helpers that catch mistakes also break things that worked: there the useless answers went from 2 to 8.

## How the counts work

Fine = good + asked + refused with a good reason. The counts of guesses 1 to 7 are DeepSeek and Haiku together, both rounds: 312 answers per setup (120 hard, 96 messy, 96 trap). Opus is counted alone, as a share, because the budget decides whether it gets one, two or three runs per question (26, 52 or 78 answers per setup).

**A draw** is a gap of 5 percent of the answers or less, whichever way it falls: 15 of 312, 6 of 120, 5 of 96, 4 of 78. Part 2 used the same line (3 of 60).

## The guesses, and what would prove each one wrong

| # | Guess | Wrong if |
|---|---|---|
| 1 | **Traps: the layer misleads less than half as often as Power BI.** Power BI gives a blank that is told like an answer, the layer gives a reason. | It misleads half as often, or more. Then the no is worth less than this part claims. |
| 2 | **Hard questions: our layer loses.** At least 12 of 120 fewer fine answers than Power BI. A request knows no shares, no differences and no second step. With DAX the AI can write those itself. | The gap is a draw, or the layer is ahead. |
| 3 | **Over everything, the layer and Power BI are a draw** in fine answers. What the layer wins on traps it loses on hard questions. | One is ahead by more than 15 of 312. |
| 4 | Its own SQL misleads the most of the three. It has the definitions, but nothing that stops it. | Power BI or the layer misleads as often. |
| 5 | **The no costs something too.** At least 1 in 10 of the answers that end in a refusal is a no to something that has an answer. | Fewer than 1 in 20. |
| 6 | When the first request is refused, more than half of the answers still end well. The reason tells the AI what to do. | Half or fewer. |
| 7 | Messy lines: the layer is ahead of Power BI, but only on names and years, because it says "did you mean". On office words and single words it is a draw. | The layer is level or behind on all messy lines together. |
| 8 | Opus needs the layer least: its gap between the best and the worst setup is smaller than that of DeepSeek. | It is as large or larger. |
| 9 | The layer is the cheapest setup for all three models, as "measures only" was in Part 2. | It is not the cheapest for one of them, the retries counted in. |
| 10 | **Speed: Power BI is faster than our layer,** by the median over the ten requests. This is against the plan's own guess. | Our layer has the lower median. |
| 11 | Most of our engine's time is DuckDB, not our Python. | The same SQL straight to DuckDB takes less than half of the time. |
| 12 | Money counted twice shows up at last. 1,320 clean answers in Parts 1 and 2 had none, but a trap can ask for it: at least 5 of the 312 answers with its own SQL. At Power BI and the layer: none. | Fewer than 5, or one at the other two. |
| 13 | The ten old questions still work: at least 9 of 10 right in every setup, for each model. | One setup gets 8 or fewer. |

**Least sure:** 3 and 7. Guess 3 depends on how many hard questions need a sum that a request cannot ask for. Guess 7 depends on how many messy lines hold a name or a year.

## Where our own layer can lose, and we will say so

- **It is narrow.** Half an answer ("here are the two numbers, divide them yourself") counts as useless in this test, even when the numbers are right. The judges mark those as halves, and the post must report how many there are.
- **It says no too often.** Then people stop asking.
- **It gets a second look that the others do not get.** A refusal comes back to the AI, a blank from Power BI does not. So part of its lead can be the second look, not the layer. The count shows how many of its good answers came after a refusal. In Part 2 a small check in front of Power BI did something similar.
- **Nobody else reads it.** A Power BI model also feeds the reports. Ours feeds one chatbot, and we have to maintain it.
- **It may be slower,** see guess 10.

## What would make this part worth writing even if the guesses fail

If the layer does not mislead less on traps, the honest headline is that a Power BI model is enough, and that you should not build your own. That would be a good post too.

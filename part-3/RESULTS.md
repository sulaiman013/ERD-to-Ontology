# Part 3: results

**Read the last part first:** the second and the third run change the ending.

# The first run

2026-12-24. All numbers come from `summary.md`, `results.csv`, `speed.md` and `tally.py --ten`. Nothing was changed after the freeze.

## In five lines

1. **Our own layer lost.** Fine answers of 338: own SQL 235 (70%), Power BI 240 (71%), own layer 160 (47%).
2. **It misleads about half as often:** 96, 92 and 51 of 338. But it leaves the person without an answer far more often: 7, 6 and 127.
3. **96 of those 127 are halves.** The numbers are right, and the person has to do the last sum. A request can name a number, a split, a filter and an order. It cannot say "divide this by that", "how much more than last year" or "how many groups have more than one".
4. **The definitions held.** On the ten old questions the layer got 20 of 20, Power BI 19, own SQL 15. On messy lines the layer misled 3 times of 104, Power BI 22, own SQL 34.
5. **What nobody wrote down, no setup knew.** Two traps misled all 39 answers, 13 in each setup.

## By kind of question (fine / misleading)

| Kind | Own SQL | Power BI | Own layer |
|---|---|---|---|
| Hard, 130 each | 119 / 6 | 122 / 3 | 32 / 7 (91 useless) |
| Messy, 104 each | 68 / 34 | 81 / 22 | 83 / 3 |
| Trap, 104 each | 48 / 56 | 37 / 67 | 45 / 41 |

By model, fine: DeepSeek (156 each) 109, 105, 68. Haiku (156) 104, 114, 78. Opus (26) 22, 21, 14. **A stronger model did not save the layer:** what a request cannot say, Opus cannot say either.

## The two traps that beat everybody

- **T10, the most we could have to pay out in Florida.** All 39 came to 808.8 million. The limit is stored again for every coverage year, so the same policy counts up to six times. The metric `total_coverage_limit` adds it up exactly as it was defined. **The definition is the mistake, and a layer hands out a wrong definition as reliably as a right one.**
- **T6, did the loss ratio get better in 2024.** All 39 showed 40.6 against 17.0 percent. Nobody said that the claims of 2024 are not all in yet. That fact stood in no page, no model and no layer.

Where the fact did stand in the layer, it helped: **T7, how many policies are active today.** The data ends in 2024. Own SQL said zero 13 times of 13. Power BI gave a blank told like a count or a zero, 13 of 13. The layer said 12 times of 13 that the data does not reach today.

## The no

- The engine refused the first request in 28 of 338 answers. After the reason: 1 good, 10 asked back, 6 refused with a good reason, 1 misleading, 10 useless.
- 34 answers ended in a no. 14 of those were a no to something that has an answer, all of them things that a request cannot say.
- Example (T4, premium split by open and closed claims): the layer refused or asked 13 of 13. Power BI 12 of 13. Own SQL gave numbers 13 of 13, and 12 of those were accepted because the reply said what they were.

## Cost and speed

Dollars per answer: DeepSeek 0.00065, 0.00039, 0.00026. Haiku 0.00139, 0.00084, 0.00060. Opus 0.03123, 0.02468, 0.01612. In the same order: own SQL, Power BI, own layer.

Speed of the query alone, ten requests, 20 times each, on one laptop: see `speed.md`. **This compares two setups on one laptop and is not a statement about Power BI**, which people run as an import or Direct Lake model in the service or in Fabric. What we may say: our engine's own work costs about as much time as the query itself, and both are small next to the 5 to 12 seconds that the AI needs.

## The thirteen guesses

DeepSeek and Haiku together, 312 answers per setup, as written down beforehand.

| # | Guess | What happened | |
|---|---|---|---|
| 1 | On traps the layer misleads less than half as often as Power BI | 39 against 63 | wrong |
| 2 | On hard questions the layer loses, by at least 12 of 120 | 29 against 112, a gap of 83 | right, and far bigger than I thought |
| 3 | Over everything a draw | 146 against 219 of 312 | wrong |
| 4 | Own SQL misleads the most | 92, 87 and 49 | right by the letter, a draw with Power BI in truth |
| 5 | At least 1 in 10 noes is a no to something with an answer | 13 of 32 | right |
| 6 | After a refusal more than half still end well | 16 of 26 | right, but only 1 of them is an answer |
| 7 | On messy lines the layer is ahead of Power BI | 76 against 74 fine: a draw. Misleading 3 against 21 | wrong as written |
| 8 | Opus has the smallest gap between best and worst setup | 31 points, DeepSeek 26 | wrong |
| 9 | The layer is the cheapest for every model | yes, all three | right |
| 10 | Power BI answers faster than our layer on this laptop | yes, see the note above | right |
| 11 | Most of our engine's time is DuckDB | 27.4 of 59.6 ms, 46 percent | wrong, just |
| 12 | Counting money twice: at least 5 with own SQL, none in the other two | 13 in each of the three (T10) | wrong |
| 13 | The ten old questions: at least 9 of 10 right everywhere | Own SQL 15 of 20 | wrong for own SQL |

Six right, seven wrong.

## What to be careful with

- 26 questions, one small insurance database, one builder. Another builder would have put other metrics in the file.
- The judges were not told the setup, but the words of many replies give it away. A second judge gave the same verdict on 117 of 120.
- Halves count as useless. Counted as fine, it is 236, 241 and 256 of 338: then the layer is level with Power BI (15 of 338 is inside the draw line of 5 percent). Report both.
- Whether T9 and T11 are judged too hard changes no finding: with the milder rule fine is 247, 252 and 168.

---

# The second and the third run

Same day, same 26 questions, same models. Plans and guesses: `second/DESIGN.md`. Counts: `second/summary-2.md`, `second/summary-3.md`.

## All of it in one table (338 answers per line)

| | Fine | Misleading | Useless | Hard, 130 | Messy, 104 | Trap, 104 |
|---|---|---|---|---|---|---|
| Own SQL | 235 (70%) | 96 (28%) | 7 | 119 | 68 | 48 |
| Own SQL + check for empty results | 244 (72%) | 88 (26%) | 6 | 120 | 76 | 48 |
| Power BI | 240 (71%) | 92 (27%) | 6 | 122 | 81 | 37 |
| **Power BI + check for empty results** | **266 (79%)** | 65 (19%) | 7 | 122 | 96 | 48 |
| Own layer | 160 (47%) | 51 (15%) | 127 | 32 | 83 | 45 |
| **Own layer + calculator** | **276 (82%)** | 55 (16%) | 7 | 123 | 98 | 55 |

## Second run: the calculator

- A request may carry `then`: one SELECT on the rows that the layer has returned. `layer2/calculator.py`, 148 lines. Definitions and engine are the same frozen files.
- Fine answers: 160 to 276. Hard questions: 32 to 123 of 130. It was used in 158 of 338 answers, and 134 of those were fine.
- By model, fine: DeepSeek 125 of 156, Haiku 127 of 156, Opus 24 of 26.
- **It brings a new mistake with it.** Five wrong sums on the hard questions. Twice "100 percent of the loss came from floods" (it is 25.9): the sum threw the other rows out before it divided. Three times 2,349 customers with more than one policy (it is 531): it counted everybody. Our calculator writes a note when numbers cannot be added up. **The note would have caught none of the five.** Nobody saw the note in the test.
- The no became useful: 26 first requests were refused, and 23 of them still ended well (12 answers, 5 questions back, 6 good noes). 3 misled. In the first run it was 17 of 28, but only one of those was an answer.

## Third run: a check for empty results

- When the result is empty or has an empty column, the program sends it back to the AI once, with the first and last date of everything in the data. The dates are read by a script. The words are generic. `second/blank.py`.
- Only the answers that had come back empty were asked again: 31 in Power BI, 15 with own SQL.
- **Power BI: fine before 1 of 31, after 27.** "Premium growth last year?" went from 13 blanks told as growth to 13 good answers (2024 against 2023, and it says so). "How many policies are active today?" from 12 misleading to 9 good questions back or noes, 3 still wrong.
- Own SQL: 5 to 14 of 15. It gains less overall, because it counts to zero where Power BI gives a blank, and a zero is not empty.

## What this says

- **Own layer with a calculator against Power BI with one check: 276 to 266. That is a draw** by the line set beforehand (5 percent of the answers).
- What made the difference was not who holds the definitions. All setups had the same ones. It was two abilities: **to calculate with the defined numbers, and to say that something is not there.** Power BI had the first from the start and got the second with one check. Our layer had the second from the start and got the first with 148 lines.
- **T6 and T10 misled everybody:** 52 of 52 answers each, over the three setups and the calculator. Only one Power BI answer to T10 got better, after the check. What nobody wrote down, no layer knows, and a definition that is wrong is handed out just as reliably.

## The guesses A to H

A right (82 percent, guess: at least 65). B right (the gap on hard questions is gone). C right, just (55 against 51 misleading). D right (55 against 92). E right (T6 and T10, 0 of 13). F right (27 of 31, 79 percent). G right (9 against 26 more). H right (3 points ahead). Eight of eight, but these were easier: I had seen the first run.

## Judging

Second run: 338 new answers among 150 old ones, three judges. 147 of the 150 old ones got the verdict they had before. Two judges agree on 97 of 100. Third run: 46 repaired answers among 64 others, one judge, a second one on 50: agree on 48. Of the 64, 59 got the verdict they had before, and the five that changed all got worse.

## What to be careful with, in addition

- The calculator came after I had seen the results of the first run, and the questions are the same. The builder saw neither. The check for empty results was written by somebody who had seen everything.
- Every number is one insurance database and 26 questions.
- Five judges and the writer of the questions are AIs.

## Added on 2026-12-24 for the rewrite: the right number for T10 (Florida)

Cover limit of the policies in Florida, straight from pilot.duckdb: added up over all coverage years 808.8 million (1,125 rows, 408 policies). On the last day of the data, 31 December 2024, one limit for each policy in force: **98.2 million (137 policies)**. So the sum over the years is about eight times too high.

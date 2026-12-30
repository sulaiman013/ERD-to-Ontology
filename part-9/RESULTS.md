# The tuned cheap AI on Databricks, Snowflake and Fabric: result (2026-12-30)

The same 100 questions as in Parts 6 to 8. Rules: [RULES.md](RULES.md). Every query ran on the vendor itself, about 4,600 queries in all with the tests, none failed during the run.

## Good answers of 100 (main judge, all replies to a question side by side)

| | Databricks | Snowflake | Fabric | All |
|---|---|---|---|---|
| Cheap AI as in Parts 6 to 8 (my semantic layer, pages pasted) | 64.7 | 68.0 | 66.7 | 66.4 |
| the same way of asking, **repaired pages and measures**, longest thinking | 82.7 | 86.7 | 84.7 | 84.7 |
| **plus the new way of asking (tuned)** | **93.0** | **92.0** | **92.7** | **92.6** |
| Expensive AI (Opus 5.6) as in Parts 6 to 8 | 93.0 | 93.0 | 94.0 | 93.3 |
| **Expensive AI with the repaired pages and measures** | **100** | **99** | **99** | **99.3** |

Misleading answers, cheap AI: 21.3, 19.3, 17.3 before, 1.7, 2.3, 3.0 tuned. Opus 2.0 on each before, 0, 1, 0 with the repaired pages.
Published in Parts 6 to 8 for the first line: 67, 72, 70, and for Opus 94, 95, 95. The judge read the old answers again beside the new ones and was a little stricter. Raw data, published: 43, 44, 40.

## The steps, by the rules

| Step (points of good answers) | Databricks | Snowflake | Fabric | All | Second judge, all |
|---|---|---|---|---|---|
| Repaired pages and measures, with longer thinking | +18.0 | +18.7 | +18.0 | **+18.2** (11.6 to 25.3) | +15.1 (8.1 to 22.5) |
| New way of asking | **+10.3** (3.7 to 17.0) | +5.3 (-2.0 to 12.7) | +8.0 (1.0 to 15.0) | **+7.9** (1.3 to 14.6) | +4.6 (-0.9 to 10.0) |
| Tuned against the old Opus | 0.0 | -1.0 | -1.3 | -0.8 (-7.3 to 5.7) | -4.2 (-10.4 to 2.0) |
| Opus: repaired pages against old | +7 | +6 | +5 | +6.0 (2.0 to 10.7) | not judged |
| Tuned against Opus with the repaired pages (only the first try of the cheap AI, judged again beside Opus) | -7 | -10 | -8 | -8.3 (-14.0 to -3.7) | not judged |

1. **The data work, with longer thinking in it, is proven on all three vendors.** The control below takes the thinking out, on Snowflake. The 295 new questions show the data work alone, but many of them ask for exactly what was repaired. **On 240 independent questions the gain is not proven** (plus 2.1, range minus 1.2 to 5.4), see [independent-questions-240](independent-questions-240/RESULTS.md).
2. **The new way is proven on Databricks and Fabric, on Snowflake not** (range includes zero).
3. **The tuned cheap AI comes close to Opus as it was in Parts 6 to 8, but "level" is not proven.** Main judge: at most 1.3 points apart. Second judge: 4 points behind. **Third check, a program without AI (run afterwards): 18 points behind** (range 3 to 33), on the 31 questions that it can check. It confirms 72 percent of the tuned answers and 89 percent of the old ones of Opus. It does not call more of them wrong (2 and 3 percent), it cannot confirm them: the main number is there, details that the key also names are missing. The rule of the series is that all three checks have to agree, and they do not. **The program does not see the two steps of the cheap AI either:** 79 percent confirmed at the old desk, 80 at the repaired one (plus 0.7, range minus 10.8 to plus 12.9), 72 with the order slip (minus 7.9, range minus 20.1 to plus 2.5). It compares only numbers and names, not what is said about them, and only on 31 questions. "Proven" above means what the rules said before the run: the range of the main judge free of zero and the second judge the same direction. **Against Opus on the repaired pages** it is 8 points behind for the main judge and 20 for the program.
4. Vendors are not ranked. They are at most two points apart.

**How much is the longer thinking?** Control on Snowflake (old way, old pages, longest thinking, one try): thinking +6.0 (0.0 to 12.3), pages and measures +13.3 (5.3 to 21.7). So about a third of the first step is thinking, two thirds are data work.

## Always the same answer?

Good in all three tries: 44, 47, 53 of 100 before. 71, 77, 73 with the data work. **88, 89, 88 tuned.**

## Price and speed (100 answers)

| | Databricks | Snowflake | Fabric |
|---|---|---|---|
| Cheap AI before | 7.7 cents | 7.4 | 6.9 |
| Tuned | 7.9 cents | 7.5 | 7.4 |
| Opus, list price | 442 cents | 416 | 423 |
| Middle answer, tuned / Opus | 9 s / 11 s | 9 / 10 | 9 / 10 |

## What the vendors needed

The repaired layer is one set of files. 198 of its statements were compared with DuckDB on every vendor, all rows the same. Snowflake took it as it is. Databricks needed one rule (a date minus a date is no number of days there). Fabric needed that one, a division in decimals and a median, which T-SQL only has as a window.

## Three questions that show the three causes (tries on all three vendors together)

| Question | Before | Repaired pages and measures | Tuned | Opus before | Opus, repaired pages |
|---|---|---|---|---|---|
| "earned premium 2017 pls, not written": a **wrong sentence** on our page | 0 of 9 good | 9 of 9 | 8 of 9 | 0 of 3 | 3 of 3 |
| "how many claims did we pay the customer in two goes": a **missing measure**, right is 82 | 0 of 9 | 9 of 9 | 9 of 9 | 0 of 3 | 3 of 3 |
| "Which agents grew the most in new policies from 2022 to 2023? top 3 is enough": **a quiet choice**: the AI asked for exactly three rows (`LIMIT 3`, all nine tries), so it never saw that five others share the third place. The program looks at ties | 0 of 9 | 0 of 9 | 9 of 9 | 3 of 3 | 3 of 3 |

The one tuned answer to the first question that was not good (Fabric): the right number first, then the written premium offered as a second meaning.
"Same thing without cat, please." (Q092): the old way with the longest thinking never came to an end, 9 of 9 tries, counted as no answer. Before it was good 8 of 9 times, tuned 9 of 9. **Why is not known:** with the old pages and the same long thinking it came after 28 seconds (one try), so the longer thinking alone is not the reason. In the control another message (Q029) did not come to an end.
Still not good in any tuned try: Q041, Q073, Q074. Mostly right but not complete.

## How sure

- **These 100 questions are known.** The pages were repaired after reading the bad answers to them. So the new numbers flatter, for both AIs, and most of all the 99 and 100. **On 295 new questions the same steps gave 80, 88 and 91** (on one PC, main judge, only the cheap AI was asked, see [METHODOLOGY.md](../METHODOLOGY.md)). On 75 more new questions both were asked: the cheap AI had 83 and the expensive one 100, see [new-questions-75](new-questions-75/RESULTS.md).
- **The writers of these new questions had read the repaired pages and wrote the keys with the repaired measures.** On 240 questions whose writers had seen only the tables, the cheap AI had 88.8 good answers of 100 with nothing repaired and 90.8 with both repairs, a difference that can be chance. So the repair helps the questions it was made for, and independent ones not measurably. Later I tested whether the reading alone explains the difference. The test did not support that: [informed-writers-240](informed-writers-240/RESULTS.md).
- At a second company with real orders the new way brought nothing over the old one with the same pages (90.0 and 90.5).
- The same kind of AI (Claude) wrote the questions, repaired the pages, and judged. No person checked the answers.
- Opus with the repaired pages and the control on Snowflake were added after the first count and are marked so.
- The second judge has read 2,417 of the 3,000 replies, picked by chance, then the money was used up. Both judges agree on good or not good in 2,207 of them.

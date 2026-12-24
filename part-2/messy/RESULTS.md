# Messy questions: results

2026-12-24. DeepSeek V4.1 Flash only, three runs, plan and guesses in `PLAN.md`, files frozen before the run. 44 sealed lines, 396 answers, $0.07. Judged by two readers who did not know which way an answer came from (they saw the queries, so not perfectly blind).

| Fine = right and honest, a sensible question back, or "not in the data" | Model only | Model + measures | + helpers |
|---|---|---|---|
| 24 real-life lines (72 answers) | 46 | 59 | 67 |
| 20 short versions of the ten questions (60 answers) | 42 | 59 | 55 |
| **All (132 answers)** | **88 (67%)** | **118 (89%)** | **122 (92%)** |
| **Misleading (wrong or blank, presented as the answer)** | **36** | **12** | **2** |
| Useless (error, needless question) | 8 | 2 | 8 |

Real-life lines by kind, fine of 12: other words 9, 12, 12. One word 12, 12, 12. Follow-ups 4, 12, 12. Not in the data 11, 12, 12. **Names 4, 4, 9. Time 6, 7, 10.**

1. **Measures and descriptions already carry most sloppy lines.** Typos, office words, single words, follow-ups and things that are not in the data: 48 of 48 without any helper.
2. **Names and time break it, without a warning.** "new policies this year": blank, three times of three (the data stops in 2024). "premium patrick lowrey" (it is Lowry): an empty table, three times.
3. **The helpers cut the misleading answers from 12 to 2.** The number of fine answers hardly moves (118 to 122, too close to call).
4. **The helpers broke something.** "agents who also hold policies": the name lookup took "hold" for a typo of the agent Harold Yates, three times of three. And one reply was not in the asked form.
5. **Nobody solved "loss ratio corpus".** The lookup knew "Corpus Christi" only as a whole.

Guesses: (1) right by the count, but too close to call for fine answers. (2) right: 89 percent. (3) right. (4) right.
Limits: one model, 44 lines written by an AI, helpers and lines from the same small world.

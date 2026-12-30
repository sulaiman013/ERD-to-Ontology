# The main steps on 240 independent questions: what came out

**Both main findings of the hundred questions hold on questions whose writers had seen only the tables.** Preparing the tables and putting the pages into the prompt each bring the cheap AI about 14 to 17 good answers of 100. The rules are in [RULES.md](RULES.md).

| Good answers of 100 | Main judge (Opus) | Second judge (Qwen4) | Right numbers, program without AI (170 questions) | Misleading, main judge | Cents for 100 answers |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash: Raw data | 55.0 | 57.9 | 54.7 | 35.4 | 52 |
| DeepSeek V4.1 Flash: Prepared tables | 71.9 | 71.5 | 70.9 | 24.8 | 21 |
| DeepSeek V4.1 Flash: Star schema with descriptions | 80.6 | 78.1 | 71.8 | 16.5 | 13 |
| DeepSeek V4.1 Flash: Coded layer | 71.7 | 73.8 | 74.7 | 25.6 | 13 |
| DeepSeek V4.1 Flash: Coded layer, 40 pages in the prompt | 88.8 | 87.5 | 81.5 | 8.5 | 15 |
| Opus 5.6: raw data | 87.1 | 83.3 | 74.7 | 11.2 | |
| Opus 5.6: coded layer, 40 pages in the prompt | 99.2 | 98.8 | 88.8 | 0.4 | |

| Points of good answers | Main judge | Second judge | Program |
|---|---|---|---|
| **Preparing the tables** | +16.9 (+11.5 to +22.3) | +13.5 (+8.3 to +18.5) | +16.2 (+10.3 to +22.4) |
| **The pages in the prompt** | +17.1 (+11.9 to +22.3) | +13.8 (+8.8 to +18.8) | +6.8 (+2.6 to +11.2) |
| Star schema and descriptions | +8.8 (+4.2 to +13.3) | +6.7 (+2.5 to +10.8) | +0.9 (-3.8 to +5.6) |
| Coded layer instead of the described star | -9.0 (-13.3 to -4.8) | -4.4 (-8.3 to -0.4) | +2.9 (-2.4 to +8.2) |
| All steps together | +33.8 (+27.7 to +39.8) | +29.6 (+23.5 to +35.6) | +26.8 (+20.3 to +33.8) |
| Opus, all steps together | +12.1 (+7.5 to +16.7) | +15.4 (+10.4 to +20.0) | +14.1 (+8.8 to +20.0) |
| Opus ahead of DeepSeek, same data work | +10.4 (+7.1 to +14.0) | +11.2 (+7.9 to +14.8) | +7.4 (+3.2 to +11.5) |
| DeepSeek with the data work against Opus on raw data | +1.7 (-3.8 to +7.3) | +4.2 (-1.2 to +9.4) | +6.8 (+0.6 to +13.2) |

- **Both main effects also hold without the 49 questions that depend on the last day of the data:** +18.6 (+12.6 to +24.9) and +13.1 (+8.1 to +18.3) for the main judge, +15.2 (+9.7 to +21.2) and +9.9 (+5.5 to +14.7) for the second.
- **The cheap AI with the data work and the expensive one on raw data are close together.** Only the program sees a lead beyond chance, for the cheap one.
- **With the same data work the expensive AI is clearly ahead,** by all three checks.
- The described star schema is ahead of the coded layer without pages for both judges, not for the program. We do not know why.

## How sure

- The questions, keys and verdicts come from AIs, most of them from the family of Opus. **No person checked them.**
- The writers saw the tables of the star schema, not the raw ones.
- Everything ran on a local copy in DuckDB, DeepSeek with its longest thinking. So the levels cannot be compared with those of the hundred questions on the three platforms.
- Opus answered once, DeepSeek twice. Three answers of DeepSeek did not come within ten minutes and count as no help. The second judge gave no valid verdict for one reply.
- The two judges agree on good or not good in 3,085 of 3,359 replies (kappa 0.76).

## The files

| File | What it holds |
|---|---|
| `../answers/240-independent-questions-step-by-step.csv` | all 3,360 replies with the verdicts of both judges, the reason of the main judge, the result of the program, price and time |
| `judge-b.csv` | the verdicts of the second judge on the new replies, with its reasons |
| `raw-answers.zip` | every step of the 2,400 new answers, with every query |
| `../independent-questions-240/questions.json` | the questions with their keys |
| `date-questions.json` | the 49 questions that depend on the last day of the data, sorted out before any new answer |
| `programs/` | the chatbot, the sorting and the judging as they ran. Their paths belong to the working folder, so they show how it was done and do not start here. The chatbot of Study 1 itself is in `../../part-7/runner` |

To count it again: `../../ebook/stats3.py`.

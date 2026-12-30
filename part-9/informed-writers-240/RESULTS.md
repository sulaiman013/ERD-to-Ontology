# 240 questions by writers who had read the repaired pages: what came out

**We found no measurable effect of what the writers had read.** The repair of pages and measures had brought 8 to 10 points on 295 new messages and 1 to 2 on 240 independent questions. We thought the reason was that the writers of the 295 had read the repaired pages. This test changes only that, and it does not support the explanation. The rules, fixed before a question was written, are in [RULES.md](RULES.md).

| Good answers of 100 | Nothing repaired | Both repaired | Gain |
|---|---|---|---|
| Writers knew the repaired pages, main judge | 87.5 | 90.4 | +2.9 (-1.2 to +7.1) |
| Writers knew the repaired pages, second judge | 87.3 | 88.1 | +0.8 (-3.1 to +4.8) |
| Writers knew the repaired pages, program without AI (166 questions) | 79.8 | 77.7 | -2.1 (-6.6 to +2.4) |
| Writers saw only the tables, main judge, read again beside the others | 89.0 | 89.8 | +0.8 (-2.7 to +4.2) |
| Writers saw only the tables, second judge | 87.5 | 88.5 | +1.0 (-2.3 to +4.4) |

**The difference between the two gains:** +2.1 (-3.1 to +7.5) for the main judge, -0.2 (-5.4 to +5.0) for the second, -5.0 (-11.0 to +0.9) for the program. All three can be chance.

## So why had the 295 messages shown more?

My best guess, made afterwards: the way they were put together. Their rules asked for a mix of kinds (rare measures, look-alikes, limits of the data ...), and their writers had to write every key with the repaired measures. In the two sets of 240 questions the writers asked freely.

The two sortings differ. For the 295 a program looked whether the key uses something new. For the two sets of 240 the makers of the keys judged whether the old measures can give the answer. With the old definitions 87 of the 115 messages already got a good reply, so 39 percent overstates the need.

| What the key needs | 295 messages | 240, only the tables | 240, knew the repair |
|---|---|---|---|
| the old measures are enough | 101 | 161 | 168 |
| **a repaired measure** | **115 (39 %)** | **16 (7 %)** | **9 (4 %)** |
| an explanation, a no or a question back | 53 | 48 | 55 |
| no ready number in either layer | 26 | 15 | 8 |

With the mix of the independent questions, the gain on the 295 messages would be about 4 and 5 points instead of 8 and 10. By this count the mix accounts for about three fifths of the difference, if the groups are comparable. This was counted after the results were known.

**What stays:** freely written questions rarely ask for the measures that were added, and there the repair brings no measurable gain. All 480 of them together: +1.9 (-0.7 to +4.6) for the main judge, +0.9 (-1.7 to +3.6) for the second.

## How sure

- AIs wrote, typed, solved and judged. **No person checked anything.**
- The groups that need a repaired measure are very small here.
- **Six replies did not come within ten minutes and count as no help, all of them with the repaired definitions.** Without them the gain is +3.8 (0.0 to +8.0) for the main judge and +1.7 (-2.1 to +5.5) for the second, and the difference between the two sets +2.9 (-2.3 to +8.2) and +0.6 (-4.6 to +5.9). The conclusion stays the same.
- **The test does not refute the explanation, it fails to support it.** The range of the main judge still holds an effect as large as the gap between the earlier tests (6.1 points).
- Two messages have the same words, both were kept. The arbiters found no wrong number in the keys and added a fair reading to 51 questions.
- When the main judge read the replies to the independent questions again, it said the same as before in 98.8 percent of the cases (good or not good).
- Both judges agree in 1,774 of 1,919 replies (kappa 0.63). The second judge gave no valid verdict for one of the new replies.

## The files

| File | What it holds |
|---|---|
| `questions.json` | the 240 questions of the informed writers with their keys |
| `../answers/240-informed-and-240-independent-questions.csv` | the 1,920 replies to both sets, with the verdicts of this test |
| `judge-b.csv` | the verdicts of the second judge on the new replies, with its reasons |
| `raw-answers.zip` | every step of the 960 new answers, with price and seconds |
| `instructions/` | what the writers, the makers of the keys, the solvers and the arbiters were told |

To count it again: `../../ebook/stats3.py`.

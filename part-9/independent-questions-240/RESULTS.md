# 240 independent questions: what came out

The cheap AI gives **about nine good answers out of ten** on questions whose writers had seen nothing but the tables. **The repair of pages and measures brings no proven gain here.** The rules are in [RULES.md](RULES.md).

| Good answers of 100 | Nothing repaired | Only the pages | Only the measures | Both |
|---|---|---|---|---|
| Main judge (Opus) | 88.8 | 85.8 | 88.5 | 90.8 |
| Second judge (Qwen4) | 87.5 | 87.7 | 88.1 | 88.5 |
| Right numbers, program without AI (170 questions) | 81.5 | 78.2 | 82.4 | 84.4 |
| Misleading, main judge | 8.1 | 10.6 | 8.8 | 6.2 |
| Misleading, second judge | 8.8 | 8.8 | 8.8 | 7.7 |

| Points of good answers | Main judge | Second judge | Program |
|---|---|---|---|
| **Both repairs minus none** | +2.1 (-1.2 to +5.4) | +1.0 (-2.3 to +4.4) | +2.9 (-0.9 to +6.8) |
| Pages | -0.3 (-2.9 to +2.2) | +0.3 (-2.0 to +2.7) | -0.6 (-3.4 to +2.2) |
| Measures | +2.4 (-0.1 to +5.0) | +0.7 (-1.5 to +3.0) | +3.5 (+0.3 to +6.9) |
| Both together, beyond the sum of the two | +5.2 (+0.4 to +10.2) | +0.2 (-4.2 to +4.8) | +5.3 (+0.6 to +10.3) |

By the rules nothing here is proven for the repair: the range of the main judge includes zero.

## Why the earlier test probably showed more

On 295 new messages the same repair had brought 8.1 points for the main judge and 10.2 for the second. The gap between the two gains is 6.1 points for the main judge (range -0.1 to 12.5) and 9.1 for the second (2.4 to 15.8). The first version of this page said that the most likely reason was what the writers of the 295 had read: the repaired pages. **A test that changed only this did not support it,** see [informed-writers-240](../informed-writers-240/RESULTS.md). More likely it is the way the 295 were put together: 115 of them need something that the repair had added, here it is 16 of 240. The tests also differ in other ways (whole conversations, one try, a lower start).

The split below was promised in the rules. It does not repeat the pattern of the 295 messages: the 16 questions that need a repaired measure were at 94 before the repair already.

| What the key needs | Questions | Main judge, nothing repaired to both | Second judge |
|---|---|---|---|
| the old measures are enough | 161 | 87 to 90, +2.8 (-1.2 to +7.1) | 87 to 88, +0.9 (-3.1 to +5.0) |
| a repaired measure is needed | 16 | 94 to 100, +6.2 (+0.0 to +18.8) | 94 to 97, +3.1 (-9.4 to +18.8) |
| no ready number in either layer | 15 | 73 to 77, +3.3 (-10.0 to +16.7) | 70 to 77, +6.7 (-6.7 to +20.0) |
| an explanation, a no or a question back | 48 | 97 to 95, -2.1 (-8.3 to +4.2) | 93 to 92, -1.0 (-8.3 to +6.2) |

The groups below the first are small. They are hints.

## How sure

- Writers, key makers, solvers, arbiters and the main judge are the same kind of AI (Claude). **No person checked the questions, the keys or the verdicts.** People may ask other things.
- The one-line index of the project's notes was in the context of the AIs that wrote and solved. It names the experiments and holds no definition.
- Both judges agree on good or not good in 1,786 of 1,918 replies (kappa 0.67). The second judge gave no valid verdict for two.
- Four replies did not come within ten minutes and count as no help.
- The order slip was not asked these questions. Opus was asked them later, see [main-steps-240](../main-steps-240/RESULTS.md).
- 100 answers cost 13 to 19 cents, depending on the setup.

## The files

| File | What it holds |
|---|---|
| `questions.json` | the 240 messages, the wish behind each, every right reading with numbers and query, what has to be said, and which measures can give the answer |
| `../answers/240-independent-questions.csv` | all 1,920 replies with the verdicts of both judges, the reason of the main judge, and the result of the program |
| `raw-answers.zip` | every step of every answer, with price and seconds |

To count it again: `../../ebook/stats3.py`.

# More material for the paper

An earlier version of the paper listed some things that were not public. This folder holds them.

| Folder | What it holds |
|---|---|
| [test-3-full-keys](test-3-full-keys/README.md) | the full keys of the 295 unseen messages of test 3, with the groups by what a message needs (Table 7 of the paper), and the rules of the test |
| [study-1-causes](study-1-causes/README.md) | the 272 failed answers of Study 1, each with its cause |
| [test-4-second-company](test-4-second-company/README.md) | all of test 4: questions, keys, definitions, replies, verdicts, rules. **It has a licence of its own, CC BY-NC-SA 4.0** |
| [earlier-test-209-messages](earlier-test-209-messages/README.md) | the test of an earlier version of the form agent |
| [study-2-judge-b](study-2-judge-b/README.md) | the verdicts of judge B in Study 2, with the reasons |
| [study-2-requests-price-time](study-2-requests-price-time/README.md) | every request of the loop agent in tests 1, 2, 3 and 5, and price and time of both agents |

`python check_material.py` counts that table (it calls it Table 5, its number in the earlier version), the causes, the results of test 4 and of the earlier test, and the prices again, from the files of this folder alone.

## Two sets of names

The paper and the older files of this repository use different words for the same things.

| Paper | Files |
|---|---|
| economy model, frontier model | DeepSeek V4.1 Flash, Opus 5.6 |
| original definitions, repaired definitions | old desk, repaired desk |
| loop agent | old way (of asking) |
| form agent | order slip |
| judge A, judge B | main judge (Opus 5.6), second judge (Qwen4 35B in Study 2) |

## What is still not here

- **The program of the form agent,** its instruction and the forms it filled in. Its final replies are here, with verdict, price and time.
- **The forms inside the keys.** The writers of tests 3 and 4 and of the earlier test stored each accepted reading as a filled form. Here it stands in words, with the names of the metrics it needs.
- **The program of the coded layer of the second company.** Its metrics are here, and the program is close to `../repaired-desk/engine.py`.
- The original files of the second company. Its folder says where to get them.

AI agents wrote the questions and the keys, solved them, sorted the failed answers and judged the replies. No person checked the questions, the keys, the sorting or the verdicts.

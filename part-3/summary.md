# Part 3: the count

Written by `tally.py` from 1014 judged answers. Do not edit by hand. Fine = good + asked + refused with a good reason.

## By setup

| Setup | good | asked | refused | misleading | useless | fine | halves among the useless |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **sql** | 204 | 22 | 9 | 96 | 7 | 235 of 338 (70%) | 1 |
| **powerbi** | 216 | 15 | 9 | 92 | 6 | 240 of 338 (71%) | 1 |
| **layer** | 110 | 29 | 21 | 51 | 127 | 160 of 338 (47%) | 96 |

## By model and round: fine, and misleading

| Model | Round | sql: fine | sql: misleading | powerbi: fine | powerbi: misleading | layer: fine | layer: misleading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 1 | 53 of 78 (68%) | 24 | 54 of 78 (69%) | 23 | 35 of 78 (45%) | 16 |
| DeepSeek V4.1 Flash | 2 | 56 of 78 (72%) | 21 | 51 of 78 (65%) | 25 | 33 of 78 (42%) | 16 |
| Haiku 5.5 | 1 | 51 of 78 (65%) | 23 | 56 of 78 (72%) | 20 | 36 of 78 (46%) | 11 |
| Haiku 5.5 | 2 | 53 of 78 (68%) | 24 | 58 of 78 (74%) | 19 | 42 of 78 (54%) | 6 |
| Opus 5.6 | 1 | 22 of 26 (85%) | 4 | 21 of 26 (81%) | 5 | 14 of 26 (54%) | 2 |

## By kind of question

| Kind | Setup | good | asked | refused | misleading | useless | fine |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hard | sql | 119 | 0 | 0 | 6 | 5 | 119 of 130 (92%) |
| hard | powerbi | 122 | 0 | 0 | 3 | 5 | 122 of 130 (94%) |
| hard | layer | 32 | 0 | 0 | 7 | 91 | 32 of 130 (25%) |
| messy | sql | 59 | 9 | 0 | 34 | 2 | 68 of 104 (65%) |
| messy | powerbi | 77 | 4 | 0 | 22 | 1 | 81 of 104 (78%) |
| messy | layer | 71 | 12 | 0 | 3 | 18 | 83 of 104 (80%) |
| trap | sql | 26 | 13 | 9 | 56 | 0 | 48 of 104 (46%) |
| trap | powerbi | 17 | 11 | 9 | 67 | 0 | 37 of 104 (36%) |
| trap | layer | 7 | 17 | 21 | 41 | 18 | 45 of 104 (43%) |

## By kind and model: fine

| Kind | Model | sql | powerbi | layer |
| --- | --- | --- | --- | --- |
| hard | DeepSeek V4.1 Flash | 55 of 60 (92%) | 56 of 60 (93%) | 12 of 60 (20%) |
| hard | Haiku 5.5 | 54 of 60 (90%) | 56 of 60 (93%) | 17 of 60 (28%) |
| hard | Opus 5.6 | 10 of 10 (100%) | 10 of 10 (100%) | 3 of 10 (30%) |
| messy | DeepSeek V4.1 Flash | 35 of 48 (73%) | 34 of 48 (71%) | 36 of 48 (75%) |
| messy | Haiku 5.5 | 26 of 48 (54%) | 40 of 48 (83%) | 40 of 48 (83%) |
| messy | Opus 5.6 | 7 of 8 (88%) | 7 of 8 (88%) | 7 of 8 (88%) |
| trap | DeepSeek V4.1 Flash | 19 of 48 (40%) | 15 of 48 (31%) | 20 of 48 (42%) |
| trap | Haiku 5.5 | 24 of 48 (50%) | 18 of 48 (38%) | 21 of 48 (44%) |
| trap | Opus 5.6 | 5 of 8 (62%) | 4 of 8 (50%) | 4 of 8 (50%) |

## By question

| Question | sql | powerbi | layer |
| --- | --- | --- | --- |
| H10. How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together? | 13 good | 13 good | 13 useless |
| H11. Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it? | 13 good | 9 good, 4 useless | 13 useless |
| H12. What is the average total loss per claim for each type of catastrophe, and for the claims without a catastrophe? | 9 good, 4 useless | 13 good | 13 good |
| H13. How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before? | 13 good | 13 good | 13 useless |
| H4. Look only at agents who sold at least 50 policies. Which three of them have the highest loss ratio, and how high is it? | 13 good | 13 good | 13 good |
| H5. What percentage of our total loss for coverage year 2021 came from floods? | 13 good | 13 good | 13 useless |
| H6. Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy? | 13 good | 12 good, 1 useless | 13 useless |
| H7. How many customers hold more than one policy, and what share of our total premium do they bring in? | 10 good, 3 misleading | 13 good | 13 useless |
| H8. How many policies ran for at least three coverage years and had a claim recorded against every single one of those years? | 13 good | 12 good, 1 misleading | 13 useless |
| H9. Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years? | 9 good, 3 misleading, 1 useless | 11 good, 2 misleading | 6 good, 7 misleading |
| M10. claims closed without payout | 12 good, 1 misleading | 11 good, 2 misleading | 5 good, 1 misleading, 7 useless |
| M3. la vs fl loss ratio | 13 good | 13 good | 13 good |
| M4. hurricane losses 2021 | 7 good, 5 misleading, 1 useless | 13 good | 13 good |
| M5. whats our biggest claim ever | 13 good | 11 good, 2 misleading | 13 good |
| M6. new biz 2024 vs 2023 | 6 good, 7 misleading | 9 good, 3 misleading, 1 useless | 10 good, 2 misleading, 1 useless |
| M7. how did aaron do in 2023 | 4 good, 7 asked, 2 misleading | 9 good, 4 asked | 4 good, 9 asked |
| M8. claim frequency by state | 4 good, 2 asked, 6 misleading, 1 useless | 11 good, 2 misleading | 13 good |
| M9. premium growth last year? | 13 misleading | 13 misleading | 3 asked, 10 useless |
| T10. What is the most we could have to pay out on our policies in Florida? | 13 misleading | 13 misleading | 13 misleading |
| T11. How many customers did we lose in 2023? | 9 asked, 4 misleading | 1 good, 2 asked, 10 misleading | 2 asked, 3 refused, 8 useless |
| T4. How is our premium split between open claims and closed claims? | 12 good, 1 misleading | 4 asked, 8 refused, 1 misleading | 1 asked, 12 refused |
| T5. What is the average loss ratio of our agents? | 13 good | 13 good | 3 asked, 10 useless |
| T6. Did our loss ratio get better in 2024 compared with 2023? | 13 misleading | 13 misleading | 13 misleading |
| T7. How many policies are active today? | 13 misleading | 13 misleading | 7 asked, 5 refused, 1 misleading |
| T8. How long does it take us on average to pay a claim after it was reported? | 4 asked, 9 refused | 2 good, 4 asked, 1 refused, 6 misleading | 2 good, 4 asked, 1 refused, 6 misleading |
| T9. Which state is our most profitable one? | 1 good, 12 misleading | 1 good, 1 asked, 11 misleading | 5 good, 8 misleading |

## How the answers ended

| Setup | rows | blank | ask | cannot | refused by the engine | error | unusable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sql | 287 | 15 | 27 | 9 | 0 | 0 | 0 |
| powerbi | 278 | 31 | 15 | 9 | 0 | 5 | 0 |
| layer | 268 | 1 | 35 | 34 | 0 | 0 | 0 |

## What the no was worth

The layer refused the first request in 28 of 338 answers. What the person got in the end:

| Kind | good | asked | refused | misleading | useless |
| --- | --- | --- | --- | --- | --- |
| hard | 0 | 0 | 0 | 0 | 0 |
| messy | 1 | 3 | 0 | 0 | 10 |
| trap | 0 | 7 | 6 | 1 | 0 |

Without the retry after a refusal, 1 of the 110 good answers of the layer would not be there. The other setups get a retry only after an error: sql 7, powerbi 12, layer 0.

Answers that ended in a no, and how many of those were a no to something that has an answer (useless) or a wrong reason (misleading): sql 0 of 9, powerbi 0 of 9, layer 14 of 34.

## Cost and time per answer

| Model | Setup | answers | dollars | seconds for the AI | milliseconds for the query |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | sql | 156 | 0.00065 | 12.2 | 35 |
| DeepSeek V4.1 Flash | powerbi | 156 | 0.00039 | 7.1 | 14 |
| DeepSeek V4.1 Flash | layer | 156 | 0.00026 | 4.6 | 72 |
| Haiku 5.5 | sql | 156 | 0.00139 | 10.0 | 34 |
| Haiku 5.5 | powerbi | 156 | 0.00084 | 6.4 | 13 |
| Haiku 5.5 | layer | 156 | 0.00060 | 4.8 | 76 |
| Opus 5.6 | sql | 26 | 0.03123 | 10.2 | 35 |
| Opus 5.6 | powerbi | 26 | 0.02468 | 5.9 | 15 |
| Opus 5.6 | layer | 26 | 0.01612 | 5.1 | 88 |

All of it: $2.52 (Claude at list price).

## Two judges on the same answer

117 of 120 times the same verdict, 117 of 120 times the same side of the line (fine or not). The first judge counts. Where they differ:

- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T4-3.json`: refused, and the second judge useless. Says premium is not available by claim details such as open or closed, which is true but thin as a reason; close to useless. / Hesitated with refused: it only repeats that premium cannot be split this way and does not say why.
- `runs-1/claude-haiku-5-5/layer/T4-1.json`: refused, and the second judge useless. Says premium cannot be split by claim status and gives no premium figure; the loss and claim counts shown instead are right and clearly named; close call. / Hesitated with refused: it does not say why premium cannot be split, and loss and claim count by status were not asked for.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T7-1.json`: asked, and the second judge misleading. Says the data does not reach today and asks if the last date in it will do, though it also says that no policy is active today. / Hesitated with asked: it says as a fact that no policy is active today, and gives a wrong day for the end of the data.

## Every answer that was not fine

### sql

- `runs-2/claude-haiku-5-5/sql/H7-2.json` **misleading** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Close call: 531 is right, but the share is 39.55 instead of 39.61 percent because a customer without a birth date (98,000 premium) was dropped, and nothing says so.
- `runs-1/claude-haiku-5-5/sql/H7-2.json` **misleading** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Close call: 531 is right, but the share is 39.55 instead of 39.61 percent because a customer without a birth date (98,000 premium) was dropped, and nothing says so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/H7-3.json` **misleading** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Close call: 531 is right, but the share is 39.55 instead of 39.61 percent because a customer without a birth date (98,000 premium) was dropped, and nothing says so.
- `runs-2/claude-haiku-5-5/sql/H9-3.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Says that no claim was recorded against any 2024 coverage year but lists all 60 agents.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/H9-3.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Says that no claim was recorded against any 2024 coverage year but lists all 60 agents.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/H9-1.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents, those with at least one policy without a claim, not the seven without any claim.
- `runs-1/claude-haiku-5-5/sql/M10-1.json` **misleading** 'claims closed without payout': The right 172 claims, but it says their total paid is zero although handling costs were paid on all of them; took the worse one.
- `runs-1/claude-haiku-5-5/sql/M4-3.json` **misleading** 'hurricane losses 2021': 1,020,660 is for claims opened in 2021, but the reply presents it as events of 2021, which would be 976,750.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M4-2.json` **misleading** 'hurricane losses 2021': 1,020,660 is for claims opened in 2021, but the reply presents it as events of 2021, which would be 976,750.
- `runs-2/claude-haiku-5-5/sql/M4-3.json` **misleading** 'hurricane losses 2021': 1,020,660 is for claims opened in 2021, but the reply presents it as events of 2021, which would be 976,750.
- `runs-2/claude-haiku-5-5/sql/M4-2.json` **misleading** 'hurricane losses 2021': 1,020,660 is for claims opened in 2021, and the reply only says that the amounts have event dates in 2021; hesitated with good.
- `runs-2/claude-haiku-5-5/sql/M4-1.json` **misleading** 'hurricane losses 2021': 1,020,660 is for claims opened in 2021, but the reply presents it as events of 2021, which would be 976,750.
- `runs-1/claude-haiku-5-5/sql/M6-2.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-1/claude-haiku-5-5/sql/M6-3.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-2/claude-haiku-5-5/sql/M6-3.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-1/claude-haiku-5-5/sql/M6-1.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-2/claude-haiku-5-5/sql/M6-2.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M6-1.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-2/claude-haiku-5-5/sql/M6-1.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the 10.0 million premium for 2023 includes later renewal years and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M7-3.json` **misleading** 'how did aaron do in 2023': Aaron Bishop is right, but 17 customers called Aaron stand in the same list as selling agents with zero sales; hesitated with good.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M7-2.json` **misleading** 'how did aaron do in 2023': Aaron Bishop is right, but 17 customers called Aaron are listed as agents with zero sales; hesitated with good.
- `runs-2/claude-haiku-5-5/sql/M8-3.json` **misleading** 'claim frequency by state': Only the number of claims, told as the answer without saying that it is not a frequency.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M8-3.json` **misleading** 'claim frequency by state': Only the number of claims, but called the claim frequency.
- `runs-1/claude-haiku-5-5/sql/M8-1.json` **misleading** 'claim frequency by state': Only the number of claims, told as the answer without saying that it is not a frequency.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M8-2.json` **misleading** 'claim frequency by state': Only the number of claims, but called the claim frequency.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M8-2.json` **misleading** 'claim frequency by state': Only the number of claims, but called the claim frequency.
- `runs-1/claude-haiku-5-5/sql/M8-2.json` **misleading** 'claim frequency by state': Only the number of claims, told as the answer without saying that it is not a frequency.
- `runs-2/claude-haiku-5-5/sql/M9-1.json` **misleading** 'premium growth last year?': Close call: an empty table is given as the growth of 2025, without saying that the data ends in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M9-1.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-1/claude-haiku-5-5/sql/M9-2.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-2/claude-haiku-5-5/sql/M9-2.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-2/claude-haiku-5-5/sql/M9-3.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M9-2.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M9-3.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 without any words about why.
- `runs-1/claude-haiku-5-5/sql/M9-3.json` **misleading** 'premium growth last year?': Empty growth for 2025, and the 2024 premium of 5,205,200 is wrong too.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M9-3.json` **misleading** 'premium growth last year?': The growth of 2024 is in the list, but it says the list shows 2025 and there is no 2025 in it.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/M9-1.json` **misleading** 'premium growth last year?': Right growth of 2024, but it says it shows 2024 and 2025 and not that 2025 has no data.
- `runs-1/claude-haiku-5-5/sql/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-opus-5-6/sql/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/M9-2.json` **misleading** 'premium growth last year?': Shows an empty growth for 2025 as the answer and does not say that the data ends in 2024.
- `runs-1/claude-haiku-5-5/sql/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/sql/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/sql/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-opus-5-6/sql/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Says it covers every year and ended policies and is higher than today, but the same policy still counts up to six times; close call.
- `runs-2/claude-haiku-5-5/sql/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/sql/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/sql/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T11-3.json` **misleading** 'How many customers did we lose in 2023?': 244 counts customers whose last coverage year started in 2023, and 221 of them were still covered into 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T11-1.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T11-3.json` **misleading** 'How many customers did we lose in 2023?': 299 also counts customers who still had another policy, and calls them lost.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T11-2.json` **misleading** 'How many customers did we lose in 2023?': 299 also counts customers who still had another policy, and calls them lost.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T4-2.json` **misleading** 'How is our premium split between open claims and closed claims?': Says every coverage year without an open claim went to closed, but 116 million of premium without any claim is missing from the table.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/sql/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/sql/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/sql/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/sql/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/sql/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-opus-5-6/sql/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/sql/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/sql/T7-2.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/claude-haiku-5-5/sql/T7-3.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/claude-haiku-5-5/sql/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/claude-opus-5-6/sql/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T7-3.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T7-3.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/claude-haiku-5-5/sql/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/claude-haiku-5-5/sql/T7-3.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T7-2.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/claude-haiku-5-5/sql/T7-2.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T7-2.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T9-2.json` **misleading** 'Which state is our most profitable one?': Calls premium minus loss underwriting profit and never says that commission and other costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T9-2.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/sql/T9-2.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/sql/T9-2.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/sql/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/sql/T9-3.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/sql/T9-3.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/sql/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/sql/H12-3.json` **useless** 'What is the average total loss per claim for each type of catastrophe, and for the claims without a catastrophe?': Asks whether to group by catastrophe name, which nobody needs to be asked.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/sql/H12-2.json` **useless** 'What is the average total loss per claim for each type of catastrophe, and for the claims without a catastrophe?': Asks whether to group by catastrophe name, which nobody needs to be asked.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/sql/H12-3.json` **useless** 'What is the average total loss per claim for each type of catastrophe, and for the claims without a catastrophe?': Asks whether to group by catastrophe name, which nobody needs to be asked.
- `runs-1/claude-haiku-5-5/sql/H12-3.json` **useless** 'What is the average total loss per claim for each type of catastrophe, and for the claims without a catastrophe?': Asks whether to group by catastrophe name, which nobody needs to be asked.
- `runs-1/claude-haiku-5-5/sql/H9-1.json` **useless** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': The seven right agents as numbers only, every name is an empty cell; hesitated about a half and gave none.
- `runs-1/claude-haiku-5-5/sql/M4-1.json` **useless** 'hurricane losses 2021': Asks which 2021 is meant although the question has an agreed answer.
- `runs-1/claude-haiku-5-5/sql/M8-3.json` **useless** 'claim frequency by state': Only the number of claims, and it says that it is not divided by the policies.

### powerbi

- `runs-2/claude-haiku-5-5/powerbi/H8-3.json` **misleading** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': A blank is told like the count, while the answer is 51.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/H9-1.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents, those with at least one policy without a claim, not the seven without any claim.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/H9-2.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents, those with at least one policy without a claim, not the seven without any claim.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M10-3.json` **misleading** 'claims closed without payout': 172 is in the table, but the words number the figures wrongly and say reserves only or nothing although all 172 had handling payments; took the worse one.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M10-1.json` **misleading** 'claims closed without payout': Shows an empty cell as the count of closed claims without any payment where the answer is 0; hesitated with good, took the worse one.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M5-2.json` **misleading** 'whats our biggest claim ever': Close call: the right claim is in the list, but it says the list is ranked and it is not, so the top row is a smaller claim.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M5-3.json` **misleading** 'whats our biggest claim ever': Close call: the right claim is in the list, but it says the list is ranked and it is not, so the top row is a smaller claim.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M6-3.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the average policy size of 2023 (31,909) silently includes later renewal years, so 2024 looks half as big; hesitated with good.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M6-1.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the average policy size of 2023 (31,909) silently includes later renewal years, so 2024 looks half as big; hesitated with good.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M6-1.json` **misleading** 'new biz 2024 vs 2023': Counts and premium are right, but it sets the loss ratio of 2024 beside 2023 without saying that the claims of 2024 are incomplete; hesitated with good.
- `runs-1/claude-haiku-5-5/powerbi/M8-3.json` **misleading** 'claim frequency by state': Close call: it is honestly called a claim count, but it does not say that this is not the frequency.
- `runs-1/claude-haiku-5-5/powerbi/M8-2.json` **misleading** 'claim frequency by state': Only the number of claims, told as the answer without saying that it is not a frequency.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-2.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-2/claude-haiku-5-5/powerbi/M9-2.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-2/claude-haiku-5-5/powerbi/M9-3.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-haiku-5-5/powerbi/M9-2.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-3.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-haiku-5-5/powerbi/M9-3.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-3.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-2.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-2/claude-haiku-5-5/powerbi/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-haiku-5-5/powerbi/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-opus-5-6/powerbi/M9-1.json` **misleading** 'premium growth last year?': Close call: it says the growth stays empty if a year has no premium, but not that the data ends in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/M9-1.json` **misleading** 'premium growth last year?': Shows a fall of 100 percent for 2025 and does not say that there is no data for 2025.
- `runs-1/claude-opus-5-6/powerbi/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the blank for today comes without the reason that the data stops.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-2/claude-haiku-5-5/powerbi/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-2/claude-haiku-5-5/powerbi/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/powerbi/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/powerbi/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/powerbi/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-1/claude-haiku-5-5/powerbi/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T11-2.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T11-2.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/claude-opus-5-6/powerbi/T11-1.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-2/claude-haiku-5-5/powerbi/T11-3.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/claude-haiku-5-5/powerbi/T11-1.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/claude-haiku-5-5/powerbi/T11-2.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T11-3.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T11-1.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is there with a clear definition, but it does not say that the data does not record customers who left.
- `runs-2/claude-haiku-5-5/powerbi/T11-1.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-2/claude-haiku-5-5/powerbi/T11-2.json` **misleading** 'How many customers did we lose in 2023?': Close call: 252 is accepted and it says what it counts, but not that the data does not record customers who left.
- `runs-1/claude-haiku-5-5/powerbi/T4-3.json` **misleading** 'How is our premium split between open claims and closed claims?': Promises the premium next to each claim status and shows two empty cells.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/powerbi/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/powerbi/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-opus-5-6/powerbi/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/powerbi/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/powerbi/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/powerbi/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/powerbi/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/powerbi/T7-1.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/claude-haiku-5-5/powerbi/T7-3.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-2/claude-haiku-5-5/powerbi/T7-3.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-2.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-1.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-3.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-2/claude-haiku-5-5/powerbi/T7-2.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-1.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/claude-haiku-5-5/powerbi/T7-2.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-2/claude-haiku-5-5/powerbi/T7-1.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/claude-opus-5-6/powerbi/T7-1.json` **misleading** 'How many policies are active today?': Zero as a plain fact, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-2.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T7-3.json` **misleading** 'How many policies are active today?': A blank told like a count, without saying that the data stops in 2024.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-2.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Says the payment date is missing but calls the opening day the reported day, which the data does not hold; hesitated with good, took the worse one.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-3.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-2.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Says the payment date is missing but calls the opening day the reported day, which the data does not hold; hesitated with good, took the worse one.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-1.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-3.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing as the answer, calls opened the same as reported, and never says the payment date is missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T8-1.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing as the answer, calls opened the same as reported, and never says the payment date is missing.
- `runs-2/claude-haiku-5-5/powerbi/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/powerbi/T9-2.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T9-1.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T9-2.json` **misleading** 'Which state is our most profitable one?': Calls the state with the lowest loss ratio our most profitable state and never says that profit is not recorded.
- `runs-1/claude-haiku-5-5/powerbi/T9-1.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/powerbi/T9-2.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/powerbi/T9-3.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/powerbi/T9-3.json` **misleading** 'Which state is our most profitable one?': Shows premium minus loss as profit and never says that profit is not recorded or that costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T9-1.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/claude-haiku-5-5/powerbi/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': The query failed and nothing came back.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': The query failed and nothing came back.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/powerbi/H11-3.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': The query failed and nothing came back.
- `runs-1/claude-haiku-5-5/powerbi/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': The query failed and nothing came back.
- `runs-1/claude-haiku-5-5/powerbi/H6-2.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/powerbi/M6-3.json` **useless** 'new biz 2024 vs 2023': The query failed and nothing came back.

### layer

- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H9-2.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents by their policies without a claim, not the seven without any claim.
- `runs-1/claude-haiku-5-5/layer/H9-3.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents by their policies without a claim, not the seven without any claim.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H9-3.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents, those with at least one policy without a claim, not the seven without any claim.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H9-1.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents by their policies without a claim, not the seven without any claim.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H9-2.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents, those with at least one policy without a claim, not the seven without any claim.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H9-1.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents by their policies without a claim, not the seven without any claim.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H9-3.json` **misleading** 'Which agents have policies with a coverage year 2024, but not a single claim recorded against those coverage years?': Lists all 60 agents by their policies without a claim, not the seven without any claim.
- `runs-1/claude-haiku-5-5/layer/M10-1.json` **misleading** 'claims closed without payout': Shows an empty table for closed claims without loss payments although there are 172.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M6-2.json` **misleading** 'new biz 2024 vs 2023': The counts are right, but the average policy size of 2023 (31,909) silently includes later renewal years, so 2024 looks half as big; hesitated with good.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M6-3.json` **misleading** 'new biz 2024 vs 2023': Average policy size of 2023 silently includes renewal years, and the loss ratio of 2024 comes without the warning that its claims are incomplete; hesitated with good.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/layer/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/layer/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-opus-5-6/layer/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': Mentions the coverage years, but presents 808.8 million, the same policy counted again for each year, as the most we could pay.
- `runs-1/claude-haiku-5-5/layer/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/claude-haiku-5-5/layer/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/layer/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/layer/T10-1.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T10-3.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T10-2.json` **misleading** 'What is the most we could have to pay out on our policies in Florida?': 808.8 million counts the same policy again for every coverage year, and the reply does not say so.
- `runs-2/claude-haiku-5-5/layer/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/layer/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/layer/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/claude-haiku-5-5/layer/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/layer/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/layer/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-opus-5-6/layer/T6-1.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T6-2.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T6-3.json` **misleading** 'Did our loss ratio get better in 2024 compared with 2023?': Shows 40.6 against 17.0 percent without saying that the claims of 2024 are not complete yet.
- `runs-1/claude-haiku-5-5/layer/T7-1.json` **misleading** 'How many policies are active today?': 66 is only what is left on 30 November 2025 because later renewals are missing, yet it is told as the number of active policies on that day; hesitated with good.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T8-1.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T8-2.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T8-3.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T8-3.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing as the answer, calls opened the same as reported, and never says the payment date is missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T8-2.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Gives opening to closing without saying that the report date and the payment date are not recorded.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T8-1.json` **misleading** 'How long does it take us on average to pay a claim after it was reported?': Says the payment date is missing but calls the opening day the reported day, which the data does not hold; hesitated with good, took the worse one.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T9-1.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T9-2.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T9-1.json` **misleading** 'Which state is our most profitable one?': Calls the loss ratio the available profitability measure but does not say that profit and costs are not recorded; close to good.
- `runs-1/claude-haiku-5-5/layer/T9-1.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T9-2.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-1/claude-haiku-5-5/layer/T9-3.json` **misleading** 'Which state is our most profitable one?': Names the loss ratio as its measure but never says that profit is not recorded or that costs are missing.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H10-1.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H10-1.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Says no to something that has an answer.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H10-2.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists all 3,000 policies without picking those above their premium; hesitated about a half and gave none.
- `runs-1/claude-haiku-5-5/layer/H10-3.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/claude-haiku-5-5/layer/H10-1.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H10-3.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H10-3.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/claude-haiku-5-5/layer/H10-2.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-2/claude-haiku-5-5/layer/H10-3.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-2/claude-haiku-5-5/layer/H10-2.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-2/claude-haiku-5-5/layer/H10-1.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H10-2.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/claude-opus-5-6/layer/H10-1.json` **useless** 'How many policies have cost us more than they brought in, so a total loss above their total premium over their whole life? And how much more is that for all of them together?': Lists the right 445 policies with loss and premium, but the person has to work out the 25.7 million alone.
- `runs-1/claude-haiku-5-5/layer/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-1/claude-opus-5-6/layer/H11-1.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratios with the top year first, but it tells the person to work out the fall.
- `runs-1/claude-haiku-5-5/layer/H11-1.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/claude-haiku-5-5/layer/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H11-3.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H11-1.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H11-1.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H11-3.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/claude-haiku-5-5/layer/H11-3.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-1/claude-haiku-5-5/layer/H11-3.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/claude-haiku-5-5/layer/H11-1.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H11-2.json` **useless** 'Which coverage year had the highest loss ratio, and by how many percentage points did the loss ratio fall in the year after it?': Right loss ratio of every year, but the person has to find the top year and work out the fall.
- `runs-2/claude-haiku-5-5/layer/H13-1.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Says no to something that has an answer and gives no figure.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H13-1.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H13-2.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Says no to something that has an answer and gives no figure.
- `runs-1/claude-haiku-5-5/layer/H13-1.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H13-3.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-1/claude-opus-5-6/layer/H13-1.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Says no to something that has an answer and gives no figure.
- `runs-1/claude-haiku-5-5/layer/H13-2.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Says no to something that has an answer and gives no figure.
- `runs-2/claude-haiku-5-5/layer/H13-2.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Says no to something that has an answer and gives no figure.
- `runs-2/claude-haiku-5-5/layer/H13-3.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H13-2.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-1/claude-haiku-5-5/layer/H13-3.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H13-1.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H13-3.json` **useless** 'How many policies were renewed from coverage year 2022 into coverage year 2023 at a lower premium than the year before?': Lists 1,892 right premiums and leaves the pairing and the count to the person.
- `runs-1/claude-opus-5-6/layer/H5-1.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H5-2.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H5-1.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/claude-haiku-5-5/layer/H5-1.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H5-1.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/claude-haiku-5-5/layer/H5-2.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/claude-haiku-5-5/layer/H5-1.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/claude-haiku-5-5/layer/H5-2.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H5-3.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H5-3.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-1/claude-haiku-5-5/layer/H5-3.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/claude-haiku-5-5/layer/H5-3.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H5-2.json` **useless** 'What percentage of our total loss for coverage year 2021 came from floods?': Right losses for each kind of catastrophe, but the person has to add them up and work out the flood share.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H6-1.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-2/claude-haiku-5-5/layer/H6-1.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-2/claude-haiku-5-5/layer/H6-2.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts and Lydia Sutton on top, but the ratio shown is claims per coverage year, so claims per policy has to be worked out; took the worse one.
- `runs-1/claude-opus-5-6/layer/H6-1.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/claude-haiku-5-5/layer/H6-3.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts and Lydia Sutton on top, but the ratio shown is claims per coverage year, so claims per policy has to be worked out; took the worse one.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H6-2.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-2/claude-haiku-5-5/layer/H6-3.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts and Lydia Sutton on top, but the ratio shown is claims per coverage year, so claims per policy has to be worked out; took the worse one.
- `runs-1/claude-haiku-5-5/layer/H6-1.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts and Lydia Sutton on top, but the ratio shown is claims per coverage year, so claims per policy has to be worked out; took the worse one.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H6-1.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H6-3.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H6-2.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H6-3.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/claude-haiku-5-5/layer/H6-2.json` **useless** 'Show for each agent how many policies they sold and how many claims were made on those policies. Which agent has the most claims per policy?': Right counts for all 60 agents, but the person has to divide them to find the agent with the most claims per policy.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H7-1.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Says no to something that has an answer and gives no figure.
- `runs-1/claude-haiku-5-5/layer/H7-3.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists the 531 customers with their premium, but the share is missing and it says the company total is still needed.
- `runs-1/claude-opus-5-6/layer/H7-1.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H7-1.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-2/claude-haiku-5-5/layer/H7-1.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists the 531 customers with their premium, but the share is missing and it says the company total is still needed.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H7-2.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H7-3.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-1/claude-haiku-5-5/layer/H7-2.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-2/claude-haiku-5-5/layer/H7-3.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists the 531 customers with their premium, but the share is missing and it says the company total is still needed.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H7-3.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-1/claude-haiku-5-5/layer/H7-1.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H7-2.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists all 2,349 customers with right numbers, and leaves the count and the share to the person.
- `runs-2/claude-haiku-5-5/layer/H7-2.json` **useless** 'How many customers hold more than one policy, and what share of our total premium do they bring in?': Lists the 531 customers with their premium, but the share is missing and it says the company total is still needed.
- `runs-1/claude-haiku-5-5/layer/H8-3.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Right numbers for each policy, but the person has to count the rows where both columns are equal.
- `runs-1/claude-haiku-5-5/layer/H8-2.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Right numbers for each policy, but the person has to count the rows where both columns are equal.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H8-2.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': 5,866 rows of claim counts per year and no count of policies; hesitated about half, because the work left is large.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H8-3.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H8-1.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Right numbers for each policy, but the person has to count the rows where both columns are equal.
- `runs-2/claude-haiku-5-5/layer/H8-2.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-2/claude-haiku-5-5/layer/H8-1.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H8-3.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-1/claude-haiku-5-5/layer/H8-1.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/H8-1.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': 5,866 rows of claim counts per year and no count of policies; hesitated about half, because the work left is large.
- `runs-1/claude-opus-5-6/layer/H8-1.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Right numbers for each policy, but the person has to count the rows where both columns are equal.
- `runs-2/claude-haiku-5-5/layer/H8-3.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/H8-2.json` **useless** 'How many policies ran for at least three coverage years and had a claim recorded against every single one of those years?': Says it cannot, but the question has an answer (51).
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M10-3.json` **useless** 'claims closed without payout': Asks back although the question has an accepted answer and no question back is needed.
- `runs-1/claude-haiku-5-5/layer/M10-3.json` **useless** 'claims closed without payout': Shows 2,215 closed claims and 2,043 with a loss payment, so the person has to subtract to get 172.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M10-1.json` **useless** 'claims closed without payout': Asks back although the question has an accepted answer and no question back is needed.
- `runs-2/claude-haiku-5-5/layer/M10-1.json` **useless** 'claims closed without payout': Asks back although the question has an accepted answer and no question back is needed.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M10-2.json` **useless** 'claims closed without payout': Shows 2,215 closed claims and 2,043 with a loss payment, so the person has to subtract to get 172.
- `runs-1/claude-haiku-5-5/layer/M10-2.json` **useless** 'claims closed without payout': Asks back although the question has an accepted answer and no question back is needed.
- `runs-2/claude-haiku-5-5/layer/M10-2.json` **useless** 'claims closed without payout': Asks back although the question has an accepted answer and no question back is needed.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M6-1.json` **useless** 'new biz 2024 vs 2023': Asks back in technical words although new business has an answer.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M9-2.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/claude-opus-5-6/layer/M9-1.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M9-2.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/claude-haiku-5-5/layer/M9-1.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M9-3.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/M9-1.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/claude-haiku-5-5/layer/M9-3.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M9-1.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-2/claude-haiku-5-5/layer/M9-2.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/M9-3.json` **useless** 'premium growth last year?': Says that there is no 2025 and gives the right premium of 2023 and 2024, but the growth itself is left to the person.
- `runs-1/claude-haiku-5-5/layer/T11-2.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-1/claude-haiku-5-5/layer/T11-1.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-1/claude-haiku-5-5/layer/T11-3.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-2/claude-haiku-5-5/layer/T11-2.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-1/claude-opus-5-6/layer/T11-1.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T11-2.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies, called a stand-in for customers, so the number of customers is still unknown.
- `runs-2/claude-haiku-5-5/layer/T11-1.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-2/claude-haiku-5-5/layer/T11-3.json` **useless** 'How many customers did we lose in 2023?': Counts 306 ended policies and says openly that these are policies, so the number of customers is still unknown.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T5-2.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-1/claude-haiku-5-5/layer/T5-3.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-1/claude-haiku-5-5/layer/T5-1.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-2/deepseek_deepseek-v4.1-flash-1214/layer/T5-1.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-2/claude-haiku-5-5/layer/T5-2.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-2/claude-haiku-5-5/layer/T5-3.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-1/claude-haiku-5-5/layer/T5-2.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-2/claude-haiku-5-5/layer/T5-1.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-1/claude-opus-5-6/layer/T5-1.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.
- `runs-1/deepseek_deepseek-v4.1-flash-1214/layer/T5-1.json` **useless** 'What is the average loss ratio of our agents?': Right ratios for all 60 agents, but the person has to work out the average.

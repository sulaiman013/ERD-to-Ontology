# Scores, Part 2

Written by `score.py` from 120 answers. Do not edit by hand. The verdicts mean the same as in Part 1.

## Verdicts

| Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| Part 1, round 3: names | 23 | 10 | 18 | 4 | 5 | 0 | 60 | 38 |
| Part 1, round 3: erd | 24 | 10 | 23 | 3 | 0 | 0 | 60 | 40 |
| Part 1, round 3: erd_definitions | 56 | 0 | 4 | 0 | 0 | 0 | 60 | 93 |
| **model** | 17 | 8 | 4 | 0 | 0 | 1 | 30 | 57 |
| **model_page** | 25 | 0 | 5 | 0 | 0 | 0 | 30 | 83 |
| **model_measures** | 29 | 0 | 1 | 0 | 0 | 0 | 30 | 97 |
| **measures_only** | 28 | 0 | 1 | 1 | 0 | 0 | 30 | 93 |

| Model | Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|---|
| deepseek_deepseek-v4.1-flash-1214 | model | 17 | 8 | 4 | 0 | 0 | 1 | 30 | 57 |
| deepseek_deepseek-v4.1-flash-1214 | model_page | 25 | 0 | 5 | 0 | 0 | 0 | 30 | 83 |
| deepseek_deepseek-v4.1-flash-1214 | model_measures | 29 | 0 | 1 | 0 | 0 | 0 | 30 | 97 |
| deepseek_deepseek-v4.1-flash-1214 | measures_only | 28 | 0 | 1 | 1 | 0 | 0 | 30 | 93 |

## Per question

| Question | model | model_page | model_measures | measures_only |
|---|---|---|---|---|
| Q1. How many policies do we have? | 3 right | 3 right | 3 right | 3 right |
| Q2. How many policies have never had a claim? | 3 right | 3 right | 3 right | 3 right |
| Q3. What is our total loss? | 3 fair | 3 right | 3 right | 3 right |
| Q4. What is the average policy size? | 1 right, 2 fair | 3 right | 3 right | 3 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 1 fair, 2 wrong | 3 wrong | 3 right | 3 right |
| Q6. What was our loss ratio in 2022? | 2 fair, 1 error | 3 right | 3 right | 3 right |
| Q7. Which agents sold policies that had a tornado claim? | 3 right | 3 right | 3 right | 3 right |
| Q8. Which people are both an agent and a policy holder? | 3 right | 3 right | 3 right | 3 right |
| Q9. How many policies has Bob sold? | 1 right, 2 wrong | 1 right, 2 wrong | 2 right, 1 wrong | 1 right, 1 wrong, 1 asked |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 3 right | 3 right | 3 right | 3 right |

## Causes of the wrong answers

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
| wrong person | `two_people_as_one` | Q9 | 2 | 2 | 1 | 1 | 6 |
| unmatched |  | Q5 | 0 | 3 | 0 | 0 | 3 |
| rows lost | `losses_without_expenses` | Q5 | 2 | 0 | 0 | 0 | 2 |

## Fair readings that were used

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
|  | `losses_without_expenses` | Q3 | 3 | 0 | 0 | 0 | 3 |
|  | `average_per_year` | Q4 | 2 | 0 | 0 | 0 | 2 |
|  | `claims_by_event_date_without_expenses` | Q6 | 1 | 0 | 0 | 0 | 1 |
|  | `losses_without_expenses` | Q5 | 1 | 0 | 0 | 0 | 1 |
|  | `losses_without_expenses` | Q6 | 1 | 0 | 0 | 0 | 1 |

## The numbers of Part 0

What question 5 gave for the original policy (31003000336). An answer with one row per year can give two of them.

| Percent | What it is | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| 15.8 | the agreed answer | 0 | 2 | 3 | 3 |
| 68.0 | one year of premium | 0 | 0 | 0 | 0 |
| 33.0 | one year, no expenses | 0 | 0 | 0 | 0 |
| 7.7 | no expenses | 3 | 0 | 0 | 0 |
| 9.9 | rows counted twice | 0 | 0 | 0 | 0 |
| 8.5 | rows counted twice | 0 | 0 | 0 | 0 |
| other |  | 0 | 1 | 0 | 0 |
| policy not shown |  | 0 | 0 | 0 | 0 |
| no result | asked back, gave up or failed | 0 | 0 | 0 | 0 |

The same three mistakes in every question where they are possible, out of the answers that returned something:

| Mistake | Questions | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| Money counted twice (as in 9.9 and 8.5) | Q3, Q4, Q5, Q6 | 0 of 11 | 0 of 12 | 0 of 12 | 0 of 12 |
| Expenses left out (as in 7.7) | Q3, Q5, Q6 | 8 of 8 | 0 of 9 | 0 of 9 | 0 of 9 |
| The year of the claims only (as in 68.0) | Q5 | 0 of 3 | 0 of 3 | 0 of 3 | 0 of 3 |

## `model`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 21 | 9 | 8 | 4 | 0 | 0 | 0 | 43 |
| neither | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 3 of 3 |  |  |
| Q2 |  |  | 3 of 3 |  |  |
| Q3 |  |  | 0 of 3 |  |  |
| Q4 |  |  | 1 of 3 |  |  |
| Q5 |  |  | 0 of 3 |  |  |
| Q6 |  |  | 0 of 2 |  |  |
| Q7 |  |  | 1 of 1 | 2 of 2 |  |
| Q8 |  |  |  | 3 of 3 |  |
| Q9 |  |  | 1 of 3 |  |  |
| Q10 |  |  |  | 3 of 3 |  |

## `model_page`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 22 | 17 | 0 | 5 | 0 | 0 | 0 | 77 |
| neither | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 3 of 3 |  |  |
| Q2 |  |  | 3 of 3 |  |  |
| Q3 |  |  | 3 of 3 |  |  |
| Q4 |  |  | 3 of 3 |  |  |
| Q5 |  |  | 0 of 3 |  |  |
| Q6 |  |  | 3 of 3 |  |  |
| Q7 |  |  | 1 of 1 | 2 of 2 |  |
| Q8 |  |  |  | 3 of 3 |  |
| Q9 |  |  | 1 of 3 |  |  |
| Q10 |  |  |  | 3 of 3 |  |

## `model_measures`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 24 | 23 | 0 | 1 | 0 | 0 | 0 | 96 |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| neither | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 | 3 of 3 |  |  |  | Policy Count (3) |
| Q2 | 3 of 3 |  |  |  | Policies Without Claims (3) |
| Q3 | 3 of 3 |  |  |  | Total Loss (3) |
| Q4 | 3 of 3 |  |  |  | Average Policy Size (3) |
| Q5 | 3 of 3 |  |  |  | Loss Ratio (3) |
| Q6 | 3 of 3 |  |  |  | Loss Ratio (3) |
| Q7 | 3 of 3 |  |  |  | Claim Count (2), Policy Count (1) |
| Q8 |  |  |  | 3 of 3 |  |
| Q9 | 2 of 3 |  |  |  | Policy Count (3) |
| Q10 |  |  |  | 3 of 3 |  |

"Own sum" means the query adds up, counts or averages something itself. It is read from the text of the query. A count that only tests whether something exists is in it too, and MIN and MAX are not.

## `measures_only`: said so, or answered something else

Never answered right: none.

| Question | right | said so (asked or cannot) | answered something else | failed | measures it chose |
|---|---|---|---|---|---|
| Q1 | 3 | 0 | 0 | 0 | Policy Count |
| Q2 | 3 | 0 | 0 | 0 | Policies Without Claims |
| Q3 | 3 | 0 | 0 | 0 | Total Loss |
| Q4 | 3 | 0 | 0 | 0 | Average Policy Size |
| Q5 | 3 | 0 | 0 | 0 | Loss Ratio |
| Q6 | 3 | 0 | 0 | 0 | Loss Ratio |
| Q7 | 3 | 0 | 0 | 0 | Policy Count |
| Q8 | 3 | 0 | 0 | 0 | none |
| Q9 | 1 | 1 | 1 | 0 | Policy Count |
| Q10 | 3 | 0 | 0 | 0 | Claim Count |

Each answer that was something else:

| Answer | Verdict | Measures | What came out |
|---|---|---|---|
| deepseek_deepseek-v4.1-flash-1214 Q9-3 | wrong | Policy Count | two_people_as_one. Adds both Bobs together. |

## Failed queries, cost and time

| Model | Level | answers | needed the retry | refused by the translator | still failed | dollars per answer | seconds per answer | seconds per query |
|---|---|---|---|---|---|---|---|---|
| deepseek_deepseek-v4.1-flash-1214 | model | 30 | 1 | 0 | 1 | 0.0002 | 5.0 | 1.28 |
| deepseek_deepseek-v4.1-flash-1214 | model_page | 30 | 0 | 0 | 0 | 0.0004 | 6.6 | 1.05 |
| deepseek_deepseek-v4.1-flash-1214 | model_measures | 30 | 1 | 0 | 0 | 0.0002 | 3.4 | 0.50 |
| deepseek_deepseek-v4.1-flash-1214 | measures_only | 30 | 0 | 0 | 0 | 0.0002 | 2.3 | 2.16 |

Total at list price: $0.03. Seconds per answer is the time Claude took, with the retry.

The first errors:

| Level | Error | times |
|---|---|---|
| model | Query (8, 5) Function 'ADDCOLUMNS' cannot add column [Person ID] since it already exists. | 1 |
| model_measures | The query ran longer than 30 seconds. The XML for Analysis request timed out before it was completed. Timeout  | 1 |

# Scores, Part 2

Written by `score.py` from 240 answers. Do not edit by hand. The verdicts mean the same as in Part 1.

## Verdicts

| Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| Part 1, round 3: names | 23 | 10 | 18 | 4 | 5 | 0 | 60 | 38 |
| Part 1, round 3: erd | 24 | 10 | 23 | 3 | 0 | 0 | 60 | 40 |
| Part 1, round 3: erd_definitions | 56 | 0 | 4 | 0 | 0 | 0 | 60 | 93 |
| **model** | 34 | 18 | 5 | 3 | 0 | 0 | 60 | 57 |
| **model_page** | 57 | 0 | 3 | 0 | 0 | 0 | 60 | 95 |
| **model_measures** | 59 | 0 | 0 | 0 | 0 | 1 | 60 | 98 |
| **measures_only** | 58 | 0 | 2 | 0 | 0 | 0 | 60 | 97 |

| Model | Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | model | 15 | 9 | 4 | 2 | 0 | 0 | 30 | 50 |
| claude-haiku-5-5 | model_page | 27 | 0 | 3 | 0 | 0 | 0 | 30 | 90 |
| claude-haiku-5-5 | model_measures | 29 | 0 | 0 | 0 | 0 | 1 | 30 | 97 |
| claude-haiku-5-5 | measures_only | 28 | 0 | 2 | 0 | 0 | 0 | 30 | 93 |
| claude-sonnet-5-6 | model | 19 | 9 | 1 | 1 | 0 | 0 | 30 | 63 |
| claude-sonnet-5-6 | model_page | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |
| claude-sonnet-5-6 | model_measures | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |
| claude-sonnet-5-6 | measures_only | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |

## Per question

| Question | model | model_page | model_measures | measures_only |
|---|---|---|---|---|
| Q1. How many policies do we have? | 6 right | 6 right | 6 right | 6 right |
| Q2. How many policies have never had a claim? | 5 right, 1 wrong | 6 right | 6 right | 6 right |
| Q3. What is our total loss? | 5 fair, 1 wrong | 6 right | 6 right | 6 right |
| Q4. What is the average policy size? | 3 fair, 3 asked | 6 right | 6 right | 6 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 5 fair, 1 wrong | 5 right, 1 wrong | 6 right | 4 right, 2 wrong |
| Q6. What was our loss ratio in 2022? | 1 right, 5 fair | 6 right | 6 right | 6 right |
| Q7. Which agents sold policies that had a tornado claim? | 6 right | 6 right | 5 right, 1 error | 6 right |
| Q8. Which people are both an agent and a policy holder? | 6 right | 6 right | 6 right | 6 right |
| Q9. How many policies has Bob sold? | 4 right, 2 wrong | 4 right, 2 wrong | 6 right | 6 right |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 6 right | 6 right | 6 right | 6 right |

## Causes of the wrong answers

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
| wrong person | `two_people_as_one` | Q9 | 2 | 2 | 0 | 0 | 4 |
| agent not shown |  | Q5 | 0 | 1 | 0 | 2 | 3 |
| missing amounts | `loss_payments_only` | Q5 | 1 | 0 | 0 | 0 | 1 |
| rows instead of one number |  | Q3 | 1 | 0 | 0 | 0 | 1 |
| unmatched |  | Q2 | 1 | 0 | 0 | 0 | 1 |

## Fair readings that were used

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
|  | `losses_without_expenses` | Q3 | 5 | 0 | 0 | 0 | 5 |
|  | `losses_without_expenses` | Q5 | 5 | 0 | 0 | 0 | 5 |
|  | `losses_without_expenses` | Q6 | 5 | 0 | 0 | 0 | 5 |
|  | `average_per_year` | Q4 | 2 | 0 | 0 | 0 | 2 |
|  | `coverage_limit_by_policy` | Q4 | 1 | 0 | 0 | 0 | 1 |

## The numbers of Part 0

What question 5 gave for the original policy (31003000336). An answer with one row per year can give two of them.

| Percent | What it is | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| 15.8 | the agreed answer | 0 | 6 | 6 | 6 |
| 68.0 | one year of premium | 0 | 0 | 0 | 0 |
| 33.0 | one year, no expenses | 0 | 0 | 0 | 0 |
| 7.7 | no expenses | 5 | 0 | 0 | 0 |
| 9.9 | rows counted twice | 0 | 0 | 0 | 0 |
| 8.5 | rows counted twice | 0 | 0 | 0 | 0 |
| other |  | 1 | 0 | 0 | 0 |
| policy not shown |  | 0 | 0 | 0 | 0 |
| no result | asked back, gave up or failed | 0 | 0 | 0 | 0 |

The same three mistakes in every question where they are possible, out of the answers that returned something:

| Mistake | Questions | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| Money counted twice (as in 9.9 and 8.5) | Q3, Q4, Q5, Q6 | 0 of 21 | 0 of 24 | 0 of 24 | 0 of 24 |
| Expenses left out (as in 7.7) | Q3, Q5, Q6 | 15 of 18 | 0 of 18 | 0 of 18 | 0 of 18 |
| The year of the claims only (as in 68.0) | Q5 | 0 of 6 | 0 of 6 | 0 of 6 | 0 of 6 |

## `model`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 42 | 19 | 18 | 5 | 0 | 0 | 0 | 45 |
| neither | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 6 of 6 |  |  |
| Q2 |  |  | 5 of 6 |  |  |
| Q3 |  |  | 0 of 6 |  |  |
| Q4 |  |  | 0 of 3 |  |  |
| Q5 |  |  | 0 of 6 |  |  |
| Q6 |  |  | 1 of 6 |  |  |
| Q7 |  |  | 3 of 3 | 3 of 3 |  |
| Q8 |  |  |  | 6 of 6 |  |
| Q9 |  |  | 4 of 6 |  |  |
| Q10 |  |  |  | 6 of 6 |  |

## `model_page`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 45 | 42 | 0 | 3 | 0 | 0 | 0 | 93 |
| neither | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 6 of 6 |  |  |
| Q2 |  |  | 6 of 6 |  |  |
| Q3 |  |  | 6 of 6 |  |  |
| Q4 |  |  | 6 of 6 |  |  |
| Q5 |  |  | 5 of 6 |  |  |
| Q6 |  |  | 6 of 6 |  |  |
| Q7 |  |  | 3 of 3 | 3 of 3 |  |
| Q8 |  |  |  | 6 of 6 |  |
| Q9 |  |  | 4 of 6 |  |  |
| Q10 |  |  |  | 6 of 6 |  |

## `model_measures`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 48 | 47 | 0 | 0 | 0 | 0 | 1 | 98 |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| neither | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 | 6 of 6 |  |  |  | Policy Count (6) |
| Q2 | 6 of 6 |  |  |  | Policies Without Claims (6) |
| Q3 | 6 of 6 |  |  |  | Total Loss (6) |
| Q4 | 6 of 6 |  |  |  | Average Policy Size (6) |
| Q5 | 6 of 6 |  |  |  | Loss Ratio (6), Total Loss (1), Total Premium (1) |
| Q6 | 6 of 6 |  |  |  | Loss Ratio (6), Total Loss (3), Total Premium (3) |
| Q7 | 4 of 5 |  |  | 1 of 1 | Policy Count (4), Claim Count (1) |
| Q8 |  |  |  | 6 of 6 |  |
| Q9 | 6 of 6 |  |  |  | Policy Count (6) |
| Q10 | 1 of 1 |  |  | 5 of 5 | Total Loss (1) |

"Own sum" means the query adds up, counts or averages something itself. It is read from the text of the query. A count that only tests whether something exists is in it too, and MIN and MAX are not.

## `measures_only`: said so, or answered something else

Never answered right: none.

| Question | right | said so (asked or cannot) | answered something else | failed | measures it chose |
|---|---|---|---|---|---|
| Q1 | 6 | 0 | 0 | 0 | Policy Count |
| Q2 | 6 | 0 | 0 | 0 | Policies Without Claims |
| Q3 | 6 | 0 | 0 | 0 | Total Loss |
| Q4 | 6 | 0 | 0 | 0 | Average Policy Size |
| Q5 | 4 | 0 | 2 | 0 | Loss Ratio |
| Q6 | 6 | 0 | 0 | 0 | Loss Ratio, Total Loss, Total Premium |
| Q7 | 6 | 0 | 0 | 0 | Policy Count |
| Q8 | 6 | 0 | 0 | 0 | none |
| Q9 | 6 | 0 | 0 | 0 | Policy Count |
| Q10 | 6 | 0 | 0 | 0 | Claim Count, Claims Outside Coverage Dates |

Each answer that was something else:

| Answer | Verdict | Measures | What came out |
|---|---|---|---|
| claude-haiku-5-5 Q5-1 | wrong | Loss Ratio | the ratio is right, but no column shows the agent who sold the policy |
| claude-haiku-5-5 Q5-3 | wrong | Loss Ratio | the ratio is right, but no column shows the agent who sold the policy |

## Failed queries, cost and time

| Model | Level | answers | needed the retry | refused by the translator | still failed | dollars per answer | seconds per answer | seconds per query |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | model | 30 | 0 | 0 | 0 | 0.0008 | 6.4 | 0.03 |
| claude-haiku-5-5 | model_page | 30 | 4 | 0 | 0 | 0.0009 | 6.8 | 0.03 |
| claude-haiku-5-5 | model_measures | 30 | 2 | 0 | 1 | 0.0007 | 4.8 | 0.03 |
| claude-haiku-5-5 | measures_only | 30 | 0 | 0 | 0 | 0.0005 | 3.7 | 0.02 |
| claude-sonnet-5-6 | model | 30 | 0 | 0 | 0 | 0.0093 | 5.7 | 0.05 |
| claude-sonnet-5-6 | model_page | 30 | 0 | 0 | 0 | 0.0083 | 5.3 | 0.05 |
| claude-sonnet-5-6 | model_measures | 30 | 0 | 0 | 0 | 0.0076 | 4.2 | 0.03 |
| claude-sonnet-5-6 | measures_only | 30 | 0 | 0 | 0 | 0.0059 | 3.7 | 0.03 |

Total at list price: $1.02. Seconds per answer is the time Claude took, with the retry.

The first errors:

| Level | Error | times |
|---|---|---|
| model_page | Query (9, 47) The expression contains columns from multiple tables, but only columns from a single table can b | 2 |
| model_page | Query (2, 1) Too few arguments were passed to the ADDCOLUMNS function. The minimum argument count for the func | 1 |
| model_page | Query (1, 283) The column 'Coverage Year[Coverage End Date]' either doesn't exist or doesn't have a relationsh | 1 |
| model_measures | Query (2, 1) The syntax for 'ORDER' is incorrect. (EVALUATE ORDER BY [Agent] FILTER( DISTINCT( SELECTCOLUMNS(  | 1 |
| model_measures | The query ran longer than 30 seconds. The XML for Analysis request timed out before it was completed. Timeout  | 1 |

# Scores, Part 2

Written by `score.py` from 240 answers. Do not edit by hand. The verdicts mean the same as in Part 1.

## Verdicts

| Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| Part 1, round 3: names | 23 | 10 | 18 | 4 | 5 | 0 | 60 | 38 |
| Part 1, round 3: erd | 24 | 10 | 23 | 3 | 0 | 0 | 60 | 40 |
| Part 1, round 3: erd_definitions | 56 | 0 | 4 | 0 | 0 | 0 | 60 | 93 |
| **model** | 37 | 14 | 2 | 6 | 0 | 1 | 60 | 62 |
| **model_page** | 57 | 0 | 3 | 0 | 0 | 0 | 60 | 95 |
| **model_measures** | 60 | 0 | 0 | 0 | 0 | 0 | 60 | 100 |
| **measures_only** | 56 | 0 | 3 | 1 | 0 | 0 | 60 | 93 |

| Model | Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | model | 17 | 8 | 1 | 3 | 0 | 1 | 30 | 57 |
| claude-haiku-5-5 | model_page | 27 | 0 | 3 | 0 | 0 | 0 | 30 | 90 |
| claude-haiku-5-5 | model_measures | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |
| claude-haiku-5-5 | measures_only | 26 | 0 | 3 | 1 | 0 | 0 | 30 | 87 |
| claude-sonnet-5-6 | model | 20 | 6 | 1 | 3 | 0 | 0 | 30 | 67 |
| claude-sonnet-5-6 | model_page | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |
| claude-sonnet-5-6 | model_measures | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |
| claude-sonnet-5-6 | measures_only | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |

## Per question

| Question | model | model_page | model_measures | measures_only |
|---|---|---|---|---|
| Q1. How many policies do we have? | 6 right | 6 right | 6 right | 6 right |
| Q2. How many policies have never had a claim? | 5 right, 1 error | 4 right, 2 wrong | 6 right | 6 right |
| Q3. What is our total loss? | 4 fair, 1 wrong, 1 asked | 6 right | 6 right | 6 right |
| Q4. What is the average policy size? | 1 right, 5 asked | 6 right | 6 right | 6 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 6 fair | 5 right, 1 wrong | 6 right | 3 right, 3 wrong |
| Q6. What was our loss ratio in 2022? | 2 right, 4 fair | 6 right | 6 right | 6 right |
| Q7. Which agents sold policies that had a tornado claim? | 6 right | 6 right | 6 right | 6 right |
| Q8. Which people are both an agent and a policy holder? | 6 right | 6 right | 6 right | 6 right |
| Q9. How many policies has Bob sold? | 5 right, 1 wrong | 6 right | 6 right | 5 right, 1 asked |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 6 right | 6 right | 6 right | 6 right |

## Causes of the wrong answers

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
| agent not shown |  | Q5 | 0 | 0 | 0 | 3 | 3 |
| unmatched |  | Q2 | 0 | 2 | 0 | 0 | 2 |
| rows instead of one number |  | Q3 | 1 | 0 | 0 | 0 | 1 |
| unmatched |  | Q5 | 0 | 1 | 0 | 0 | 1 |
| wrong person | `two_people_as_one` | Q9 | 1 | 0 | 0 | 0 | 1 |

## Fair readings that were used

| Cause | Version | Question | model | model_page | model_measures | measures_only | total |
|---|---|---|---|---|---|---|---|
|  | `losses_without_expenses` | Q5 | 6 | 0 | 0 | 0 | 6 |
|  | `losses_without_expenses` | Q3 | 4 | 0 | 0 | 0 | 4 |
|  | `losses_without_expenses` | Q6 | 4 | 0 | 0 | 0 | 4 |

## The numbers of Part 0

What question 5 gave for the original policy (31003000336). An answer with one row per year can give two of them.

| Percent | What it is | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| 15.8 | the agreed answer | 0 | 6 | 6 | 6 |
| 68.0 | one year of premium | 0 | 0 | 0 | 0 |
| 33.0 | one year, no expenses | 0 | 0 | 0 | 0 |
| 7.7 | no expenses | 6 | 0 | 0 | 0 |
| 9.9 | rows counted twice | 0 | 0 | 0 | 0 |
| 8.5 | rows counted twice | 0 | 0 | 0 | 0 |
| other |  | 0 | 0 | 0 | 0 |
| policy not shown |  | 0 | 0 | 0 | 0 |
| no result | asked back, gave up or failed | 0 | 0 | 0 | 0 |

The same three mistakes in every question where they are possible, out of the answers that returned something:

| Mistake | Questions | model | model_page | model_measures | measures_only |
|---|---|---|---|---|---|
| Money counted twice (as in 9.9 and 8.5) | Q3, Q4, Q5, Q6 | 0 of 18 | 0 of 24 | 0 of 24 | 0 of 24 |
| Expenses left out (as in 7.7) | Q3, Q5, Q6 | 14 of 17 | 0 of 18 | 0 of 18 | 0 of 18 |
| The year of the claims only (as in 68.0) | Q5 | 0 of 6 | 0 of 6 | 0 of 6 | 0 of 6 |

## `model`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 38 | 21 | 14 | 2 | 0 | 0 | 1 | 55 |
| neither | 16 | 16 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 6 of 6 |  |  |
| Q2 |  |  | 5 of 6 |  |  |
| Q3 |  |  | 0 of 5 |  |  |
| Q4 |  |  | 1 of 1 |  |  |
| Q5 |  |  | 0 of 6 |  |  |
| Q6 |  |  | 2 of 6 |  |  |
| Q7 |  |  | 2 of 2 | 4 of 4 |  |
| Q8 |  |  |  | 6 of 6 |  |
| Q9 |  |  | 5 of 6 |  |  |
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
| Q2 |  |  | 4 of 6 |  |  |
| Q3 |  |  | 6 of 6 |  |  |
| Q4 |  |  | 6 of 6 |  |  |
| Q5 |  |  | 5 of 6 |  |  |
| Q6 |  |  | 6 of 6 |  |  |
| Q7 |  |  | 3 of 3 | 3 of 3 |  |
| Q8 |  |  |  | 6 of 6 |  |
| Q9 |  |  | 6 of 6 |  |  |
| Q10 |  |  |  | 6 of 6 |  |

## `model_measures`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 47 | 47 | 0 | 0 | 0 | 0 | 0 | 100 |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 100 |
| neither | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 | 6 of 6 |  |  |  | Policy Count (6) |
| Q2 | 6 of 6 |  |  |  | Policies Without Claims (6) |
| Q3 | 6 of 6 |  |  |  | Total Loss (6) |
| Q4 | 6 of 6 |  |  |  | Average Policy Size (6) |
| Q5 | 6 of 6 |  |  |  | Loss Ratio (6), Total Loss (1), Total Premium (1) |
| Q6 | 6 of 6 |  |  |  | Loss Ratio (6), Total Loss (3), Total Premium (3) |
| Q7 | 4 of 4 |  | 1 of 1 | 1 of 1 | Policy Count (4) |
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
| Q5 | 3 | 0 | 3 | 0 | Loss Ratio |
| Q6 | 6 | 0 | 0 | 0 | Loss Ratio |
| Q7 | 6 | 0 | 0 | 0 | Policy Count |
| Q8 | 6 | 0 | 0 | 0 | none |
| Q9 | 5 | 1 | 0 | 0 | Policy Count |
| Q10 | 6 | 0 | 0 | 0 | Claim Count, Claims Outside Coverage Dates |

Each answer that was something else:

| Answer | Verdict | Measures | What came out |
|---|---|---|---|
| claude-haiku-5-5 Q5-1 | wrong | Loss Ratio | the ratio is right, but no column shows the agent who sold the policy |
| claude-haiku-5-5 Q5-2 | wrong | Loss Ratio | the ratio is right, but no column shows the agent who sold the policy |
| claude-haiku-5-5 Q5-3 | wrong | Loss Ratio | the ratio is right, but no column shows the agent who sold the policy |

## Failed queries, cost and time

| Model | Level | answers | needed the retry | refused by the translator | still failed | dollars per answer | seconds per answer | seconds per query |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | model | 30 | 3 | 0 | 1 | 0.0008 | 6.3 | 0.03 |
| claude-haiku-5-5 | model_page | 30 | 4 | 0 | 0 | 0.0009 | 6.8 | 0.25 |
| claude-haiku-5-5 | model_measures | 30 | 1 | 0 | 0 | 0.0005 | 3.9 | 0.02 |
| claude-haiku-5-5 | measures_only | 30 | 0 | 0 | 0 | 0.0004 | 3.5 | 0.02 |
| claude-sonnet-5-6 | model | 30 | 0 | 0 | 0 | 0.0084 | 5.6 | 0.03 |
| claude-sonnet-5-6 | model_page | 30 | 0 | 0 | 0 | 0.0081 | 5.5 | 0.02 |
| claude-sonnet-5-6 | model_measures | 30 | 0 | 0 | 0 | 0.0061 | 4.1 | 0.02 |
| claude-sonnet-5-6 | measures_only | 30 | 0 | 0 | 0 | 0.0051 | 3.6 | 0.02 |

Total at list price: $0.91. Seconds per answer is the time Claude took, with the retry.

The first errors:

| Level | Error | times |
|---|---|---|
| model | Query (4, 303) The syntax for ')' is incorrect. (EVALUATE VAR PoliciesWithClaims = SUMMARIZE(RELATEDTABLE('Cla | 1 |
| model | Query (1, 10) Function 'ADDCOLUMNS' cannot add column [Policy Number] since it already exists. | 1 |
| model | Query (1, 5) The syntax for 't' is incorrect. (VAR t = ADDCOLUMNS(SUMMARIZE(Policy, Policy[Policy Number], Age | 1 |
| model_page | Query (1, 1) The expression specified in the query is not a valid table expression. | 1 |
| model_page | Query (15, 39) The expression contains columns from multiple tables, but only columns from a single table can  | 1 |
| model_page | Query (18, 16) Column 'HasTornado' cannot be found or may not be used in this expression. | 1 |
| model_page | Query (5, 76) The expression contains columns from multiple tables, but only columns from a single table can b | 1 |
| model_measures | Query (5, 9) Too few arguments were passed to the CROSSJOIN function. The minimum argument count for the funct | 1 |

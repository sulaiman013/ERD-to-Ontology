# Scores, Part 2

Written by `score.py` from 60 answers. Do not edit by hand. The verdicts mean the same as in Part 1.

## Verdicts

| Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| Part 1, round 3: names | 23 | 10 | 18 | 4 | 5 | 0 | 60 | 38 |
| Part 1, round 3: erd | 24 | 10 | 23 | 3 | 0 | 0 | 60 | 40 |
| Part 1, round 3: erd_definitions | 56 | 0 | 4 | 0 | 0 | 0 | 60 | 93 |
| **model** | 25 | 0 | 5 | 0 | 0 | 0 | 30 | 83 |
| **model_measures** | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |

| Model | Level | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|---|
| claude-opus-5-6 | model | 25 | 0 | 5 | 0 | 0 | 0 | 30 | 83 |
| claude-opus-5-6 | model_measures | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |

## Per question

| Question | model | model_measures |
|---|---|---|
| Q1. How many policies do we have? | 3 right | 3 right |
| Q2. How many policies have never had a claim? | 3 right | 3 right |
| Q3. What is our total loss? | 3 wrong | 3 right |
| Q4. What is the average policy size? | 3 right | 3 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 3 right | 3 right |
| Q6. What was our loss ratio in 2022? | 1 right, 2 wrong | 3 right |
| Q7. Which agents sold policies that had a tornado claim? | 3 right | 3 right |
| Q8. Which people are both an agent and a policy holder? | 3 right | 3 right |
| Q9. How many policies has Bob sold? | 3 right | 3 right |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 3 right | 3 right |

## Causes of the wrong answers

| Cause | Version | Question | model | model_measures | total |
|---|---|---|---|---|---|
| rows instead of one number |  | Q3 | 3 | 0 | 3 |
| rows instead of one number |  | Q6 | 2 | 0 | 2 |

## Fair readings that were used

None.

## The numbers of Part 0

What question 5 gave for the original policy (31003000336). An answer with one row per year can give two of them.

| Percent | What it is | model | model_measures |
|---|---|---|---|
| 15.8 | the agreed answer | 3 | 3 |
| 68.0 | one year of premium | 0 | 0 |
| 33.0 | one year, no expenses | 0 | 0 |
| 7.7 | no expenses | 0 | 0 |
| 9.9 | rows counted twice | 0 | 0 |
| 8.5 | rows counted twice | 0 | 0 |
| other |  | 0 | 0 |
| policy not shown |  | 0 | 0 |
| no result | asked back, gave up or failed | 0 | 0 |

The same three mistakes in every question where they are possible, out of the answers that returned something:

| Mistake | Questions | model | model_measures |
|---|---|---|---|
| Money counted twice (as in 9.9 and 8.5) | Q3, Q4, Q5, Q6 | 0 of 12 | 0 of 12 |
| Expenses left out (as in 7.7) | Q3, Q5, Q6 | 0 of 9 | 0 of 9 |
| The year of the claims only (as in 68.0) | Q5 | 0 of 3 | 0 of 3 |

## `model`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| measure and own sum | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 100 |
| own sum | 23 | 18 | 0 | 5 | 0 | 0 | 0 | 78 |
| neither | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 |  |  | 3 of 3 |  |  |
| Q2 |  |  | 3 of 3 |  |  |
| Q3 |  |  | 0 of 3 |  |  |
| Q4 |  |  | 3 of 3 |  |  |
| Q5 |  | 1 of 1 | 2 of 2 |  | Total Premium (1) |
| Q6 |  |  | 1 of 3 |  |  |
| Q7 |  |  | 3 of 3 |  |  |
| Q8 |  |  |  | 3 of 3 |  |
| Q9 |  |  | 3 of 3 |  |  |
| Q10 |  |  |  | 3 of 3 |  |

## `model_measures`: a measure of the model, or its own sum

| The query used | answers | right | other_fair_reading | wrong | asked | cannot | error | right, percent |
|---|---|---|---|---|---|---|---|---|
| measure | 27 | 27 | 0 | 0 | 0 | 0 | 0 | 100 |
| measure and own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| own sum | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| neither | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 100 |

| Question | measure: right of all | measure and own sum: right of all | own sum: right of all | neither: right of all | measures used |
|---|---|---|---|---|---|
| Q1 | 3 of 3 |  |  |  | Policy Count (3) |
| Q2 | 3 of 3 |  |  |  | Policies Without Claims (3) |
| Q3 | 3 of 3 |  |  |  | Total Loss (3) |
| Q4 | 3 of 3 |  |  |  | Average Policy Size (3) |
| Q5 | 3 of 3 |  |  |  | Loss Ratio (3), Total Loss (3), Total Premium (3) |
| Q6 | 3 of 3 |  |  |  | Loss Ratio (3), Total Loss (3), Total Premium (3) |
| Q7 | 3 of 3 |  |  |  | Claim Count (3), Policies With Claims (3) |
| Q8 |  |  |  | 3 of 3 |  |
| Q9 | 3 of 3 |  |  |  | Policy Count (3) |
| Q10 | 3 of 3 |  |  |  | Total Loss (3) |

"Own sum" means the query adds up, counts or averages something itself. It is read from the text of the query. A count that only tests whether something exists is in it too, and MIN and MAX are not.

## Failed queries, cost and time

| Model | Level | answers | needed the retry | refused by the translator | still failed | dollars per answer | seconds per answer | seconds per query |
|---|---|---|---|---|---|---|---|---|
| claude-opus-5-6 | model | 30 | 0 | 0 | 0 | 0.0175 | 6.8 | 0.03 |
| claude-opus-5-6 | model_measures | 30 | 0 | 0 | 0 | 0.0130 | 3.9 | 0.03 |

Total at list price: $0.91. Seconds per answer is the time Claude took, with the retry.

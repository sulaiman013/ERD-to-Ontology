# Scores, Part 1

Written by `score.py` from 180 answers. Do not edit by hand.

## What counts as a fair reading

Fair means a careful person could take the words that way without a definitions page. It is not the agreed answer, so it is not `right`. Counting money twice, losing rows and naming the wrong person are never fair. The rule is the same in all three contexts. In `erd_definitions` the page rules most of these readings out, so one there means the page was not followed.

| Question | Reading | Why it is fair | In the answer key |
|---|---|---|---|
| Q1 | `in_force_only` | 'Have' can mean the policies still running on the last day of the data. | yes |
| Q3 | `losses_without_expenses` | Insurers often keep the cost of handling claims apart from the loss itself. | yes |
| Q4 | `average_per_year` | Size can mean the premium of one year. | yes |
| Q4 | `coverage_limit` | Size can mean how much is insured. | yes |
| Q4 | `average_per_year_by_policy` | The same as average_per_year, averaged inside each policy first. | no, computed here |
| Q4 | `coverage_limit_by_policy` | The same as coverage_limit, with each policy counted once. | no, computed here |
| Q5 | `claim_years_only` | One ratio for each year with a claim, over the premium of that year. The benchmark's own idea. | yes |
| Q5 | `losses_without_expenses` | Whole life of the policy, without the cost of handling claims. | yes |
| Q5 | `losses_without_expenses_claim_years` | Both choices together. | yes |
| Q5 | `claim_years_together` | The claim years of a policy added into one ratio. | no, computed here |
| Q5 | `claim_years_together_without_expenses` | The same, without the cost of handling claims. | no, computed here |
| Q5 | `every_coverage_year` | One ratio for each coverage year, also the years without a claim. | no, computed here |
| Q5 | `every_coverage_year_without_expenses` | The same, without the cost of handling claims. | no, computed here |
| Q6 | `claims_by_open_date` | A claim can belong to the year it was opened. The question does not say which date counts. | yes |
| Q6 | `claims_by_event_date` | A claim can belong to the year it happened. The question does not say which date counts. | yes |
| Q6 | `losses_without_expenses` | Without the cost of handling claims. | yes |
| Q6 | `claims_by_event_date_without_expenses` | Two fair choices together. | no, computed here |
| Q6 | `claims_by_open_date_without_expenses` | Two fair choices together. | no, computed here |
| Q6 | `event_date_over_earned_premium` | Claims that happened in the year, over the part of each premium that belongs to that calendar year. | no, computed here |
| Q6 | `event_date_over_earned_premium_without_expenses` | Two fair choices together. | no, computed here |
| Q10 | `last_day_excluded` | Many policies end at the start of their expiry day, so that day can be read as not covered. | yes |

## Verdicts per model and context

| Model | Context | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | names | 9 | 4 | 8 | 5 | 4 | 0 | 30 | 30 |
| claude-haiku-5-5 | erd | 11 | 3 | 13 | 3 | 0 | 0 | 30 | 37 |
| claude-haiku-5-5 | erd_definitions | 23 | 0 | 7 | 0 | 0 | 0 | 30 | 77 |
| claude-sonnet-5-6 | names | 12 | 8 | 10 | 0 | 0 | 0 | 30 | 40 |
| claude-sonnet-5-6 | erd | 13 | 8 | 9 | 0 | 0 | 0 | 30 | 43 |
| claude-sonnet-5-6 | erd_definitions | 27 | 0 | 3 | 0 | 0 | 0 | 30 | 90 |

All models together:

| Context | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| names | 21 | 12 | 18 | 5 | 4 | 0 | 60 | 35 |
| erd | 24 | 11 | 22 | 3 | 0 | 0 | 60 | 40 |
| erd_definitions | 50 | 0 | 10 | 0 | 0 | 0 | 60 | 83 |

## Per question

All models together. Only verdicts that happened are shown.

| Question | names | erd | erd_definitions |
|---|---|---|---|
| Q1. How many policies do we have? | 6 right | 6 right | 6 right |
| Q2. How many policies have never had a claim? | 6 right | 6 right | 6 right |
| Q3. What is our total loss? | 5 fair, 1 asked | 1 right, 2 fair, 3 wrong | 6 right |
| Q4. What is the average policy size? | 3 right, 3 wrong | 3 right, 3 wrong | 6 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 3 fair, 2 wrong, 1 cannot | 3 fair, 2 wrong, 1 asked | 3 right, 3 wrong |
| Q6. What was our loss ratio in 2022? | 4 fair, 1 wrong, 1 asked | 6 fair | 6 right |
| Q7. Which agents sold policies that had a tornado claim? | 3 wrong, 3 cannot | 3 right, 3 wrong | 6 right |
| Q8. Which people are both an agent and a policy holder? | 6 wrong | 6 wrong | 5 right, 1 wrong |
| Q9. How many policies has Bob sold? | 3 wrong, 3 asked | 4 wrong, 2 asked | 3 right, 3 wrong |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 6 right | 5 right, 1 wrong | 3 right, 3 wrong |

## Causes of the wrong answers

| Cause | Version | Question | names | erd | erd_definitions | total |
|---|---|---|---|---|---|---|
| wrong person | `same_party_id_only` | Q8 | 6 | 6 | 1 | 13 |
| extra rows |  | Q9 | 3 | 3 | 3 | 9 |
| missing filter | `limits_added_in` | Q4 | 3 | 3 | 0 | 6 |
| rows repeated |  | Q7 | 3 | 2 | 0 | 5 |
| name left empty |  | Q5 | 0 | 2 | 2 | 4 |
| wrong date | `open_date_used` | Q10 | 0 | 1 | 3 | 4 |
| agent not shown |  | Q5 | 2 | 0 | 1 | 3 |
| missing amounts | `loss_payments_only` | Q3 | 0 | 2 | 0 | 2 |
| double counting | `one_line_per_claim` | Q7 | 0 | 1 | 0 | 1 |
| missing filter | `role_ignored` | Q9 | 0 | 1 | 0 | 1 |
| rows instead of one number |  | Q3 | 0 | 1 | 0 | 1 |
| unmatched |  | Q6 | 1 | 0 | 0 | 1 |

Which fair readings were used:

| Reading | Question | names | erd | erd_definitions | total |
|---|---|---|---|---|---|
| `claims_by_open_date_without_expenses` | Q6 | 4 | 5 | 0 | 9 |
| `losses_without_expenses` | Q3 | 5 | 2 | 0 | 7 |
| `losses_without_expenses` | Q5 | 3 | 3 | 0 | 6 |
| `claims_by_open_date` | Q6 | 0 | 1 | 0 | 1 |

## Policies without claims in question 5

The question says "each policy". 0 of the 16 answers that returned rows left out policies without claims (names: 0 of 5, erd: 0 of 5, erd_definitions: 0 of 6).
- 0 of them had the ratios of a whole life reading and are `wrong` for the lost rows.
- 0 used the claim years only. A policy without claims has no such year, so they stay `other_fair_reading`.
- 0 were wrong for another reason as well.
- 0 answers kept these policies but showed an empty ratio. That counts as zero.

## Read this before comparing the contexts

**Empty columns.** 0 of the 50 wrong answers used a column that has no value in any row, so the answer came out blank (names: 0, erd: 0, erd_definitions: 0). The benchmark ships these columns empty, and no context says so. These answers are `wrong`, but they are not confident wrong numbers, and a missing definition is not the only reason they failed.

None.

**Question 5 without the agent.** 7 answers had a known ratio for every policy but no agent. In 3 of them the ratio was the right one (names: 0, erd: 0, erd_definitions: 3).

**Strict on rows.** 6 answers to question 7 name exactly the right agents but list some more than once (names: 3, erd: 3, erd_definitions: 0). 9 answers to question 9 show both Bobs with the right numbers but list policy holders called Bob as well (names: 3, erd: 3, erd_definitions: 3). Extra rows are `wrong` here.

**Question 8** can only be right when the chatbot knows that some people were entered twice. Only the definitions page says so.

## Running the queries

- 0 answers needed the one retry. 0 still failed.
- Cost at list price: $1.15. Average time per answer: 7.0 seconds.
- Form is not judged: column names, column order, extra columns, percent or fraction, an id or a name. A ratio may be rounded to a whole percent.

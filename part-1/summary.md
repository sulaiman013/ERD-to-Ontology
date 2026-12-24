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
| claude-haiku-5-5 | names | 8 | 3 | 13 | 4 | 2 | 0 | 30 | 27 |
| claude-haiku-5-5 | erd | 9 | 0 | 19 | 2 | 0 | 0 | 30 | 30 |
| claude-haiku-5-5 | erd_definitions | 25 | 0 | 5 | 0 | 0 | 0 | 30 | 83 |
| claude-sonnet-5-6 | names | 11 | 5 | 12 | 2 | 0 | 0 | 30 | 37 |
| claude-sonnet-5-6 | erd | 12 | 5 | 12 | 1 | 0 | 0 | 30 | 40 |
| claude-sonnet-5-6 | erd_definitions | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 100 |

All models together:

| Context | right | other_fair_reading | wrong | asked | cannot | error | answers | right, percent |
|---|---|---|---|---|---|---|---|---|
| names | 19 | 8 | 25 | 6 | 2 | 0 | 60 | 32 |
| erd | 21 | 5 | 31 | 3 | 0 | 0 | 60 | 35 |
| erd_definitions | 55 | 0 | 5 | 0 | 0 | 0 | 60 | 92 |

## Per question

All models together. Only verdicts that happened are shown.

| Question | names | erd | erd_definitions |
|---|---|---|---|
| Q1. How many policies do we have? | 6 right | 6 right | 6 right |
| Q2. How many policies have never had a claim? | 6 right | 6 right | 6 right |
| Q3. What is our total loss? | 5 fair, 1 wrong | 3 fair, 2 wrong, 1 asked | 6 right |
| Q4. What is the average policy size? | 1 right, 3 wrong, 2 asked | 2 right, 2 wrong, 2 asked | 6 right |
| Q5. What is the loss ratio of each policy, and which agent sold it? | 2 fair, 4 wrong | 2 fair, 4 wrong | 3 right, 3 wrong |
| Q6. What was our loss ratio in 2022? | 1 fair, 5 wrong | 6 wrong | 6 right |
| Q7. Which agents sold policies that had a tornado claim? | 3 wrong, 2 asked, 1 cannot | 3 right, 3 wrong | 6 right |
| Q8. Which people are both an agent and a policy holder? | 6 wrong | 6 wrong | 6 right |
| Q9. How many policies has Bob sold? | 1 right, 2 wrong, 2 asked, 1 cannot | 6 wrong | 6 right |
| Q10. Which claims happened outside the dates of the coverage they were made against? | 5 right, 1 wrong | 4 right, 2 wrong | 4 right, 2 wrong |

## Causes of the wrong answers

| Cause | Version | Question | names | erd | erd_definitions | total |
|---|---|---|---|---|---|---|
| wrong person | `same_party_id_only` | Q8 | 6 | 6 | 0 | 12 |
| used an empty column |  | Q6 | 5 | 6 | 0 | 11 |
| used an empty column |  | Q5 | 0 | 4 | 3 | 7 |
| extra rows |  | Q9 | 2 | 3 | 0 | 5 |
| agent not shown |  | Q5 | 4 | 0 | 0 | 4 |
| rows repeated |  | Q7 | 3 | 1 | 0 | 4 |
| missing amounts | `loss_payments_only` | Q3 | 1 | 2 | 0 | 3 |
| rows instead of one number |  | Q4 | 3 | 0 | 0 | 3 |
| used an empty column |  | Q10 | 1 | 2 | 0 | 3 |
| double counting | `one_line_per_claim` | Q7 | 0 | 2 | 0 | 2 |
| missing filter | `limits_added_in` | Q4 | 0 | 2 | 0 | 2 |
| wrong date | `open_date_used` | Q10 | 0 | 0 | 2 | 2 |
| wrong person | `two_people_as_one` | Q9 | 0 | 2 | 0 | 2 |
| used an empty column |  | Q9 | 0 | 1 | 0 | 1 |

Which fair readings were used:

| Reading | Question | names | erd | erd_definitions | total |
|---|---|---|---|---|---|
| `losses_without_expenses` | Q3 | 5 | 3 | 0 | 8 |
| `losses_without_expenses` | Q5 | 2 | 2 | 0 | 4 |
| `claims_by_open_date_without_expenses` | Q6 | 1 | 0 | 0 | 1 |

## Policies without claims in question 5

The question says "each policy". 0 of the 18 answers that returned rows left out policies without claims (names: 0 of 6, erd: 0 of 6, erd_definitions: 0 of 6).
- 0 of them had the ratios of a whole life reading and are `wrong` for the lost rows.
- 0 used the claim years only. A policy without claims has no such year, so they stay `other_fair_reading`.
- 0 were wrong for another reason as well.
- 0 answers kept these policies but showed an empty ratio. That counts as zero.

## Read this before comparing the contexts

**Empty columns.** 22 of the 61 wrong answers used a column that has no value in any row, so the answer came out blank (names: 6, erd: 13, erd_definitions: 3). The benchmark ships these columns empty, and no context says so. These answers are `wrong`, but they are not confident wrong numbers, and a missing definition is not the only reason they failed.

| Question | names | erd | erd_definitions | Empty columns used |
|---|---|---|---|---|
| Q5 | 0 | 4 | 3 | party_name, party_role_description |
| Q6 | 5 | 6 | 0 | earning_begin_date, earning_end_date |
| Q9 | 0 | 1 | 0 | party_name |
| Q10 | 1 | 2 | 0 | claims_made_date |

**Question 5 without the agent.** 11 answers had a known ratio for every policy but no agent. In 3 of them the ratio was the right one (names: 0, erd: 0, erd_definitions: 3).

**Strict on rows.** 6 answers to question 7 name exactly the right agents but list some more than once (names: 3, erd: 3, erd_definitions: 0). 5 answers to question 9 show both Bobs with the right numbers but list policy holders called Bob as well (names: 2, erd: 3, erd_definitions: 0). Extra rows are `wrong` here.

**Question 8** can only be right when the chatbot knows that some people were entered twice. Only the definitions page says so.

## Running the queries

- 0 answers needed the one retry. 0 still failed.
- Cost at list price: $1.15. Average time per answer: 7.0 seconds.
- Form is not judged: column names, column order, extra columns, percent or fraction, an id or a name. A ratio may be rounded to a whole percent.

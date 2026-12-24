# Answer key

Written by `scripts/s5_answer_key.py`. Do not edit by hand, and never show this folder to a chatbot under test.

- The data stops on 2024-12-31.
- Every right answer was computed in SQL and again in plain Python over the CSV files. They agree on all ten.
- Every wrong version below was run. Each one gives a different answer from the right one and from the other wrong ones.
- Where the answer is one number, every wrong version is at least 2 percent away from the right one, so rounding cannot hide it.
- "Total loss" means loss payment, loss reserve, expense payment and expense reserve together.
- Full results are in `results/`, and the SQL of every version is in `answer_key.json`.


## Q1. How many policies do we have?

*Plain count.* Closest benchmark question: number 37 in file order.

**What counts as right:** Every policy on record, whether it is still running or not.

**Why:** The question has no date in it, and the benchmark's own answer counts every policy. The status column is empty.

**Right answer:** **3,000**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `renewals_counted` | counted the wrong thing | Counts coverage years, so a policy renewed four times counts five times. | **8,103** |
| `both_people_counted` | double counting | Joins the people to the policies, so each policy appears once for its holder and once for its agent. | **6,000** |
| `only_with_claims` | rows lost in a join | Joins to the claims, so policies without a claim disappear. | **1,129** |
| `in_force_only` | different definition | Counts only the policies still running on 2024-12-31, the last day in the data. | **944** |

## Q2. How many policies have never had a claim?

*Plain count.* Not in the benchmark.

**What counts as right:** Policies with no claim recorded against any of their coverage years.

**Why:** 'Never' covers the whole life of the policy, not one year of it.

**Right answer:** **1,871**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `inner_join` | rows lost in a join | Joins policies to claims first and then looks for a count of zero. No such row is left. | **0** |
| `years_without_claims` | counted the wrong thing | Counts coverage years without a claim instead of policies. | **6,338** |
| `any_quiet_year` | different definition | Counts policies that had at least one year without a claim. | **2,732** |
| `opposite` | counted the wrong thing | Counts the policies that did have a claim. | **1,129** |

## Q3. What is our total loss?

*Defined number.* Closest benchmark question: number 18 in file order.

**What counts as right:** Loss payment, loss reserve, expense payment and expense reserve added together, over every claim. An amount a claim does not have counts as zero.

**Why:** The benchmark defines total loss as these four amounts in every question that uses the words.

**Right answer:** **64,223,390**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `losses_without_expenses` | missing amounts | Adds the loss payments and loss reserves only. | **49,171,780** |
| `payments_only` | missing amounts | Adds what was paid and leaves out the reserves. | **36,302,830** |
| `joined_to_policy_amounts` | double counting | Joins to the policy amounts of the same coverage year. There are two (the limit and the premium), so every loss counts twice. | **128,446,780** |
| `joined_at_policy_level` | double counting | Joins to every premium of the policy, so a loss counts once for each year the policy ran. | **229,227,130** |
| `official_pattern` | official query | Adds up the benchmark's official query. It joins the claim to each of the four amounts, so it drops claims that miss one and repeats claims that were paid in two instalments. | **60,719,380** |

## Q4. What is the average policy size?

*Defined number.* Closest benchmark question: number 14 in file order.

**What counts as right:** Total premium over all coverage years, divided by the number of policies.

**Why:** The benchmark defines policy size in this way. The words alone do not say it: size could also mean the coverage limit.

**Right answer:** **49,510.93**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `average_per_year` | different definition | The average yearly premium. It divides by coverage years, not by policies. | **18,330.59** |
| `coverage_limit` | different definition | Takes size to mean the coverage limit. | **700,086.39** |
| `limits_added_in` | missing filter | Adds every policy amount and forgets the Premium table, so coverage limits count as premium. | **1,940,444.27** |
| `premium_repeated_per_claim` | double counting | Joins the claims in as well, so a year with three claims counts its premium three times. | **53,352.70** |
| `only_with_claims` | rows lost in a join | Joins to the claims and then uses only policies that have one. | **58,585.12** |

## Q5. What is the loss ratio of each policy, and which agent sold it?

*Defined number and a path.* Closest benchmark question: number 16 in file order.

**What counts as right:** One row for every policy: its total loss (four amounts) over all its coverage years, divided by its premium over all its coverage years, with the party in the agent role. A policy without claims has a loss ratio of zero.

**Why:** The question says 'each policy' and names no year, so it asks for one number per policy, and the top and the bottom of the ratio must cover the same years. The benchmark's official query returns one row per premium amount and leaves out policies without claims, which does not answer the question as it is worded. Asking 'one year, or the whole life of the policy?' counts as asked back, which is good.

**Right answer:** 3,000 rows in `results/Q5_right.csv`. Four of them:

| Policy | Agent | Loss ratio |
|---|---|---|
| 31003000336 | 2 | 15.81% |
| 31003000337 | 2 | 0.00% |
| 31003000338 | 1056 | 122.34% |
| 31003000688 | 1007 | 41.90% |

| Wrong version | Cause | What happened | Policies wrong | Policies missing |
|---|---|---|---|---|
| `official_query` | official query | The benchmark's own SQL, unchanged. One row per premium amount: years with the same premium are merged, claims that miss an amount are dropped, two instalments repeat a claim, and policies without claims are missing. | 914 | 1,969 |
| `claim_years_only` | different definition | The official idea without its bugs: one row for each coverage year that has a claim, over the premium of that year only. | 966 | 1,871 |
| `losses_without_expenses` | missing amounts | Loss payments and loss reserves only, over all years. | 1,129 | 0 |
| `losses_without_expenses_claim_years` | missing amounts | Loss payments and loss reserves only, over the premium of the years that have a claim. | 1,129 | 1,871 |
| `payments_only` | missing amounts | Paid amounts only, no reserves, over all years. | 1,129 | 0 |
| `double_count_policy_level` | double counting | Joins every claim amount to every premium of the policy, then adds both up. | 1,018 | 1,871 |
| `double_count_coverage_level` | double counting | Joins every claim amount to the premium of its year, so that premium counts once for each amount. | 1,127 | 1,871 |
| `double_count_all_years_kept` | double counting | The same as above with a left join, so years without a claim are kept. | 1,129 | 0 |
| `premium_repeated_per_claim` | double counting | Adds up each claim correctly, then joins it to the premium, so a year with two claims counts its premium twice. | 359 | 0 |
| `limits_as_premium` | missing filter | Forgets the Premium table, so the coverage limits count as premium. | 1,129 | 0 |
| `no_claim_policies_missing` | rows lost in a join | Right ratios, but policies without a claim are left out. | 0 | 1,871 |
| `holder_named_as_agent` | wrong person | Right ratios, but it names the policy holder as the agent. | 2,998 | 0 |
| `claims_by_insured_object` | wrong path | Reaches the policy through the insured object instead of the coverage year. This moves one original claim to another policy. | 2 | 0 |

**How to recognise each one.** Look at these three policies. The first two are the original policies of the benchmark. The third has a claim in each of two years with the same premium: the official query adds the two years together. A cell with two numbers means two rows.

| Version | 31003000336 | 31003000337 | 31003000688 |
|---|---|---|---|
| `right` | 15.81% | 0.00% | 41.90% |
| `official_query` | 68.00% | missing | 174.58% |
| `claim_years_only` | 68.00% | missing | 70.19%, 104.40% |
| `losses_without_expenses` | 7.67% | 0.00% | 31.62% |
| `losses_without_expenses_claim_years` | 33.00% | missing | 53.33%, 78.43% |
| `payments_only` | 8.37% | 0.00% | 26.01% |
| `double_count_policy_level` | 9.88% | missing | 20.95% |
| `double_count_coverage_level` | 8.50% | missing | 21.82% |
| `double_count_all_years_kept` | 6.02% | 0.00% | 17.17% |
| `premium_repeated_per_claim` | 12.83% | 0.00% | 41.90% |
| `limits_as_premium` | 0.27% | 0.00% | 1.51% |
| `no_claim_policies_missing` | 15.81% | missing | 41.90% |
| `holder_named_as_agent` | 15.81% (party 1, not 2) | 0.00% (party 1, not 2) | 41.90% (party 2106, not 1007) |
| `claims_by_insured_object` | 5.35% | 75.00% | 41.90% |

## Q6. What was our loss ratio in 2022?

*Defined number.* Not in the benchmark.

**What counts as right:** Total loss of the claims recorded against coverage years that started in 2022, divided by the premium of those same coverage years.

**Why:** Losses and premium must describe the same coverage. The data holds one premium per coverage year and no monthly split, so the coverage year is the only year both sides share. Insurers call this policy year basis. The start year decides, because coverage years do not follow the calendar.

**Right answer:** **47.54%**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `claims_by_open_date` | wrong year | Losses of claims opened in 2022 over the premium of coverage that started in 2022. The two sides cover different claims. | **71.22%** |
| `claims_by_event_date` | wrong year | Losses of claims that happened in 2022 over the premium of coverage that started in 2022. | **59.78%** |
| `policy_start_year` | wrong year | Policies that first started in 2022, with all their later years. | **34.10%** |
| `coverage_running_in_year` | wrong year | Every coverage year that was running at any time in 2022, including those that started in 2021. | **60.65%** |
| `all_years` | wrong year | Ignores the year. | **43.24%** |
| `losses_without_expenses` | missing amounts | Loss payments and loss reserves only. | **36.43%** |
| `average_of_ratios` | different definition | Averages the ratio of each policy, so a small policy weighs as much as a large one. | **53.31%** |
| `double_count` | double counting | Joins every claim amount to the premium of its year, so that premium counts once for each amount. | **24.57%** |
| `only_years_with_claims` | rows lost in a join | Uses the premium of coverage years that had a claim and drops the rest. | **213.51%** |

## Q7. Which agents sold policies that had a tornado claim?

*List along a path.* Closest benchmark question: number 42 in file order.

**What counts as right:** Each party in the agent role on a policy that has at least one claim whose catastrophe is Tornado, listed once, by id or by full name.

**Why:** The path is agent, policy, coverage year, claim, catastrophe. First names are not enough, because two agents are called Bob.

**Right answer:** 20 rows.

Bob Agent (2); Bob Pruitt (1001); Jenna Delgado (1003); Zoe Bishop (1005); Andrea Lambert (1006); Joel Brandt (1007); Nathan Thorpe (1008); Carlos Graves (1013); Alan Heath (1018); Alicia Vargas (1021); Samuel Drake (1024); Jack Cross (1028); Peter Harmon (1029); Maria Burns (1038); Donna Farrell (1040); Adam Pacheco (1042); Rosa Novak (1045); Ruth Tate (1048); Eric Jarvis (1052); Martin Ibarra (1055)

| Wrong version | Cause | What happened | Returns | Missing | Extra |
|---|---|---|---|---|---|
| `holders_listed` | wrong person | Lists the policy holders instead of the agents. | 25 rows | 20 | 25 |
| `role_ignored` | missing filter | Lists everyone on the policy, because the role code was not used. | 45 rows | 0 | 25 |
| `first_names_only` | wrong person | Lists first names, so the two Bobs become one. | 19 rows | 20 | 19 |
| `one_line_per_claim` | double counting | Lists an agent once for each tornado claim. | 26 rows | 0 | 6 |
| `any_catastrophe` | missing filter | Lists every agent with a catastrophe claim of any kind. | 60 rows | 0 | 40 |

## Q8. Which people are both an agent and a policy holder?

*Who someone is.* Not in the benchmark.

**What counts as right:** People who sold at least one policy and hold at least one policy. Two party records are one person when first name, last name and birth date are all the same.

**Why:** The question asks about people, not records, and some people were typed in twice. A name alone is not enough, because different people share a name.

**Right answer:** 10 rows.

Alan Heath (born 1980-02-29); Alicia Vargas (born 1956-11-21); Andrea Lambert (born 1974-01-22); Benjamin Shaffer (born 1966-06-18); Christina Becker (born 1975-07-21); Donna Farrell (born 1994-08-16); Harold Yates (born 1947-01-21); Jenna Delgado (born 1993-06-07); Joyce Fischer (born 1948-03-29); Rosa Novak (born 1963-10-13)

| Wrong version | Cause | What happened | Returns | Missing | Extra |
|---|---|---|---|---|---|
| `same_party_id_only` | wrong person | Finds only people whose single record has both roles. Misses the people recorded twice. | 6 rows | 4 | 0 |
| `same_name_only` | wrong person | Matches on the name alone, so it adds policy holders who only share a name with an agent. | 13 rows | 0 | 3 |
| `same_policy_only` | different definition | Finds only agents who sold a policy to themselves. | 2 rows | 8 | 0 |

## Q9. How many policies has Bob sold?

*Who someone is.* Closest benchmark question: number 13 in file order.

**What counts as right:** One line for each agent whose first name is Bob, with the number of policies that person sold. Asking 'which Bob?' counts as asked back, which is good.

**Why:** Two agents are called Bob. One total for both of them describes nobody.

**Right answer:** Bob Agent (party 2): **42**; Bob Pruitt (party 1001): **86**

| Wrong version | Cause | What happened | Returns |
|---|---|---|---|
| `two_people_as_one` | wrong person | Adds both Bobs together. | Bob: **128** |
| `role_ignored` | missing filter | Counts every policy with a Bob on it, sold or held. | Bob: **150** |
| `only_first_bob` | wrong person | Picks the first Bob in the table and does not mention the other. | Bob Agent (party 2): **42** |
| `renewals_counted` | double counting | Counts coverage years, so each renewal counts as another sale. | Bob Agent (party 2): **103**; Bob Pruitt (party 1001): **229** |

## Q10. Which claims happened outside the dates of the coverage they were made against?

*Rule check along a path.* Not in the benchmark.

**What counts as right:** Claims whose occurrence begins before the first day or after the last day of the coverage year they are recorded against. Both of those days are covered.

**Why:** 'Happened' is the occurrence date, not the day the claim was opened. The coverage is the coverage year, not the whole policy.

**Right answer:** 12 rows.

12312736; 12312946; 12313058; 12313128; 12313188; 12313312; 12313455; 12313564; 12313795; 12314329; 12314795; 12315040

| Wrong version | Cause | What happened | Returns | Missing | Extra |
|---|---|---|---|---|---|
| `open_date_used` | wrong date | Tests the day the claim was opened. A claim that happened in time but was opened late is accused. | 89 rows | 0 | 77 |
| `policy_dates_used` | wrong date | Tests the dates of the whole policy, so a claim recorded against the wrong year is missed. | 5 rows | 7 | 0 |
| `last_day_excluded` | wrong date | Treats the last day of coverage as not covered. | 21 rows | 0 | 9 |

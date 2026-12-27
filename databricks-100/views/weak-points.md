# The weak points, asked with plain queries

Written by `weak_points.py` on the real views, without any AI. Snowflake's side stands in `../../part-7/SNOWFLAKE-FACTS.md` and `../../part-7/RESULTS.md`.

## 1. A customer's policy without a claim

The view that starts at the coverage year, with a number of claims:

```sql
SELECT policy_number, agent, MEASURE(claim_count) AS claims, MEASURE(open_claim_count) AS open_claims
FROM insurance WHERE policy_holder = 'Oscar Norris' GROUP BY ALL ORDER BY policy_number
```

```text
policy_number | agent | claims | open_claims
31003000543 | Roger Ingram (born 1956-12-02) | 2 | 0
31003000662 | Sean Ramsey | 3 | 1
31003000697 | Angela Greer | 0 | 0
```

The same person in the view that starts at the claim:

```sql
SELECT policy_number, agent, MEASURE(claim_count) AS claims, MEASURE(open_claim_count) AS open_claims
FROM claims WHERE policy_holder = 'Oscar Norris' GROUP BY ALL ORDER BY policy_number
```

```text
policy_number | agent | claims | open_claims
31003000543 | Roger Ingram (born 1956-12-02) | 2 | 0
31003000662 | Sean Ramsey | 3 | 1
```

All policies, counted the same way in both views (the company has 3,000):

```sql
SELECT 'insurance' AS view, COUNT(*) AS policies, COUNT_IF(n = 0) AS without_claim FROM (SELECT policy_number, MEASURE(claim_count) AS n FROM insurance GROUP BY ALL)
UNION ALL
SELECT 'claims', COUNT(*), COUNT_IF(n = 0) FROM (SELECT policy_number, MEASURE(claim_count) AS n FROM claims GROUP BY ALL)
```

```text
view | policies | without_claim
insurance | 3000 | 1871
claims | 1129 | 0
```

## 2. The loss ratio by catastrophe

Our views, the one with the loss ratio:

```sql
SELECT catastrophe, MEASURE(loss_ratio) AS ratio FROM insurance GROUP BY catastrophe
```

```text
ERROR [UNRESOLVED_COLUMN.WITH_SUGGESTION] A column, variable, or function parameter with name `catastrophe` cannot be resolved. Did you mean one of the following? [`state`, `agent`, `state_code`, `total_loss`, `city`]. SQLSTATE: 42703; line 1 pos 7
```

Our views, the one with the catastrophe:

```sql
SELECT catastrophe, MEASURE(loss_ratio) AS ratio FROM claims GROUP BY catastrophe
```

```text
ERROR [UNRESOLVED_COLUMN.WITH_SUGGESTION] A column, variable, or function parameter with name `loss_ratio` cannot be resolved. Did you mean one of the following? [`closed_date`, `state`, `loss_payments`, `agent`, `city`]. SQLSTATE: 42703; line 1 pos 28
```

The number that has a meaning:

```sql
SELECT catastrophe, MEASURE(total_loss) AS loss, MEASURE(claim_count) AS claims FROM claims GROUP BY catastrophe ORDER BY catastrophe
```

```text
catastrophe | loss | claims
Fire | 13,553,420 | 510
Flood | 12,119,050 | 432
Hurricane | 9,134,240 | 322
No catastrophe | 28,848,660 | 1107
Tornado | 568,020 | 26
```

What if one had put the premium into the view of the claims, by a join many to one? Databricks accepts the definition and answers:

```sql
SELECT catastrophe, MEASURE(loss) AS loss, MEASURE(premium) AS premium, MEASURE(ratio) AS ratio FROM from_the_claim GROUP BY catastrophe ORDER BY catastrophe
```

```text
catastrophe | loss | premium | ratio
Fire | 13,553,420 | 9,344,000 | 1.4505
Flood | 12,119,050 | 7,958,600 | 1.5228
Hurricane | 9,134,240 | 5,818,900 | 1.5698
No catastrophe | 28,848,660 | 20,229,000 | 1.4261
Tornado | 568,020 | 453,900 | 1.2514
```

The same view without a split (true: 64,223,390 loss, 148,532,800 premium, 0.4324):

```sql
SELECT MEASURE(loss) AS loss, MEASURE(premium) AS premium, MEASURE(ratio) AS ratio FROM from_the_claim
```

```text
loss | premium | ratio
64,223,390 | 43,804,400 | 1.4661
```

The premium of the years that have a claim, each year once:

```sql
SELECT SUM(premium) AS premium FROM acme_star.fact_coverage_year y WHERE EXISTS (SELECT 1 FROM acme_star.fact_claim c WHERE c.policy_key = y.policy_key AND c.coverage_start_date = y.coverage_start_date)
```

```text
premium
32,279,100
```

What if one had put a detail of the claim (`claim.claim_status`) as a field into the view of the years, where the claims are joined one to many? The definition is refused:

```text
ERROR [MULTI_SOURCE_METRIC_VIEW_INVALID_DIMENSION_REFERENCE] Dimension expression from a source on the right side of a one-to-many join is not supported. Dimension: status. Expression: claim.claim_status. SQLSTATE: 42K0E; line 1 pos 0
```

## 3. The cover limit

New Orleans, nothing chosen (right: 46,200,000):

```sql
SELECT MEASURE(total_coverage_limit) AS cover FROM insurance WHERE city = 'New Orleans'
```

```text
cover
46,200,000
```

The whole company (right: 656,200,000):

```sql
SELECT MEASURE(total_coverage_limit) AS cover FROM insurance
```

```text
cover
656,200,000
```

On a day in the middle of a year, 30 June 2022 (right: 663,600,000):

```sql
SELECT MEASURE(total_coverage_limit) AS cover FROM insurance
WHERE coverage_start_date <= DATE'2022-06-30' AND coverage_end_date >= DATE'2022-06-30'
```

```text
cover
322,200,000
```

The same day, split by policy and added up, as the comment of the number says:

```sql
SELECT SUM(cover) AS cover FROM (
  SELECT policy_number, MEASURE(total_coverage_limit) AS cover FROM insurance
  WHERE coverage_start_date <= DATE'2022-06-30' AND coverage_end_date >= DATE'2022-06-30' GROUP BY policy_number)
```

```text
cover
663,600,000
```

The truth, from the star:

```sql
SELECT SUM(coverage_limit) AS cover FROM acme_star.fact_coverage_year WHERE DATE'2022-06-30' BETWEEN coverage_start_date AND coverage_end_date
```

```text
cover
663,600,000
```

One rule, three answers for New Orleans: no rule, the last year, the last start day:

```sql
SELECT MEASURE(no_rule) AS no_rule, MEASURE(by_year) AS by_year, MEASURE(by_start_day) AS by_start_day FROM one_rule WHERE city = 'New Orleans'
```

```text
no_rule | by_year | by_start_day
388,400,000 | 46,200,000 | 3,600,000
```

Not used in the test, but finished and possible on Databricks: a metric view with the day as a parameter. 30 June 2022:

```sql
SELECT MEASURE(cover) AS cover FROM cover_on_a_day(on_day => DATE'2022-06-30')
```

```text
cover
663,600,000
```

The same view for New Orleans without a day given:

```sql
SELECT MEASURE(cover) AS cover FROM cover_on_a_day WHERE city = 'New Orleans'
```

```text
cover
46,200,000
```

## 4. Totals against the sum of the splits

Loss by catastrophe, by state and by type of amount, each added up again, and the total in all three views (right: 64,223,390):

```sql
SELECT (SELECT SUM(x) FROM (SELECT catastrophe, MEASURE(total_loss) AS x FROM claims GROUP BY ALL)) AS by_catastrophe,
       (SELECT SUM(x) FROM (SELECT state, MEASURE(total_loss) AS x FROM insurance GROUP BY ALL)) AS by_state,
       (SELECT SUM(x) FROM (SELECT amount_type, MEASURE(total_loss) AS x FROM claim_amounts GROUP BY ALL)) AS by_type,
       (SELECT MEASURE(total_loss) FROM insurance) AS insurance, (SELECT MEASURE(total_loss) FROM claims) AS claims, (SELECT MEASURE(total_loss) FROM claim_amounts) AS claim_amounts
```

```text
by_catastrophe | by_state | by_type | insurance | claims | claim_amounts
64,223,390 | 64,223,390 | 64,223,390 | 64,223,390 | 64,223,390 | 64,223,390
```

Premium by year, state and agent, added up again (right: 148,532,800):

```sql
SELECT (SELECT SUM(x) FROM (SELECT coverage_year, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_year,
       (SELECT SUM(x) FROM (SELECT state, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_state,
       (SELECT SUM(x) FROM (SELECT agent, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_agent, (SELECT MEASURE(total_premium) FROM insurance) AS total
```

```text
by_year | by_state | by_agent | total
148,532,800 | 148,532,800 | 148,532,800 | 148,532,800
```

Numbers that must not be added up, and the view does not stop it: policies by year against the total of 3,000, and the cover by year against 656,200,000:

```sql
SELECT SUM(n) AS policies_added_up, SUM(c) AS cover_added_up FROM (SELECT coverage_year, MEASURE(policy_count) AS n, MEASURE(total_coverage_limit) AS c FROM insurance GROUP BY ALL)
```

```text
policies_added_up | cover_added_up
8103 | 5,672,800,000
```

By type of amount a claim counts under each type it has (2,397 claims):

```sql
SELECT amount_type, MEASURE(claim_count) AS claims FROM claim_amounts GROUP BY ALL ORDER BY 1
```

```text
amount_type | claims
Expense payment | 2259
Expense reserve | 2397
Loss payment | 2087
Loss reserve | 2397
```

## 5. What a chatbot will stumble over

A number without MEASURE:

```sql
SELECT state, total_loss FROM insurance
```

```text
ERROR [METRIC_VIEW_MISSING_MEASURE_FUNCTION] The usage of measure column [total_loss] of a metric view requires a MEASURE() (or AGG()) function to produce results. SQLSTATE: 42K0E
```

SUM around a number:

```sql
SELECT state, SUM(total_loss) AS x FROM insurance GROUP BY state
```

```text
ERROR [METRIC_VIEW_MISSING_MEASURE_FUNCTION] The usage of measure column [total_loss] of a metric view requires a MEASURE() (or AGG()) function to produce results. SQLSTATE: 42K0E
```

SELECT *:

```sql
SELECT * FROM insurance LIMIT 1
```

```text
ERROR [METRIC_VIEW_MISSING_MEASURE_FUNCTION] The usage of measure column [total_premium,total_coverage_limit,policy_count,coverage_year_count,average_policy_size,average_premium_per_coverage_year,claim_count,open_claim_count,claims_outside_coverage_dates,policies_with_claims,policies_without_claims,claims_per_coverage_year,average_days_to_close,total_loss,loss_payments,loss_reserves,expense_payments,expense_reserves,averag
```

A test on a number in HAVING, with an alias that is the name of the number:

```sql
SELECT agent, MEASURE(loss_ratio) AS loss_ratio FROM insurance GROUP BY agent HAVING MEASURE(loss_ratio) > 0.6 ORDER BY loss_ratio DESC LIMIT 2
```

```text
agent | loss_ratio
Jenna Delgado | 0.8175
Rachel Quinn | 0.7489
```

The name of the join in front of a detail:

```sql
SELECT dim_location.state, MEASURE(total_loss) AS x FROM insurance GROUP BY 1 LIMIT 1
```

```text
ERROR [UNRESOLVED_COLUMN.WITH_SUGGESTION] A column, variable, or function parameter with name `dim_location`.`state` cannot be resolved. Did you mean one of the following? [`insurance`.`state`, `insurance`.`city`, `insurance`.`agent`, `insurance`.`state_code`, `insurance`.`loss_ratio`]. SQLSTATE: 42703; line 1 pos 7
```

A window function right on the view:

```sql
SELECT city, MEASURE(claim_count) / SUM(MEASURE(claim_count)) OVER () AS share FROM insurance GROUP BY city ORDER BY share DESC LIMIT 2
```

```text
city | share
Houston | 0.0955
Tulsa | 0.0872
```

Two views joined directly (query-time joins, Beta):

```sql
SELECT i.policy_number, MEASURE(i.total_premium) AS p, MEASURE(c.total_loss) AS l FROM insurance i JOIN claims c ON i.policy_number = c.policy_number GROUP BY ALL LIMIT 1
```

```text
ERROR [METRIC_VIEW_UNSUPPORTED_USAGE] The metric view usage is not supported. plan: ResolvedMultiSourceMetricView `acme`.`acme_view`.`insurance` List(policy_number#368217, policy_start_date#368218, policy_end_date#368219, number_of_coverage_years#368220, has_claims#368221, policy_holder#368222, policy_holder_first_name#368223, policy_holder_last_name#368224, policy_holder_birth_date#368225, policy_holder_person_id#368226L,
```

Two views joined after adding up:

```sql
WITH p AS (SELECT state, MEASURE(total_premium) AS premium FROM insurance GROUP BY state), f AS (SELECT state, MEASURE(total_loss) AS fire FROM claims WHERE catastrophe = 'Fire' GROUP BY state)
SELECT p.state, fire, premium FROM p JOIN f ON f.state = p.state ORDER BY 1 LIMIT 2
```

```text
state | fire | premium
Alabama | 1,535,960 | 10,619,800
Arkansas | 1,164,210 | 10,626,000
```

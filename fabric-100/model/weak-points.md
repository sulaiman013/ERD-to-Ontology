# The weak points, asked with plain queries

Written by `weak_points.py` on the real model `acme_model` and the real tables, without any AI. The other sides stand in `../../part-7/SNOWFLAKE-FACTS.md` and `../../databricks-100/views/weak-points.md`.

## 1. A customer's policy without a claim

The way the help text shows it. Oscar Norris has three policies, one of them without a claim:

```dax
EVALUATE SUMMARIZECOLUMNS(policy[policy_number], agent[agent], TREATAS({"Oscar Norris"}, policy_holder[policy_holder]), "claims", [claim_count], "open claims", [open_claim_count])
ORDER BY policy[policy_number]
```

```text
policy_number | agent | claims | open claims
31003000543 | Roger Ingram (born 1956-12-02) | 2 | (empty)
31003000662 | Sean Ramsey | 3 | 1
```

The same with a number that every policy has:

```dax
EVALUATE SUMMARIZECOLUMNS(policy[policy_number], agent[agent], TREATAS({"Oscar Norris"}, policy_holder[policy_holder]), "policies", [policy_count], "claims", [claim_count])
ORDER BY policy[policy_number]
```

```text
policy_number | agent | policies | claims
31003000543 | Roger Ingram (born 1956-12-02) | 1 | 2
31003000662 | Sean Ramsey | 1 | 3
31003000697 | Angela Greer | 1 | (empty)
```

The count turned into a zero inside SUMMARIZECOLUMNS, a usual trick. It gives every policy with every agent:

```dax
EVALUATE ROW("rows", COUNTROWS(SUMMARIZECOLUMNS(policy[policy_number], agent[agent], TREATAS({"Oscar Norris"}, policy_holder[policy_holder]), "claims", [claim_count] + 0)))
```

```text
rows
180000
```

All policies, counted both ways (the company has 3,000):

```dax
EVALUATE ROW("with a number of claims", COUNTROWS(SUMMARIZECOLUMNS(policy[policy_number], "claims", [claim_count])), "names alone", COUNTROWS(VALUES(policy[policy_number])))
```

```text
with a number of claims | names alone
1129 | 3000
```

## 2. The loss ratio by catastrophe

Power BI answers. The premium cannot be split, so every line holds the premium of the whole company:

```dax
EVALUATE SUMMARIZECOLUMNS(catastrophe[catastrophe], "loss", [total_loss], "premium", [total_premium], "ratio", [loss_ratio])
ORDER BY catastrophe[catastrophe]
```

```text
catastrophe | loss | premium | ratio
Fire | 13,553,420 | 148,532,800 | 0.0912
Flood | 12,119,050 | 148,532,800 | 0.0816
Hurricane | 9,134,240 | 148,532,800 | 0.0615
No catastrophe | 28,848,660 | 148,532,800 | 0.1942
Tornado | 568,020 | 148,532,800 | 0.0038
```

The number that has a meaning:

```dax
EVALUATE SUMMARIZECOLUMNS(catastrophe[catastrophe], "loss", [total_loss], "claims", [claim_count])
ORDER BY catastrophe[catastrophe]
```

```text
catastrophe | loss | claims
Fire | 13,553,420 | 510
Flood | 12,119,050 | 432
Hurricane | 9,134,240 | 322
No catastrophe | 28,848,660 | 1107
Tornado | 568,020 | 26
```

The total (true: 64,223,390 loss, 148,532,800 premium, 0.4324):

```dax
EVALUATE ROW("loss", [total_loss], "premium", [total_premium], "ratio", [loss_ratio])
```

```text
loss | premium | ratio
64,223,390 | 148,532,800 | 0.4324
```

## 3. The cover limit

New Orleans, nothing chosen (right: 46,200,000):

```dax
EVALUATE SUMMARIZECOLUMNS(TREATAS({"New Orleans"}, place[city]), "cover", [total_coverage_limit])
```

```text
cover
46,200,000
```

The whole company (right: 656,200,000):

```dax
EVALUATE ROW("cover", [total_coverage_limit])
```

```text
cover
656,200,000
```

On a day in the middle of a year, 30 June 2022 (right: 663,600,000):

```dax
EVALUATE SUMMARIZECOLUMNS(FILTER(ALL(coverage[coverage_start_date]), coverage[coverage_start_date] <= DATE(2022, 6, 30)), FILTER(ALL(coverage[coverage_end_date]), coverage[coverage_end_date] >= DATE(2022, 6, 30)), "cover", [total_coverage_limit])
```

```text
cover
663,600,000
```

The truth, from the star:

```sql
SELECT SUM(coverage_limit) AS cover FROM acme_star.fact_coverage_year WHERE '2022-06-30' BETWEEN coverage_start_date AND coverage_end_date
```

```text
cover
663,600,000
```

By year (each year shows what held on the last first day in it):

```dax
EVALUATE SUMMARIZECOLUMNS(coverage_calendar[coverage_year], "cover", [total_coverage_limit])
ORDER BY coverage_calendar[coverage_year]
```

```text
coverage_year | cover
2015 | 200,000,000
2016 | 394,200,000
2017 | 504,800,000
2018 | 604,000,000
2019 | 646,400,000
2020 | 676,800,000
2021 | 684,400,000
2022 | 646,800,000
2023 | 659,200,000
2024 | 656,200,000
```

## 4. Totals against the sum of the splits

Loss by catastrophe, by state and by type of amount, each added up again, and the total (right: 64,223,390):

```dax
EVALUATE ROW(
  "by catastrophe", SUMX(VALUES(catastrophe[catastrophe]), [total_loss]),
  "by state", SUMX(VALUES(place[state]), [total_loss]),
  "by type", SUMX(VALUES(amount_type[amount_type]), [total_loss]),
  "total", [total_loss])
```

```text
by catastrophe | by state | by type | total
64,223,390 | 64,223,390 | 64,223,390 | 64,223,390
```

Premium by year, state and agent, added up again (right: 148,532,800):

```dax
EVALUATE ROW(
  "by year", SUMX(VALUES(coverage_calendar[coverage_year]), [total_premium]),
  "by state", SUMX(VALUES(place[state]), [total_premium]),
  "by agent", SUMX(VALUES(agent[agent]), [total_premium]),
  "total", [total_premium])
```

```text
by year | by state | by agent | total
148,532,800 | 148,532,800 | 148,532,800 | 148,532,800
```

Numbers that must not be added up, and the model does not stop it: policies by year against the total of 3,000, and the cover by year against 656,200,000:

```dax
EVALUATE ROW(
  "policies added up", SUMX(VALUES(coverage_calendar[coverage_year]), [policy_count]),
  "cover added up", SUMX(VALUES(coverage_calendar[coverage_year]), [total_coverage_limit]))
```

```text
policies added up | cover added up
8103 | 5,672,800,000
```

By type of amount a claim counts under each type it has (2,397 claims):

```dax
EVALUATE SUMMARIZECOLUMNS(amount_type[amount_type], "claims", [claim_count])
ORDER BY amount_type[amount_type]
```

```text
amount_type | claims
Expense payment | 2259
Expense reserve | 2397
Loss payment | 2087
Loss reserve | 2397
```

## 5. What a chatbot will stumble over in DAX

An empty value is smaller than every other one. Agents born up to 1960, with the one whose birth date is missing:

```dax
EVALUATE FILTER(SUMMARIZECOLUMNS(agent[agent], agent[agent_birth_date], "policies", [policy_count]), agent[agent_birth_date] <= DATE(1960, 12, 31))
ORDER BY agent[agent_birth_date]
```

```text
agent | agent_birth_date | policies
Bob Agent | (empty) | 42
Irene Dawson | 1945-03-09 | 64
Isaac Stokes | 1945-07-01 | 43
Harold Yates | 1947-01-21 | 26
Ashley Fleming | 1947-03-16 | 54
... 24 rows
```

Text is compared without capitals:

```dax
EVALUATE SUMMARIZECOLUMNS(place[state], TREATAS({"texas"}, place[state]), "claims", [claim_count])
```

```text
state | claims
Texas | 637
```

A column without its table:

```dax
EVALUATE SUMMARIZECOLUMNS([state], "loss", [total_loss])
```

```text
ERROR Query (1, 27) The SUMMARIZECOLUMNS function only accepts fully qualified column reference as group by columns.
```

A name that does not exist:

```dax
EVALUATE ROW("x", [total_losses])
```

```text
ERROR Query (1, 19) The value for 'total_losses' cannot be determined. Either the column doesn't exist, or there is no current row for this column.
```

SQL instead of DAX:

```dax
SELECT state, total_loss FROM place
```

```text
ERROR Support for 'SQL' query is not enabled.
```

A sorting by a name that is not in the answer:

```dax
EVALUATE SUMMARIZECOLUMNS(place[state], "loss", [total_loss])
ORDER BY [total_premium]
```

```text
state | loss
Alabama | 5,339,620
Arkansas | 4,794,050
Kansas | 4,177,730
Mississippi | 4,085,890
Louisiana | 10,701,190
Florida | 7,665,120
Oklahoma | 10,554,310
Texas | 16,905,480
```

A whole table instead of agreed numbers. It answers, with its hidden columns. Our guard refuses hidden columns when they are named, but not a whole table:

```dax
EVALUATE TOPN(1, amount_type)
```

```text
amount_type | paid_or_reserved | loss_or_expense | amount_type_key
Loss payment | Paid | Loss | 1
```

## 6. What a chatbot will stumble over in T-SQL

Capitals count in names, because the lakehouse has its usual setting (Latin1_General_100_BIN2_UTF8). The table is called Claim:

```sql
SELECT COUNT(*) AS n FROM acme_raw.claim
```

```text
ERROR Invalid object name 'acme_raw.claim'.
```

And in names of columns:

```sql
SELECT COUNT(claim_identifier) AS n FROM acme_raw.Claim
```

```text
ERROR Invalid column name 'claim_identifier'.
```

And in names given in the statement itself:

```sql
WITH Losses AS (SELECT 1 AS x) SELECT x FROM losses
```

```text
ERROR Invalid object name 'losses'.
```

Whole numbers are divided without a rest:

```sql
SELECT COUNT(DISTINCT policy_key) / COUNT(*) AS share, 1.0 * COUNT(DISTINCT policy_key) / COUNT(*) AS right_share FROM acme_star.fact_coverage_year
```

```text
share | right_share
0 | 0.3702
```

LIMIT is unknown:

```sql
SELECT state FROM acme_star.dim_location LIMIT 5
```

```text
ERROR Incorrect syntax near '5'.
```

true and false are 1 and 0:

```sql
SELECT COUNT(*) AS n FROM acme_star.fact_claim WHERE is_outside_coverage_dates = TRUE
```

```text
ERROR Invalid column name 'TRUE'.
```

A subquery inside SUM:

```sql
SELECT SUM(CASE WHEN Policy_Amount_Identifier IN (SELECT Policy_Amount_Identifier FROM acme_raw.Premium) THEN 1 ELSE 0 END) AS n FROM acme_raw.Policy_Amount
```

```text
ERROR Cannot perform an aggregate function on an expression containing an aggregate or a subquery.
```

QUALIFY works, and GROUP BY ALL works, but not both in one SELECT:

```sql
SELECT state, city, COUNT(*) AS places FROM acme_star.dim_location GROUP BY ALL QUALIFY ROW_NUMBER() OVER (PARTITION BY state ORDER BY city) = 1 ORDER BY state
```

```text
ERROR Incorrect syntax near ')'.
```

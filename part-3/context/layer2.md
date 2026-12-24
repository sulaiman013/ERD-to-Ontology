# The semantic layer

You do not write SQL on the data. You send one request, and the layer writes the SQL and returns rows.
Use only the names on this page.

## How to ask

A request is one JSON object:

```json
{
  "metrics": ["total_loss", "loss_ratio"],
  "group_by": ["agent"],
  "filters": [
    {"field": "state", "operator": "in", "value": ["Texas", "Kansas"]},
    {"field": "year", "operator": ">=", "value": 2019},
    {"field": "loss_ratio", "operator": ">", "value": 0.5}
  ],
  "order": [{"field": "loss_ratio", "direction": "desc"}],
  "limit": 5
}
```

- `metrics`: the numbers you want. Leave it empty to get only a list of names or dates.
- `group_by`: what one row of the answer is. Leave it out for one grand total.
- `filters`: all of them have to be true. Operators: `=`, `!=`, `in`, `not in`, `>`, `>=`, `<`, `<=`. `in` and `not in` take a list.
- `order`: `asc` is smallest first, `desc` is largest first. Without it, rows are sorted by `group_by`.
- `limit`: how many rows. It needs an `order`.

Good to know:

- A filter on a dimension is applied before adding up. A filter on a metric is applied to the finished rows, so that metric has to be under `metrics` too.
- Text has to be spelled as in the data, with the same capitals. Dates are written as 2019-06-30.
- Text can only be compared with `=`, `!=`, `in`, `not in`. Numbers, dates, `quarter` and `year_month` can also be compared with the other operators.
- Without a filter on claim details, a list also shows the rows with nothing in them. Their counts and sums are 0, and their averages are empty.

If a request has no agreed meaning, or a name or a value does not exist, you get no numbers. You get a reason, and often what to ask instead.

## Your own arithmetic: `then`

A request can have one more part, `then`: one SELECT, in the SQL of DuckDB. It runs on the rows that the layer returns for this request. Those rows are in a table called `result`, with the names under `group_by` and `metrics` as its columns. It cannot read anything else.

Use it for what the layer has no metric for: a share of the total, the change between two years, the number of rows that pass a test. Leave it out if the layer already gives the answer.

The share of each city in the coverage years:

```json
{
  "metrics": ["coverage_year_count"],
  "group_by": ["city"],
  "then": "SELECT city, coverage_year_count / SUM(coverage_year_count) OVER () AS share FROM result ORDER BY share DESC"
}
```

The number of cities with an average policy size above 50,000:

```json
{
  "metrics": ["average_policy_size"],
  "group_by": ["city"],
  "then": "SELECT COUNT(*) AS cities FROM result WHERE average_policy_size > 50000"
}
```

- Ask the layer for every row and every metric that the arithmetic needs. For a share of everything, or to count rows, put the test, the order and the limit in `then`, not in the request.
- Never add up or average a ratio or an average. For several rows together, ask for the two metrics it is made of, add up each one, and then divide.
- A policy can count in more than one year, so do not add up policy counts over years. Ask the layer for the total.
- With a filter on claim details, groups without such a claim are not in `result`. They do not count as zero.
- Use only numbers that are in `result`. Do not type in numbers from somewhere else.
- The answer can come with a `note` about rows that cannot be added up. Read it before you use the numbers.
- A refusal can also be about `then`. Correct the SELECT and send the whole request again. An answer has at most 10,000 rows.

## Metrics

- `total_premium`: What customers pay for their cover. It is not the most we would pay out. Not by claim details.
- `total_coverage_limit`: The most we would pay out. It is not premium. Not by claim details.
- `policy_count`: Number of policies. A renewed policy counts once, and ended policies count. In a year, it is the policies with a coverage year that starts in that year. Split by a detail of a claim, it is the policies that have such a claim. Do not add up its rows.
- `coverage_year_count`: Number of coverage years, the single years of cover within policies. Split by a detail of a claim, it is the years that have such a claim.
- `average_policy_size`: Average premium a policy brings in over its whole life. If you choose a year, it takes the policies with cover in that year and still counts their whole life. Not by claim details. Do not add up its rows.
- `average_premium_per_coverage_year`: Average premium of one single year of cover. It is not the policy size. Not by claim details. Do not add up its rows.
- `claim_count`: Number of claims, in the coverage year they are recorded against. Split by type of amount, a claim counts once under each type it has.
- `open_claim_count`: Number of claims that have no closed date.
- `claims_outside_coverage_dates`: Number of claims where it happened before the first day or after the last day of the coverage year they are recorded against. Both days are covered.
- `policies_with_claims`: Number of policies with at least one claim. A policy with several claims counts once. In a year, it is the policies with a claim recorded against that year. Do not add up its rows.
- `policies_without_claims`: Number of policies with no claim. With no year chosen, that is no claim in their whole life. In a year, it is no claim recorded against that year. It is policy_count - policies_with_claims. Not by claim details. Do not add up its rows.
- `claims_per_coverage_year`: Number of claims divided by number of coverage years. It shows how often a year of cover leads to a claim. It is claim_count / coverage_year_count. Not by claim details. Do not add up its rows.
- `average_days_to_close`: Average number of days from the day a claim was opened to the day it was closed. Claims that are still open are left out. Do not add up its rows.
- `total_loss`: Loss payments, loss reserves, expense payments and expense reserves together. A policy without claims has a total loss of zero.
- `loss_payments`: Money paid out for what happened. One of the four parts of total loss.
- `loss_reserves`: Money set aside for what happened. One of the four parts of total loss.
- `expense_payments`: Money paid for handling claims. One of the four parts of total loss.
- `expense_reserves`: Money set aside for handling claims. One of the four parts of total loss.
- `average_loss_per_claim`: Total loss divided by the number of claims. Empty where there are no claims. It is total_loss / claim_count. Do not add up its rows.
- `loss_ratio`: Total loss divided by premium, for the same coverage years. 0.43 means 43 percent. With no year chosen, it covers the whole life of the policies. A policy without claims has a loss ratio of zero. It is total_loss / total_premium. Not by claim details. Do not add up its rows.
- `claims_by_event_date`: Number of claims, on the calendar by the day it happened.
- `claims_by_opened_date`: Number of claims, on the calendar by the day the claim was opened.
- `claims_by_closed_date`: Number of closed claims, on the calendar by the day the claim was closed. Claims that are still open are left out.

## Dimensions

Every metric can be split and filtered by every dimension. The exception: metrics with "Not by claim details" cannot use the dimensions under Claim and claim amount.

### Policy

- `policy_number`: The number on the contract. It stays the same when the policy is renewed.
- `policy_start_date` (date): First day of the first coverage year of the policy.
- `policy_end_date` (date): Last day of the last coverage year of the policy.
- `number_of_coverage_years` (number): How many coverage years the policy has in its whole life. 1 means never renewed.
- `has_claims`: Yes if the policy ever had a claim, in its whole life. No if it never had one.

### Policy holder

- `policy_holder`: The person who bought the policy, first and last name. When two people share both names, the birth date is added, as in Ann Lee (born 1970-01-31).
- `policy_holder_first_name`: First name of the policy holder. It needs policy_holder under group_by.
- `policy_holder_last_name`: Last name of the policy holder. It needs policy_holder under group_by.
- `policy_holder_birth_date` (date): Birth date of the policy holder. Empty for one person.
- `policy_holder_person_id` (number): Number of the person who bought the policy. The same number as agent_person_id means the same person.
- `policy_holder_is_also_agent`: Yes if this person also sold at least one policy. No if not.

### Agent

- `agent`: The person who sold the policy, first and last name. When two people share both names, the birth date is added, as in Ann Lee (born 1970-01-31).
- `agent_first_name`: First name of the agent. It needs agent under group_by.
- `agent_last_name`: Last name of the agent. It needs agent under group_by.
- `agent_birth_date` (date): Birth date of the agent. Empty for one person.
- `agent_person_id` (number): Number of the person who sold the policy. The same number as policy_holder_person_id means the same person.
- `agent_is_also_policy_holder`: Yes if this person also bought at least one policy. No if not.

### Place

- `city`: City of the insured property.
- `state`: Full name of the US state of the insured property, for example Texas.
- `state_code`: Two letter code of the same state, for example TX.
- `street_address`: Street address of the insured property. Empty for almost all policies.
- `postal_code`: Postal code of the street address. Empty for almost all policies.

### Coverage year

- `coverage_year` (number): The calendar year the coverage year starts in. June 2019 to May 2020 is 2019.
- `coverage_start_date` (date): First day of the coverage year. This day is covered.
- `coverage_end_date` (date): Last day of the coverage year. This day is covered.
- `policy_year_number` (number): Which year of its policy this is. 1 is the first year, 2 the first renewal.

### Calendar

The calendar goes by the first day of the coverage year, except for these: `claims_by_event_date` goes by the day it happened, `claims_by_opened_date` goes by the day the claim was opened, `claims_by_closed_date` goes by the day the claim was closed.

- `date` (date): The day.
- `year` (number): The calendar year.
- `quarter`: The quarter of any year, Q1 to Q4.
- `month`: The name of the month, of any year, for example January.
- `year_month`: Year and month together, for example 2019-06.

### Claim

- `claim_number`: The number of the claim.
- `catastrophe`: The kind of catastrophe that caused the claim: Hurricane, Tornado, Flood or Fire. No catastrophe means the claim is not linked to one.
- `event_date` (date): The day it happened.
- `opened_date` (date): The day the claim was opened.
- `closed_date` (date): The day the claim was closed. Empty while the claim is open.
- `claim_status`: Open if the claim has no closed date. Closed if it has one.
- `outside_coverage_dates`: Yes if it happened before the first day or after the last day of the coverage year the claim is recorded against. No if not.

### Claim amount

- `amount_type`: Loss Payment, Loss Reserve, Expense Payment or Expense Reserve.
- `paid_or_reserved`: Paid for the two payments. Reserved for the two reserves, money set aside.
- `loss_or_expense`: Loss for what happened. Expense for the cost of handling the claim.

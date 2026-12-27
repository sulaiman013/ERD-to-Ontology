# The star schema

Built 2026-12-27 in Databricks, catalog `workspace`: `acme_raw` (22 tables, as the files arrive), `acme_clean` (9 tables), `acme_star` (10 tables). Picture: `star.svg`. No table or column has a description yet.

Build and test everything from zero: `python build.py` (`--again` when the star is already there: it wipes later descriptions). Test only: `python test_star.py`.

## Facts: what we count and add up

| Table | One row is | Rows | Own columns |
|---|---|---|---|
| `fact_coverage_year` | one year of cover | 8,103 | `coverage_end_date`, `policy_year_number`, `premium`, `coverage_limit` |
| `fact_claim` | one claim | 2,397 | `claim_number`, `event_date`, `opened_date`, `closed_date`, `claim_status`, `days_to_close`, `is_outside_coverage_dates` |
| `fact_claim_amount` | one amount of a claim | 9,222 | `claim_key`, `amount` |

## Dimensions: what we split by

| Table | One row is | Rows | Key, then columns |
|---|---|---|---|
| `dim_policy` | one policy, renewals included | 3,000 | `policy_key`, number, start, end, number of coverage years |
| `dim_policy_holder` | one real person who bought | 2,349 | `policy_holder_key`, `person_number`, names, birth date |
| `dim_agent` | one real person who sold | 60 | `agent_key`, `person_number`, names, birth date |
| `dim_location` | one place | 22 | `location_key`, city, state, state code, street, postal code |
| `dim_catastrophe` | one kind, and "No catastrophe" | 5 | `catastrophe_key`, catastrophe |
| `dim_amount_type` | one kind of amount | 4 | `amount_type_key`, amount type, loss or expense, paid or reserved |
| `dim_date` | one day, 2015 to 2025 | 4,018 | `calendar_date`, year, quarter, month, year and month |

The same `person_number` in both person tables is the same person. There are 10.

## Which fact uses which dimension

| | policy | holder | agent | location | coverage start | catastrophe | amount type | event, opened, closed |
|---|---|---|---|---|---|---|---|---|
| `fact_coverage_year` | x | x | x | x | x | | | |
| `fact_claim` | x | x | x | x | x | x | | x |
| `fact_claim_amount` | x | x | x | x | x | x | x | |

Premium has no catastrophe, so there is no loss ratio per catastrophe. That is the choice from Part 2.

## What cleaning changed

| What | Numbers | Why |
|---|---|---|
| Empty columns out | 52 of 128 | nothing in them |
| Premium and limit apart | 16,206 amounts became 8,103 rows with two columns. Premium 148,532,800, limit 5,672,800,000 | Decision 3 |
| Four tables of numbers became one column | 2,169 + 2,397 + 2,259 + 2,397 = 9,222 amounts, 64,223,390 together | Decision 6 |
| Codes became words | 6,000 roles: AG is Agent, PH is Policy holder | Decision 9 |
| Double persons linked | 4 people. `acme_clean.person` keeps all 2,403 records with both numbers | Decision 10 |
| Claims without a catastrophe | 1,107 point to "No catastrophe" | no row falls out of a join |
| Claims outside their coverage dates | 12 are marked, both end days count as covered | Decision 11 |
| Claims without a closed date | 182 are "Open" | the status column is empty |

A claim takes its policy, people and place from the coverage year it is recorded against (Decision 5). That also holds for claim 12312702, which names another property. The decisions are applied, with their number, in `2_clean.sql` and `3_star.sql`.

## New: nobody had written this down

1. **40 percent of the total loss is money still set aside on closed claims:** 25,725,690 of 64,223,390. Decision 6 counts every reserve, so the star does too. An insurance reader will ask about it.
2. 37 policy holders and 1 agent were under 18 on the first day of a policy. Made-up data, nothing changed.
3. 6 of the 22 places have no insured property. They stay in `dim_location`.
4. `Amount_Type_Code` says "Year" on exactly the 8,103 premiums and nothing on the limits: a second proof that the split is right.

## Choices for you

1. **Closed claims with reserves:** keep counting them (as in Parts 0 to 5), or name it in the post? I kept the decision.
2. **No ready answers in the star.** Left out: "has claims", "is also an agent", whole life premium. Otherwise the star would answer questions that belong to the layer and the ontology.
3. **Two columns do carry a decision:** `claim_status` and `is_outside_coverage_dates`. The second one gives the chatbot the answer to one question of the series already on the star floor. Say so if it should wait for a later floor.
4. **One link between facts:** `claim_key` leads from an amount to its claim, for questions such as "reserves on open claims". It goes from many to one, so it repeats no amount.
5. **No coverage year number on claims.** Policy plus coverage start day names the year (tested: always unique).
6. **Left out of the star, kept in clean:** middle names (2), country, coordinates (8 places), both old person numbers, the place of the event (always the place of the property, or empty).

## Tests

41 checks, all passed. Raw equals the files row by row. All 16,517 filled cells of year x state x agent x catastrophe, for 9 totals, equal the Part 3 layer to the cent on all three floors. So do all 3,000 policies. The ten answers of the answer key come out of the star. One cent added on purpose to one amount made 8 checks fail.

# Notes: the semantic layer in files

Built 2026-12-24 from the decisions, the schema and the Power BI model of Part 2. It has the same 23 numbers and the same details as that model.

## How it works

| File | What it does |
|---|---|
| `metrics.yml` | What every number means, how it is added up, what it may be split by, and the source tables in SQL |
| `engine.py` | Checks a request, writes the SQL, runs it. `answer(request)` or the command line |
| `describe.py` | Writes `../context/layer.md`, the page an AI model reads |
| `naive.sql` | The loss ratio the way people write it first, twice, both wrong |
| `test_layer.py` | All checks |

1. **Check.** Every name has to be in `metrics.yml`, every split has to be allowed, every value has to exist in the data. If not: `Refused(reason, instead)`.
2. **Add up.** Each metric is added up on its own table. Joins only go up, from many rows to one, so no amount is repeated.
3. **Join.** The finished sums are put next to each other, one row per group. Formulas such as the loss ratio come last.

Values never become part of the SQL. The SQL holds markers (`$value_1`), and the values travel separately. The comment lines on top only show them to the reader. The database is opened read only.

**A fault in DuckDB 1.5.5.** When one query uses the same subquery twice, it can mix up the two and return wrong groups without an error. The checks found it: policy holders got the wrong person number. The engine switches that step off (`common_subplan`), see `open_database`.

In Windows PowerShell 5.1, write `\"` for each `"` inside the request. In Git Bash the examples work as they are.

## Choices the decisions did not settle

Taken over from the Power BI model:

1. Premium, loss ratio, policy size, limit, claims per coverage year and policies without claims cannot be split by claim details. The model leaves them empty. The layer refuses and says why.
2. Policy count and coverage year count can be split by claim details. They then count the policies or years that have such a claim.
3. Policy size in a year is still the whole life, for policies with cover starting in that year.
4. Open means no closed date. Place comes from the insured property. Full state names were added. A claim without a catastrophe shows "No catastrophe".
5. Three metrics use the claim's own dates for `year`, `month` and so on. All others use the first day of the coverage year.

New in the layer:

6. **First or last name alone is refused**, as a split and as a filter. The agent or holder has to be in the split as well. The model only warns about it.
7. **Zero or empty.** A sum or count of nothing is 0, an average of nothing is empty. The model leaves some of these zeros out.
8. **A filter on claim details shortens the list.** Policies by number with a filter on Fire shows only policies with a fire claim, not the others with zero.
9. **A filter on a metric** tests the finished rows. The metric has to be in the request, and there has to be a split.
10. **A limit needs an order.** With equal values at the cut, the order of the split decides, and the others are not shown.
11. **Text must match exactly**, also capitals. The refusal suggests close names. A number written as text ("2019") is read as the number.
12. **More or less than** works for numbers, dates, `quarter` and `year_month` only.
13. **An empty value** cannot be used in a filter. `!=` and `not in` keep the rows where the value is empty.

## Deliberately missing

- Comparing with last year, running totals, share of the total.
- Counting the rows that pass a filter on a metric, such as "how many agents are above 1".
- Comparing two dimensions, such as policies where agent and holder are the same person. Both person numbers can be shown side by side.
- "Or" between two different fields, and searching for a part of a name.
- A currency, because the source names none. The underwriter, because nobody has that role.
- Who may see what, saved results, speed.

## Checks, last run 2026-12-24

- 124,956 numbers against separate SQL (total, year, state, agent, policy holder, policy, catastrophe, claim status): 0 different.
- 1,817 numbers against the open Power BI model (total, year, agent, state), every metric against the measure of the same name: no difference in meaning.
- 91 of them differ after the fourth decimal, by 0.00005 at most, all in the three averages of money (policy size, premium per coverage year, loss per claim). Power BI stores money with four decimals and rounds these averages. The same measure without that rounding gives the number of the layer.
- Split by every dimension and added up again, 667 pairs: only counts of policies, and counts split finer than the thing they count, do not add up. `test_layer.py` prints the list.
- 179 wrong requests: 179 refused.
- Random requests against a second calculation in pandas, from the CSV files: 0 different. This was done once and is not in `test_layer.py`.

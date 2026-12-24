# Notes: the Power BI model, extended

2026-12-24. A copy of the model of Part 2, taught what is on `context/extra.md`. 10 tables, 12 relationships, 35 visible measures and 4 hidden helpers. Everything of Part 2 is still in it, except the two things under "Corrected".

## Added

| From the page | In the model | Why this way |
|---|---|---|
| Person and role | `Policy Holder Count`, `Agent Count`, `People Count`. Descriptions say that these are roles, and that customer means policy holder | The two role tables of Part 2 already share one Person ID |
| Own policy | `Policy[Is Own Policy]`, `Own Policy Count` | A plain yes or no for each policy |
| Connected | `Connection Group` on Agent and Policy Holder | The same number means connected. Worked out in Power Query when the data loads |
| Who stands behind whom | Table `Line of Sales` with `Number of Steps` and `People Between`, measure `Lines of Sales` | DAX cannot follow a line of unknown length. A table with every line worked out in advance is the usual answer (a bridge table). It has 3,549 rows |
| Storm, weather | `Claim[Caused by Storm]`, `Claim[Caused by Weather]` | Two columns, because every storm is also weather |
| Three rules for a claim | Rule 1 was there: `Outside Coverage Dates`. New: `Names Another Insured Object`, `Dates Out of Order`, `Breaks a Rule`, a measure for each, and `Insured Object Number` on Policy and Claim | One column for each rule, so you see which one is broken |
| Cover limit | `Cover Limit of One Policy`, `Cover Limit on One Day`, `Policies on One Day` | The day comes from the Date table. No day means the last day in our data. Later days stay empty |
| Where our data ends | `Last Day in Our Data`, `Coverage Year[Loss Is Final]`, `Coverage Years Not Final` | The last day is read from the data: the latest start, event, opening or closing |
| What we do not have | Sentences in the descriptions of Policy, Claim, Claim Amount and Insurance Measures | There is no other place for it |

`Policies on One Day` and the three counts of people are not asked for on the page. They are the numbers that go with it.

## Corrected

- `Total Coverage Limit` is gone. It added up the years of a policy: 5,672,800,000. On 31 December 2024 the limits are 656,200,000.
- The hidden column `Coverage Limit` is now called `Cover Limit`, the word on the page, and its description says never to add up years.
- `Total Loss`, `Loss Ratio`, `Claim Count` and `Claims per Coverage Year` give the same numbers. Their descriptions now say that coverage years that started in 2024 are not final.

## What did not fit

1. **How two people are connected.** The model knows that they are, not through whom or how far, once the direction does not matter. That needs a row for every pair: 2,876,401 pairs for 2,399 people. Only lines from seller to buyer are stored.
2. **Connected says little here.** All 2,399 people are in one group, so any two are connected. That is a fact about the data, not a fault.
3. **"Is a kind of".** The model does not know that a hurricane is a storm and a storm is weather. It has two columns with yes and no. A new kind of storm means changing a formula.
4. **Rules.** A model can mark a claim that breaks a rule. It cannot refuse it, or say that somebody has to look, other than in a description.
5. **"Never add up".** The right measures are there and the column is hidden, but a query can still add up the hidden column.
6. **What we do not have.** Only sentences. Nothing stops somebody from calling premium minus loss a profit.
7. **One person, two roles.** There is no Person table. It would reach a policy along two routes, and Power BI lets only one be active.

## Good to know

- The page says coverage years that started in 2024 run on into 2025. For 89 of the 944 that is not so: they started on 1 January and ended on 31 December 2024. They count as not final too, as the page wants, because `Loss Is Final` asks for an end before the last day.
- 31 December 2024 is written out in some descriptions. The measure and the column move along with new data, those sentences do not.
- `Line of Sales` does not look at when the sales took place, because the page does not.
- `Line of Sales` does not filter policies or claims. Other measures repeat their total when you split them by it. Its description says so.
- Not used: the AI instructions of Power BI (Prep data for AI). They are free text, so that would be the page again.
- The saved DAX query of Part 2 was not copied.

## Use

- Open `Insurance Part 4.pbip`. The data is saved with it. If it comes up empty: `python reload_model.py`, then save.
- `python engine.py "EVALUATE ..."`. In code: `from engine import run, date_columns`. It knows the copy by an annotation in the model.
- After a change: `python build_context.py` writes `../context/powerbi.md`, and `python check_model.py` checks everything, with the original open too. The last run is in `check_results.txt`.
- While the copy is open, do not use `../../part-2/engine.py`. It takes the first model that has its tables, and that can be this one.

# Model notes: Insurance

Built 2026-12-23 from the CSV files and the decisions only. Import model, 9 tables, 10 relationships, 23 visible measures and 3 hidden helpers.

## Tables

One chain, so every filter flows one way: people and place, then policy, coverage year, claim, claim amount.

| Table | One row is | Why it is shaped this way |
|---|---|---|
| Policy (3,000) | one policy, renewals included | The thing people count. Holds the links to holder, agent and place. |
| Policy Holder (2,349), Agent (60) | one real person | Two tables because one person can be both. Records with the same first name, last name and birth date are merged. The same Person ID in both tables is the same person. |
| Insured Location (22) | one place | City and state of the insured property. |
| Coverage Year (8,103) | one year of cover | Premium lives here, so it is never repeated by claims. |
| Claim (2,397) | one claim | Linked to the coverage year it is recorded against. |
| Claim Amount (9,222) | one amount | The four source subtype tables became one column, Amount Type. |
| Date (4,018) | one day | Filters by the first day of the coverage year. Links to the claim dates exist but are inactive. |
| Insurance Measures | nothing | Only holds the measures. |

## Measures

**Premium and policies**
- Total Premium: what customers pay. For one policy with no year chosen, this is its size.
- Policy Count: policies, a renewed one counts once.
- Coverage Year Count: single years of cover.
- Average Policy Size: whole life premium per policy.
- Average Premium per Coverage Year: premium of one year of cover.
- Total Coverage Limit: the most we would pay out. Not premium.

**Claims**
- Claim Count, Open Claim Count, Claims Outside Coverage Dates: claims, those with no closed date, those that happened outside their coverage year.
- Policies With Claims, Policies Without Claims: policies with at least one, or none.
- Claims per Coverage Year: how often a year of cover leads to a claim.
- Average Days to Close: opened to closed, closed claims only.

**Losses and loss ratio**
- Loss Payments, Loss Reserves, Expense Payments, Expense Reserves: the four parts.
- Total Loss: the four parts together, zero for a policy without claims.
- Average Loss per Claim: total loss over number of claims.
- Loss Ratio: total loss over premium for the same coverage years, total over total.

**Claims by calendar date**
- Claims by Event Date, Claims by Opened Date, Claims by Closed Date: the only measures that go by the claim's own dates.

## Choices the decisions did not settle

1. **Premium split by a detail of a claim is empty**, and so are loss ratio, policy size, coverage limit, claims per coverage year and policies without claims. Premium is not charged per claim, so a loss ratio per catastrophe has no agreed meaning. The other option is all premium under each catastrophe's losses.
2. **Counts split by a detail of a claim** count the policies or years that have such a claim. One policy can count under two kinds.
3. **Policy size with a year chosen** still means the whole life, for the policies with a coverage year starting in that year.
4. **Policies in a year** are those with a coverage year that starts in that year. Without claims in a year means none recorded against that year.
5. **Zero or empty:** counts and losses show zero for a policy without claims. Averages per claim are empty.
6. **Open or closed** comes from the closed date, because the status column in the source is empty.
7. **No catastrophe** is the label for the 1,107 claims that are not linked to one.
8. **Names:** three full names belong to two different people each, so those six show their birth date. Middle names are left out. Only two records have one, and they show as Mary Holder and Bob Agent. Neither has a birth date, and nobody shares their names.
9. **Place** comes from the insured property, because two policies have no place of their own. Full state names were added.
10. **One odd claim:** 12312702 is recorded against policy 31003000336 but names the property of policy 31003000337. It follows the coverage year, as decision 5 says.
11. **No currency sign.** The source names no currency.
12. **Left out:** empty columns, the Underwriter role (nobody has it), Agreement (repeats policy number and start date), the date on claim amounts (always the opened date, or empty), and coordinates.

## Use

- Open `model/Insurance.pbip`. The data is saved with it. If it comes up empty, press Refresh or run `python reload_model.py`, then save.
- If the CSV files move, change the `Source Folder` parameter.
- After any change to the model, run `python describe_model.py` and `python checks/check_model.py`. The last run is in `checks/check_results.txt`.

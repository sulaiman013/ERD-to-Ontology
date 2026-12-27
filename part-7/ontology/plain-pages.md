# The ontology without the field names of the layer

What the chatbot reads in `raw_ontology` and `star_ontology`. There is one set of 40 pages everywhere (`pages.json`), and every setup searches the same entries. When one of these two setups opens a page, `plain.py` takes the field names out at that moment. The layer and the view read the pages word for word. No hand and no AI touched a page. `python ontology/plain.py` prints every change.

**Why two versions:** the pages were written next to the semantic layer. 35 of the 40 use its field names, 15 speak of it. On the raw tables and on the star these names do not exist, so the same words would send the chatbot looking for things that are not there. It happens on opening and not in the tables, because Databricks cannot keep two sets of pages apart in its search, and the procedure should be the same on every platform. My decision, on 2026-12-27, before any number of round 3 was seen.

**The rule** is at the top of `plain.py`: sentences or parts of sentences that name the layer go, every field name that is left becomes plain words (`total_loss` is then total loss), nothing else changes, nothing is added.

| | |
|---|---|
| Pages changed | 36 of 40 |
| Sentences where only a field name became plain words | 56 |
| Sentences shortened | 5 |
| Sentences taken out | 13 |

The worked out formulas (`total_loss / total_premium`) are spelled the same way: total loss / total premium. Names, synonyms, kinds, neighbours and the search are the same.

## Nothing gained, and what was lost

`test_plain.py` proves for every page: each word of the new version stands in the old one, in the same order, and every number, day and rule in capitals is still there or in the list below. **The 18 places where words were lost, all of them:**

| Page | Taken out | What of it is about the business | Where that still stands |
|---|---|---|---|
| Policy holder (customer) | In the semantic layer the detail is `policy_holder`, with `policy_holder_person_id` as the number of the person. | the field name only | "the person who bought the policy" |
| Agent (who sold it) | In the semantic layer the detail is `agent`, with `agent_person_id` as the number of the person. | the field name only | "Whoever sold the policy is its agent." |
| Person with two roles | In the semantic layer, `agent_is_also_policy_holder` and `policy_holder_is_also_agent` tell who has both. | the field names only | "when agent person id and policy holder person id are equal, it is the same person" |
| Same person, entered twice | The semantic layer has already put these records together: everything they bought or sold counts under one number, `policy_holder_person_id` or `agent_person_id`. **became** Everything they bought or sold counts under one number, policy holder person id or agent person id. | nothing: it says what a list of the layer looks like | the rule itself: "Two records are one person when the first name, the last name and the birth date are all the same." |
| Same person, entered twice | So a list from the layer has no doubles left. | nothing: it says what a list of the layer looks like | the rule itself: "Two records are one person when the first name, the last name and the birth date are all the same." |
| Same person, entered twice | The layer shows the result of the merging, not the old records behind it. | nothing: it says what a list of the layer looks like | the rule itself: "Two records are one person when the first name, the last name and the birth date are all the same." |
| Same person, entered twice | Which record numbers were joined cannot be seen there. | nothing: it says what a list of the layer looks like | the rule itself: "Two records are one person when the first name, the last name and the birth date are all the same." |
| Finding a person by name | When two people share both names, the semantic layer puts the birth date behind the name, as in "Ann Lee (born 1970-01-31)". | how the layer writes two people with one name | "The person number keeps them apart. Ask which one is meant", and on the page before: "Same name but another birth date means two different people." |
| Own policy (sold to themselves) | The number that proves it is the same in both roles: in the semantic layer, `agent_person_id` equals `policy_holder_person_id` for the same `policy_number`. **became** The number that proves it is the same in both roles. | the field names | the rest of the sentence, and the description: "the agent and the policy holder are the same person" |
| Who sold to whom (connected people) | In the semantic layer, take `agent` and `policy_holder` with `agent_person_id` and `policy_holder_person_id`, and go on step by step. | the field names only | "Up: who sold to this agent? Down: which buyers are agents themselves" |
| New business | In the semantic layer that is `policy_count` with `policy_year_number` 1 for that `coverage_year`, or `policy_start_date` in that year. | nothing new: it says the sentence before it in field names | "means policies whose first coverage year starts in 2021" |
| Coverage year | This is the usual meaning of a year in our numbers: `coverage_year` in the semantic layer. **became** This is the usual meaning of a year in our numbers. | the field name | the rest of the sentence |
| Premium | Revenue, income and turnover mean premium here: `total_premium` in the semantic layer. **became** Revenue, income and turnover mean premium here. | the field name | the rest of the sentence |
| Cover limit | In the semantic layer that is `total_coverage_limit` with `coverage_start_date` on or before the day and `coverage_end_date` on or after it, split by `policy_number` and then added up. | nothing new: it says the sentence before it in field names | "Many policies: name a day, and add up the coverage years that hold on that day, one for each policy." |
| Open claim | In the semantic layer: `open_claim_count` and the detail `claim_status`. | the field names only | "A claim with a closed date is closed, one without is open." |
| Catastrophe | In the semantic layer the detail is `catastrophe`. | the field name only | the description names the four kinds |
| Place (state and city) | Every place in our numbers is the place of the insured property: `state`, `state_code` and `city` in the semantic layer. **became** Every place in our numbers is the place of the insured property. | the field names | the rest of the sentence |
| Claims to check (three rules) | The semantic layer has no detail for this one, so say that it was not checked. | nothing: it says what the layer cannot check | the rule itself: "The property the claim names is the property of its policy." |

Two things a careful reader will see:
- One sentence describes what the layer does without naming it, so the rule leaves it in: "That is what total coverage limit gives when nothing is chosen." It means nothing on a table and does no harm.
- The last sentence of the page "Same person, entered twice" says that the old records "cannot be seen there", in the layer. On the raw tables they can be seen. The rule names this phrase, it is the one place where the rule was written for a single sentence.

## Three examples

| Before | After |
|---|---|
| Premium for 2024 is there in full, but `total_loss`, `claim_count` and `loss_ratio` for 2024 are not final. | Premium for 2024 is there in full, but total loss, claim count and loss ratio for 2024 are not final. |
| Revenue, income and turnover mean premium here: `total_premium` in the semantic layer. | Revenue, income and turnover mean premium here. |
| In the semantic layer: `open_claim_count` and the detail `claim_status`. | (gone) |

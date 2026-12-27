# The ontology of ACME in Microsoft Fabric: the design

2026-12-27. Design only, nothing exists in Fabric yet. `model.yml` holds the whole ontology, `pages-to-ontology.csv` the place of every statement, `checks.sql` the proofs.

## In short

An ontology says which **things** a company has, how they **hang together**, and what **holds** for them. A table says "policy_holder_key". An ontology says "every policy has one policy holder, that is a person, and the same person can also be an agent".

- **10 things** (entity types) with 39 properties, **10 relationships**, **27 rules**.
- **The 40 pages are all in it, letter for letter:** 418 statements, each in one place, none changed. The 552 synonyms and 40 titles too.
- **New is what Fabric needs on top:** short definitions, how many on each side, keys, links to the tables. The new sentences are 13 percent on top of the pages.
- **The chatbot works as on the other platforms:** it searches, opens an entry, then asks the data. It never sees a table name in the ontology.

```mermaid
flowchart LR
  LP[Loss Payment] -->|pays for damage of| C[Claim]
  LR[Loss Reserve] -->|is set aside for damage of| C
  EP[Expense Payment] -->|pays for handling of| C
  ER[Expense Reserve] -->|is set aside for handling of| C
  C -->|is linked to catastrophe| K[Catastrophe]
  C -->|is recorded against| Y[Coverage Year]
  Y -->|belongs to policy| P[Policy]
  P -->|has policy holder| H[Person]
  P -->|was sold by agent| H
  P -->|insures property in| O[Place]
```

## 1. The things

Every property has its own definition in `model.yml`. Synonyms are those of the page. The five types without a page have none: the words for them stand at the rules (Paid out, Reserves, Claim expenses).

| Type: what one of them is | Synonyms, for example | Properties (**key**) | Reads |
|---|---|---|---|
| **Person**: one real person, however often they were entered | none | **PersonNumber** (integer), FullName, FirstName, LastName (text), BirthDate (date) | `acme_things.person` |
| **Policy**: one contract with its own number, all renewals included | contract, book of business | **PolicyNumber** (text), PolicyStartDate, PolicyEndDate (dates: first and last covered day), NumberOfCoverageYears (integer: 1 means never renewed) | `acme_things.policy` |
| **Coverage Year**: one year of cover within one policy | policy period, term | **CoverageYearNumber**, StartYear (integer: the year it is named after), CoverageStartDate, CoverageEndDate (both days covered), PolicyYearNumber (integer: 1 is the first year), Premium, CoverLimit (money) | `acme_things.coverage_year` |
| **Place**: one city, or one street address in a city | location, state, city | **PlaceNumber** (integer), City, State, StateCode, StreetAddress, PostalCode (text) | `acme_star.dim_location` |
| **Claim**: one request for us to pay | case, incident | **ClaimNumber** (text), EventDate, ReportedDate (never recorded), OpenedDate, ClosedDate (empty: open), ClaimStatus (Open, Closed), DaysToClose (integer), OutsideCoverageDates (yes or no) | `acme_things.claim` |
| **Catastrophe**: one kind of disaster, not a single storm | cat, peril | **CatastropheKind** (text: Hurricane, Tornado, Flood, Fire, No catastrophe) | `acme_star.dim_catastrophe` |
| **Loss Payment**, **Expense Payment**: one amount that was paid, for the damage or for the handling | at the rules | a **number** (integer), PaidAmount (money) | one table each |
| **Loss Reserve**, **Expense Reserve**: one amount set aside, for the damage or for the handling | at the rules | a **number** (integer), ReservedAmount (money) | one table each |

**Why like this**

- **One Person, two roles.** Our pages say it themselves: "Policy holder is a role, not a kind of person." So policy holder and agent are two relationships from Policy to Person. An own policy is one where both lead to the same person, and a line of sales runs through one type. With two types, ten people would exist twice and never meet.
- **Coverage Year is a thing of its own.** It has its own days, premium and limit, and claims point to it. Premium and cover limit are its properties, because each year has exactly one of each.
- **Four kinds of money, four types.** Paid is not set aside, damage is not handling. One type "amount" with a code would hide that.
- **Open, active and new are no types.** They change with the day, so they are a property or a rule.
- **One path between two types.** The star has short cuts from claim to policy, people and place. They are left out. Check R11 shows that they lead to the same.

**Left out:** the calendar (days are properties), the event (each claim has its own, its day is enough), the insured property (one for each policy, the star keeps only its place), the underwriter (nobody has that role), numbers as Fabric "metrics" (they need the Power BI model, and no tool hands them to an outsider), inheritance, namespaces, and the graph.

## 2. Where the 40 pages went

| Home | Pages | Which |
|---|---|---|
| Type | 5 | Policy, Coverage year, Claim, Catastrophe, Place |
| Relationship | 2 | Policy holder, Agent |
| Property | 6 | Premium, Cover limit, Open claim, Time to close a claim, Outside the coverage dates, Same person entered twice |
| Rule | 27 | all others, under their old title |

Eight statements moved from their page to the thing they define, for example "An empty `closed_date` means that the claim is open" to ClosedDate. The 60 links between the pages are not copied, because Fabric cannot link a rule to a rule. The two ends of each link still meet, at one type or over one relationship.

**New, listed apart** (last block of the table): 46 definitions, 10 sentences "one X is ...", how many on both sides and the backward reading of 10 relationships, 7 units, all in all 83 short texts. Then keys, table links, rule links, and the 11 formulas that the ontology on Snowflake had too. The definitions follow the descriptions of the star and the help of the layer.

## 3. Gaps, the end of the data, "never add up", "ask back"

| Kind | Where | Why there |
|---|---|---|
| "We do not have this", about one thing | in the text of that thing (no teams at Agent, no regions at Place) | it is read when the thing is opened, and descriptions are the part that Microsoft's own agent is documented to read |
| Whole lists of gaps | 4 rules: what we do not know about a claim, about people and policies, Profit and running costs, Zero none and not known | no single thing owns them. They are linked to types, so opening a type names them |
| The data ends | rule Where our data begins and ends, and wherever a page already says it (9 pages) | it holds for everything |
| Never add up | at the amount (CoverLimit) or the ratio (rule Loss ratio) | whoever needs the number reads it there |
| Ask back | rules: Finding a person, Two roles, Size, Best and worst. For regions: Place | it tells how to answer, not what a thing is |

"Both" only where the pages say it twice. I add no repetition: with it, this ontology would press harder than the other two. Fabric keeps rules as text and never runs them.

## 4. What the tables need

A new schema `acme_things` with eight small tables, written once by Spark. The star is only read. The SQL is in `model.yml`.

| Star | As it is? | Idea |
|---|---|---|
| dim_location, dim_catastrophe | yes | one key, no money |
| dim_policy | no | add policy holder, agent and place from fact_coverage_year (the same in all years of a policy) |
| dim_policy_holder, dim_agent | no | UNION, one row for each person |
| fact_coverage_year | no | policy number and start year added, money as double |
| fact_claim | no | the number of the coverage year instead of a join over two columns |
| fact_claim_amount, dim_amount_type | no | four tables, one for each kind, because a type cannot filter rows. Money as double |

## 5. How our chatbot reads it

Prompts, the two actions, eight steps and the search rule stay as they are.

| Step | Who does it |
|---|---|
| Before the run: read everything once with `getDefinition`, save it with its hash | Fabric |
| `search_ontology`: words in, up to ten titles with one line each | **ours.** Fabric has no search without Microsoft's AI. The rule is that of Snowflake, over 45 entries: 10 types, 2 roles, 6 properties, 27 rules |
| `open_entry` on a type or property | Fabric's `list_ontology_entities` with the name of the type |
| `open_entry` on a rule | Fabric's `list_ontology_rules` |
| Relationships, in both directions, under "Connected with" | from `getDefinition`, put there by **our** program, because no tool lists them |

Each entry is fetched once and kept, so a whole run needs about 45 reads. The builder's trial of today showed that the two list tools give descriptions, synonyms, keys, columns and rules, want the exact name, and give no relationships. If they drop a text of ours, the same text comes from `getDefinition`, and the post says so. This fills the two gaps `look` and `read` in `runner/door.py`.

**Example**, as the program gives it back today from `model.yml`. Search "customer", first of the lines:

> \- Policy holder (customer) (also called: customer, customers, policyholder, policy holders, client, clients, insured, the insured, buyer, PH, cust). The person who bought a policy from us. Customer is the everyday word for the same thing.

Open "Loss Payment", the last four rules left out here:

> Loss Payment (entity type)
>
> Money paid for the damage of one claim. Not the cost of handling it.
>
> One Loss Payment is one amount that was paid.
>
> What is recorded of it:
> \- Loss Payment Number (key): A number that only tells one amount from another.
> \- Paid Amount (money, the source names no currency): The amount of money that has gone out.
>
> Connected with:
> \- pays for damage of: Claim. The claim whose damage this money was paid for. Every loss payment belongs to one claim. A claim can have none, one or several.
> \- rule: 2024 is not final. Claims for coverage years that started in 2024 are still missing, so their losses and loss ratio look too good.
> \- rule: Total loss. All money for claims: paid and set aside, for the damage and for the handling. Our usual meaning of what claims cost us.

## 6. Four grounds, one ontology

**The rule: names of tables, columns and joins never reach the chatbot, on any ground.** They stay in Fabric. A test looks for them in every text.

| Ground | Taken out | What the run without the ontology knows |
|---|---|---|
| raw data | tables and joins, and the field names of the layer (`plain.py`, unchanged) | the raw tables with their columns. Tables and joins would give away the star |
| described star | the same | tables, keys, descriptions. So the ontology adds no knowledge of the schema |
| our layer | tables and joins. The field names stay | the help text of the layer |
| Power BI model | as on the layer | the definition of the model |

Nothing has to be added to the runs without the ontology. The new sentences are written so that they hold on all four grounds.

## 7. Checks before the freeze

- **`checks.sql`:** 75 checks (keys, rows and money against the star, both sides of every relationship, properties, rules, gaps). Today all are right on the local star. I broke the data on purpose, and each of the 75 failed at least once.
- **24 practice questions** of my own, never from the test, with the entries they need. In 10 of them the right answer is no plain number: a gap, a question back or a warning.
- **Search:** with these 24 questions a needed entry comes first 14 times and among the first three 20 times, exactly as with the 40 pages. It misses questions that share no word with the entry, for example a bare family name.
- **Still to do by the builder:** a cold reader who gets only names and texts, and the hash.

| Known mistake | Here? |
|---|---|
| Tables renamed as types, a status as a type, a relationship called "is" | no |
| A type for "other" | yes, one entry: No catastrophe. The star, the layer and our pages all use it |
| Technical numbers | yes, six keys (coverage year, place, four kinds of money), because the business has none |
| Two types for one person, two paths, a filter inside a type | no |
| Key of two columns, decimal, smallint, one name with two data types | no |
| Texts above 4,000 letters | no, the longest has 847 |
| Built around the questions | no, they were never opened |

## 8. Build order

The builder's trial of today already proved the way: TMDL files sent by REST, generation 2, bound to our lakehouse, one description, one synonym, one rule, all read back.

1. **Trial A:** Policy, Coverage Year, "belongs to policy", rule Active policy, built from `model.yml`. Always send `database.tmdl`: JSON files silently make the old kind that is switched off on 31 January 2027.
2. **Read it back** with `getDefinition` and the list tools. New questions: do names with spaces, paragraphs, lists, quotes, backticks, synonyms of a property and filled annotations return letter for letter? If paragraphs get lost, the text goes on one line with a mark that our program turns back.
3. **Trial B:** Person with its two relationships. No Microsoft page shows two between the same pair. If Fabric refuses: Policy Holder and Agent become two types on the two star tables, with the same PersonNumber.
4. **The whole.** Every update replaces everything, so always send all files, with fixed `lineageTag`s. After that only the program writes, never the browser.
5. **Prove and freeze:** compare, `checks.sql`, practice questions, hash. Delete the trials: each ontology brings an Eventhouse and an empty graph along, billed while awake, and they go with it. Close the browser page, pause the capacity.

Only if the graph is wanted one day: `Sql.Database(...)` as the source and eight `ONT_` annotations on the partition of each table, otherwise every type is "Ineligible".

## Decisions for the owner

1. **May the chatbot read the new sentences too (13 percent more than the pages)?** I recommend yes, and one sentence in the post: this is what an ontology in Fabric brings along. The pasted text stays the 40 pages.
2. **Should the chatbot on the star see which column belongs to which property?** I recommend no in the twelve setups, because the other platforms did not show it. If wanted, one round of its own afterwards.
3. **Fill the graph?** I recommend no. Our questions go to the tables in SQL, and an idle graph costs about 24 dollars a month for storage.

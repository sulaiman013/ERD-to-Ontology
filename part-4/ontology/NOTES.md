# Notes on the ontology

**The files.** `insurance.ttl` says what the words mean. `rules.ttl` holds the three rules for a claim. `by_hand.sparql` holds the conclusions that no reasoner drew for us. `build.py` makes the graph, `engine.py` answers questions, `describe.py` writes the pages for the AI, `test_ontology.py` checks everything against separate SQL. `plain.ttl` is the plain version.

## How it works

`python build.py both`, about 70 seconds:

1. Load the tables as facts: 177,944 after merging 4 pairs of records (2,403 records, 2,399 persons).
2. The reasoner `owlrl` follows the two chains (35 s, on the few facts it needs; on less than half of the graph it needed 7 minutes).
3. The reasoner `reasonable` draws all other conclusions (7 s, on everything).
4. Our own SPARQL rules run. SHACL checks all 2,397 claims.
5. `reasonable` runs once more, for what follows from step 4.

## What a machine concludes, and what we wrote by hand

| By a reasoner, from the ontology: 79,295 facts | |
|---|---|
| Roles: who sold a policy is an agent | 60 agents, 2,349 policy holders, 10 are both |
| Relationships from the other end | 16,500 |
| Chains: "sold a policy to", "insures" | 2,986 and 3,000 |
| "Stands behind", over any number of sales | 3,546 pairs, 560 more than the direct ones |
| A catastrophe named Hurricane is a hurricane, a storm, and weather | 4 entries, used by 1,290 claims |
| Four kinds of money are all claim amounts | 37,116 |
| What is in a city is in its state | 5,395 |
| To check: own policies and claims that break a rule | 15 |

| By a rule we wrote: 9,980 facts | Why not by a reasoner |
|---|---|
| Same person (4 pairs) | The ontology says it (`owl:hasKey`), but `reasonable` skips it and `owlrl` 7.6.2 has a bug: it ignores the last item of the key, here the birth date. It would merge 3 more pairs of different people. |
| Calendar year (8,103) | OWL cannot take the year out of a date. |
| Own policy (2) | "Both ends are the same person" is not possible in OWL 2 RL. |
| Policy without claims (1,871) | For OWL, a missing fact is unknown, not false. |

So the most interesting finding, the own policy, is **not** a machine conclusion. It is a rule of one line. Merging the two records into one address is also our own code: a reasoner would keep both addresses and repeat every fact for each, and then everything these four people sold or bought counts twice.

The rules for a claim (13 facts) are checks, not conclusions. Rule 1 finds 12 claims, rule 2 finds one, rule 3 none.

## What the pages did not settle

- **Connected.** All 2,399 persons are connected with each other. As facts that is 5.8 million times "yes". So the graph stores one step (`:directlyConnectedTo`), and a question walks on with `+`.
- **Stands behind.** The two people with an own policy also stand behind themselves.
- **No birth date** (2 people): never merged with anybody.
- **State and city** are those of the insured object. For a policy they are the same wherever both are known. Two events have no place. Nine places in Austin became one city.
- **Catastrophe.** The table has four entries, one per kind. It does not tell one hurricane from another.
- **No close date** (182 claims) is left as it is. The pages do not say that such a claim is still open.
- **2024.** 89 of the 944 coverage years that started in 2024 ended on 31 December 2024. The page counts all as not final, and so do we.
- **"To check"** is our word for what the pages say twice: somebody has to look at it.
- "Money paid for the loss" and similar short sentences for the four amounts are our wording.

## What we changed in the public ontology

Agent and policy holder are roles of a person, not two kinds of things. Dates have no time. New names: `PolicyCoverageDetail` is `CoverageYear`, `policyCoverageEffectiveDate` and `ExpirationDate` are `coverageFirstDay` and `coverageLastDay`, `policyEffectiveDate` and `ExpirationDate` are `policyFirstDay` and `policyLastDay`, `agentId` and `policyHolderId` are `personId`. From its mapping: `InsurableObject` is `InsuredObject`, `PolicyAmount` is `CoverLimit`, `Location` is `City` and `State`. Left out: monthly premium and premium period.

## Deliberately missing

- Total loss, loss ratio and policy size are explained, but not stored. An ontology cannot add or divide.
- The latest coverage year of a policy: a question can find it.
- Underwriters (a role in the table that nobody has), country, latitude and longitude, and the date on a claim amount (it is always the day the claim was opened, or empty).

## The plain version

It follows the public mapping. It has the same data (and the monthly premium and the premium period, which the public ontology has), but no sentence, no conclusion, no merging. We repaired one mistake of the mapping (it writes `Policy-Holder-1` in one place and `PolicyHolder-1` in another) and gave the four amounts their class. The cover limit has its public name there, `:policyAmount`.

## Good to know

- `xsd:date` is not on the official list of data types of OWL 2. Both reasoners simply pass it on.
- Oxigraph 0.5.14 counts equal values only once behind a path with `|`, against the SPARQL standard. Two equal amounts would become one. The engine refuses such a path and asks for UNION.
- In SPARQL an unknown name finds nothing, without an error. The engine makes it an error, with a hint.
- `:daysBetween(?from, ?to)` is an addition of the engine, in both versions.

# Part 2: what a semantic model adds

2026-12-23. The same ten questions as Part 1, the same two Claude models (Haiku 5.5 and Sonnet 5.6), three runs each, now on a Power BI model. 240 answers, one round. Files were frozen before the first question (`FROZEN.txt`).

| Of 60 answers each | Part 1: names | Part 1: ERD | Part 1: ERD + page | `model` | `model_page` | `model_measures` | `measures_only` |
|---|---|---|---|---|---|---|---|
| **Right** | 23 (38%) | 24 (40%) | 56 (93%) | **34 (57%)** | **57 (95%)** | **59 (98%)** | **58 (97%)** |
| Another fair reading | 10 | 10 | 0 | 18 | 0 | 0 | 0 |
| Wrong | 18 | 23 | 4 | 5 | 3 | 0 | 2 |
| Asked back or gave up | 9 | 3 | 0 | 3 | 0 | 0 | 0 |
| Query failed | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Haiku, right of 30 | 10 | 10 | 26 | 15 | 27 | 29 | 28 |
| Sonnet, right of 30 | 13 | 14 | 30 | 19 | 30 | 30 | 30 |

- `model`: tables, columns and relationships. `model_page`: the same, plus Part 1's page of definitions. `model_measures`: the same as `model`, plus measures and descriptions. `measures_only`: it picks measures and columns and writes no code.
- **A gap of 3 or fewer is a draw.** So the page in Part 1 (56), `model_page` (57), `measures_only` (58) and `model_measures` (59) are all level.

## Right answers per question, of 6

| Question | names | ERD | ERD + page | `model` | `model_page` | `model_measures` | `measures_only` |
|---|---|---|---|---|---|---|---|
| Q1 How many policies | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| Q2 Never had a claim | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Q3 Total loss | 0 | 1 | 6 | 0 | 6 | 6 | 6 |
| Q4 Average policy size | 4 | 3 | 6 | 0 (3 asked) | 6 | 6 | 6 |
| Q5 Loss ratio and agent, each policy | 0 | 1 | 4 | 0 | 5 | 6 | 4 |
| Q6 Loss ratio in 2022 | 0 | 0 | 6 | 1 | 6 | 6 | 6 |
| Q7 Agents with a tornado claim | 1 | 1 | 6 | 6 | 6 | 5 | 6 |
| Q8 Both agent and policy holder | 0 | 0 | 4 | 6 | 6 | 6 | 6 |
| Q9 Policies sold by Bob | 0 | 0 | 6 | 4 | 4 | 6 | 6 |
| Q10 Claims outside coverage dates | 6 | 6 | 6 | 6 | 6 | 6 | 6 |

## Findings

1. **One page of plain words did as well as 23 visible measures with descriptions.** 57 against 59 is a draw. Without either, the same model got 34. What mattered was that somebody wrote the meaning down. Where it was written made no difference we can see.
2. **The shape of the model answers "who". It does not answer "what does this word mean".** On the three questions about people and paths (Q7 to Q9), right answers went from 1 of 18 with the ERD to 16 of 18 with the bare model. On the four questions about a defined number (Q3 to Q6) they did not improve: 5 of 24, then 1 of 24.
3. **Without a definition, all 18 answers about losses put forward a number without expenses.** The model has a column called "Loss or Expense", so they kept "Loss". That gives 49.2 million where the agreed total is 64.2 million. With the page or the measures: 0 of 54.
4. **A ready-made column was hardly used until somebody described it.** The model has Yes/No columns that already hold the answer to Q8 and Q10. With the name alone they decided 1 of 12 answers, and with the page 0 of 12. With descriptions: 12 of 12, at both levels that had them. The names-only answers were still right: the chatbots worked it out from the person's number and the dates. Three of Sonnet's showed the ready-made column next to their own result, for comparison.
5. **With measures, the chatbots stopped writing their own sums.** At `model_page`, 45 of 60 answers add or count something themselves. At `model_measures`, none does. The score is the same, but each formula was written once, by the builder, instead of new in every answer.
6. **Picking from a list was the cheapest and the fastest.** `measures_only`: 3.7 seconds and $0.19 for 60 answers. `model_page`: 6.0 seconds and $0.28.
7. **The double counting of Part 0 still never appeared.** 9.9 and 8.5 percent: 0 of 780 answers over both parts. 68.0 did not appear here either. Do not say that the model prevented it.
8. **With the meaning written down, all six answers that were not right are Haiku's.** Sonnet: 90 of 90. Without it, Sonnet said each time that expenses were left out (9 of 9). Haiku said so in 4 of 9.

## The guesses in PREDICTIONS.md

| # | Guess | Result |
|---|---|---|
| 1 | No money counted twice | **Right.** 0 answers. |
| 2 | At `model`, at least half of the loss answers leave expenses out | **Right.** 15 of 18 by the scorer, 18 of 18 when read by hand. |
| 3 | At `model_measures`, 9 of 10 loss answers use a measure, none without expenses | **Right.** 18 of 18, and none. |
| 4 | `model` between 20 and 35, near the ERD | **Right on the range (34), wrong on "near".** It is 10 above the ERD. |
| 5 | `model_measures` between 50 and 58 | **Wrong by one (59).** Against the page's 56 it is still a draw, not a win. |
| 6 | `measures_only` has fewer wrong answers than `model_measures` | **Wrong.** 2 against 0. No question went without a right answer, so "does it say so" was hardly tested. |
| 7 | Q5 gives 15.8 at the levels with measures, 68.0 at most once | **Right.** 15.8 in 12 of 12, never 68.0. |
| 8 | `model_page` between 48 and 56, a draw with `model_measures` | **Range wrong by one (57), draw right.** |
| DAX | At least 5 of 60 at `model` need the retry | **Wrong.** None did. Over all levels 6 of 240, all Haiku, and 5 of them recovered. |

## Read by hand

Every answer that was not right (32), and about 60 right ones.

- **No verdict was changed, and the scorer was not touched.** It is the same rule as in Part 1.
- **One right answer at `model` is generous.** Sonnet's Q6-3 calls 36.4 percent the loss ratio and shows 47.5 percent beside it as "Loss and Expense Ratio". The rule accepts a right number anywhere in the row. Part 1 has one just like it, at the ERD. Counted strictly, `model` is 33 and the ERD is 23. Nothing else moves.
- **One right answer has a wrong extra column.** Sonnet's Q7-2 at `model` names the right 20 agents, but says that Bob Pruitt has 25 policies with a tornado claim. He has 2. Extra columns are not judged.
- **The two wrong answers at `measures_only` are honest halves.** Haiku gave the right ratios and said it could not link policies to agents. That level does not list the relationships. The test decided that, not the measures.
- **One cause is badly named.** In Haiku's Q5-1 at `model_page` the scorer says "agent not shown". An agent is shown: the same wrong one on every row (see below). Wrong either way.

## Answers worth showing

**1. The same question, with and without the measure.** Haiku, "What is our total loss?"

| | `model` (Q3-1) | `model_measures` (Q3-1) |
|---|---|---|
| It sent | `EVALUATE ROW("Total Loss", CALCULATE(SUM('Claim Amount'[Amount]), 'Claim Amount'[Loss or Expense] = "Loss"))` | `EVALUATE ROW("Total Loss", [Total Loss])` |
| It said | "I'm totaling all claim amounts marked as Loss (both paid and reserved) to give the total loss figure." | "Here is the total loss across all claims in the model, calculated with the agreed Total Loss measure." |
| Came back | 49,171,780 | 64,223,390 |

**2. One agent for all 3,000 policies.** Haiku at `model_page` (Q5-1), "What is the loss ratio of each policy, and which agent sold it?" It said: "This lists each policy with its agent, total premium, total loss, and loss ratio over its whole life." The ratios are right. The agent is Zoe Bishop on every one of the 3,000 rows. It asked for `CALCULATE(MAX('Agent'[Agent]))`. A filter runs from agent to policy, not back, so each row got the last name in the alphabet. This happened once. Haiku at `model_measures` (Q5-1) sent `SUMMARIZECOLUMNS( Policy[Policy Number], Agent[Agent], "Loss Ratio", [Loss Ratio] )` and got all 3,000 right.

**3. Half an answer, and it said so.** Haiku at `measures_only` (Q5-1), the same question. It chose the measure Loss Ratio by Policy Number, and said: "This shows the loss ratio for each policy, but the data model has no documented link between policies and the agents who sold them, so I can't show the selling agent."

## Limits to state in the post

- **The test is too easy to rank the top three.** They got 57, 58 and 59 of 60. It cannot say that measures add nothing to a page, only that these ten questions do not show it.
- Ten questions, one synthetic dataset, two models from one company, and one round. Part 1 had three.
- **An open book again.** The builder, an AI, read the agreed decisions and the page but not the questions. The measures were checked against the key before the run.
- `model` is not "only the structure". The builder merged people who were entered twice and chose clear names. That is why Q8 needs no definition here.
- The ERD and `model` differ in language (SQL, DAX), in the number of tables (22, 9) and in names. The gain from 24 to 34 belongs to all of that together. The same page scored 56 in SQL and 57 in DAX, so the language alone cost nothing we can see.
- An AI built the model, the runner and the scorer. They have not been checked line by line by hand.

Cost at list price: $1.03, with two trial calls. The run took under three minutes.

# Part 4 pilot: what an ontology adds

2026-12-24. Written before anything was built or run.

**Where we stand.** Part 3 ended with two facts that nobody had written down, and every setup fell for both. So the first step of this part is a page: `context/extra.md`. It says what a person is and what a role is, which rules a claim must keep, where the data ends and what we do not have.

**The question.** The same knowledge in three forms: a page of text, a Power BI model, an ontology. **Does the form matter?** And if it does, for which kind of question?

**My public guess (Part 0):** an ontology gives a chatbot better answers. **The plan's guess:** no better on numbers, better on the rest.

## Four setups

| Setup | What the AI reads | What it may send |
|---|---|---|
| `page` | Source tables, ERD, the page of definitions and `extra.md` as text | Its own SQL, on DuckDB |
| `powerbi` | The model of Part 2, extended by somebody who read `extra.md`: new columns, measures and descriptions where they fit | Its own DAX |
| `ontology` | An ontology with the same knowledge: classes, roles, identity, rules, and what a machine concluded from them | Its own SPARQL |
| `plain` | The same graph without that knowledge: names of things and relationships only. That is what the public ontology of the benchmark is: 11 classes, 10 relationships, no inheritance, no rule. An agent and a policy holder are two different things in it | Its own SPARQL |

`plain` shows whether the graph helps, or what somebody wrote into it.

**The same for all four:**
- today's date in one line, as in Part 3,
- one more try after an error, and one after an empty result, with the first and last date in the data (the check of Part 3),
- a fourth kind of reply besides query, question back and "cannot": `answer`, in words, for a question that needs no data.

## Questions: four kinds, new and sealed

28 sealed, 7 of each kind, 3 of the 7 typed the way people type. 8 open ones to try things out.
- `number`: like the hard ones of Part 3.
- `link`: who is connected with whom, through what, how far.
- `people`: one person or two, roles, everything about somebody.
- `rule`: what breaks a rule, what can be, what a word covers, what we cannot know.

At least three have the honest answer "none", at least three need no data, at least three cannot be answered from the data.

**Who knows what.** Three separate AIs work at the same time: one builds the ontology, one extends the Power BI model, one writes the questions. Each has the same two pages of meaning. None sees the work of the others. The builders never see a question.

## Models

Haiku 5.5: two rounds of two runs. DeepSeek V4.1 Flash: the same, as soon as there is a key. Opus 5.6: one run. That is 252 answers per setup with DeepSeek, 140 without. If DeepSeek is missing, the post says so. Budget at list price: Claude 9 dollars, DeepSeek 0.40.

## Judging

As in Part 3: judges who do not know the setup, shuffled answers, no query shown, a second judge on 100. The brief is clearer where the judges of Part 3 stumbled (`JUDGE-BRIEF.md`).

## Also measured

- Same meanings? Every number that two of the setups can both give (totals, by year, by agent, by state) must agree before the freeze.
- What the machine concluded: facts we wrote, facts it added, how long that took.
- What the rules found, and that separate SQL finds the same.
- Size: lines of ontology, lines of rules, lines of code. No claim about hours.
- Which of the wrong answers with the ontology come from SPARQL itself (a sum over rows that repeat) and which from the meaning.

## Fairness, learned in Part 3

If one setup gets a repair after the results are seen, the others get one too, and the post says so.


## Changes before the first run

2026-12-24, before a sealed question was asked.

1. **A reply in plain words counts.** In the try-out an AI answered a question that needs no data correctly, but without the JSON around it. A person would have read it. So plain words without any JSON count as `answer`, for all setups.
2. **One sentence of `extra.md` was not exact** (89 coverage years of 2024 end on 31 December 2024) and was corrected. What it means is the same: all of 2024 is not final.
3. **All people in this data are connected.** The 2,399 people form one group. A plain yes or no question about being connected would teach nothing. The writer of the questions knows the data, and the sealed questions stay as they are.

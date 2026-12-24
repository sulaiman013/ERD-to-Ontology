# Part 4: the results

2026-12-24. 28 sealed questions, three AI models (DeepSeek V4.1 Flash and Haiku 5.5: two rounds of two runs, Opus 5.6: one run), five setups, **252 answers per setup, 1,260 in all.** Numbers: `final.md`, `final.csv`. The first count, before DeepSeek, is in `RESULTS-without-deepseek.md`.

## In five lines

1. **The same knowledge in different forms gives the same result.** Fine answers of 252: page of text with own SQL 189 (75%), Power BI model 185 (73%), ontology 180 (71%). A draw by the line set beforehand (5 percent of the answers, so 12).
2. **A graph without meaning is worth little:** 90 (36%), and 44 percent of its answers mislead. The public ontology of the benchmark is such a graph: 11 classes, 10 relationships, no sentence, no rule.
3. **The sentences do nearly all of the work.** The same plain graph with two pages of text beside it: 168 (67%). The full ontology: 180 (71%). Also a draw. So the meaning brings 31 points. What is formal about the ontology brings about 5 more, and that can be chance.
4. **My public guess does not hold here:** an ontology did not give the chatbot better answers.
5. **The strong model does not care about the form.** Opus: 27, 26, 27 and 26 of 28 with the meaning, 15 without it.

## Fine answers

| | Page + own SQL | Power BI | Ontology | Plain graph | Plain graph + page |
|---|---|---|---|---|---|
| Numbers, 63 | 41 | **52** | 44 | 9 | 39 |
| Links between people, 63 | **48** | 37 | 38 | 32 | 32 |
| People: roles, one or two, 63 | 43 | 35 | **45** | 22 | 36 |
| Rules, words, what we cannot know, 63 | 57 | **61** | 53 | 27 | **61** |
| **All, 252** | **189 (75%)** | **185 (73%)** | **180 (71%)** | **90 (36%)** | **168 (67%)** |
| Misleading | 45 (18%) | 37 (15%) | 36 (14%) | 110 (44%) | 43 (17%) |
| Fine, if "right but not finished" counts too | 194 | 195 | 203 | 107 | 190 |
| DeepSeek, 112 | 82 | 85 | 81 | 43 | 78 |
| Haiku, 112 | 80 | 74 | 72 | 32 | 64 |
| Opus, 28 | 27 | 26 | 27 | 15 | 26 |

**Each form has its own strength:** Power BI for numbers, own SQL for links, the ontology for people. 63 answers are 7 questions, so read these as hints.

## What the ontology was good at

- **People.** One person has one address with both roles, and keeps both old numbers. "Which people were entered twice in our records?": ontology 8 of 9, page 9 of 9, **Power BI 0 of 9.** The model had merged the four people and forgotten that they ever were two records. That is a loss of knowledge, not a fault of the AI.
- **Checks with a reason.** Three rules found 13 claims, 12 outside their coverage year and 1 with the wrong insured object, each with a message in plain words. Separate SQL finds the same 13. The rules find nothing that SQL cannot find. They stand in one place, next to the meaning.
- It misled least often, 14 percent, but Power BI is level (15).

## What it was not good at

- **Lines of sales,** where a graph should shine: level with Power BI, behind own SQL. A path query says that there is a line, not who is on it. "What is the shortest line that connects them, and who is on it?": own SQL 7 of 9, ontology 2 of 9, Power BI 1 of 9.
- Power BI could not follow a line of unknown length at all. Its builder worked the lines out beforehand, into a table with 3,549 rows.
- **Unfinished answers:** 23 of its 72 misses were right but not finished, for example numbers instead of names.

## What the machine really concluded

177,944 facts from the database. **79,295 more were concluded by a reasoner** from the sentences: whoever sold a policy is an agent, who stands behind whom, a hurricane is a storm and a storm is weather. **9,980 came from four rules that were written by hand:**
- **the own policy** (2 of them, a person who sold a policy to themselves: the most interesting find in the data). The simple and fast part of OWL cannot say "both ends are the same person",
- a policy without claims: a missing fact is unknown there, not false,
- the calendar year of a coverage year,
- the same person: it can be said, but of two open source reasoners one skipped it and the other got it wrong. `owlrl` 7.6.2 forgets the last item of a key and merges two people with different birth dates (`evidence/birth-date.py`).

Also shown (last line of `evidence/two_small_checks.py`): Oxigraph 0.5.14 counts two equal amounts once when a path joins two whole ways with `|` (150 instead of 250). Our engine refuses such a path.

**Everybody is connected.** All 2,399 people in the data form one group. "Are these two connected?" is always yes. A graph makes it easy to ask questions that say nothing.

## The check from Part 3 has a price

All five setups had it: an empty result goes back to the AI once. "Empty" meant no rows at all, or **one column without a single value.** The second half of that rule is too strict. It fired on a middle name that nobody has, or on an address line that is always blank, although the rest of the rows was filled.

- 300 of 1,260 answers were sent back. In 98 of them the first result had rows, and only a column was blank. 35 of these 98 ended fine.
- We did not judge the first results, so we cannot say how many of the other 63 the check spoiled. The recording `chat-twice` shows one: four right people, a blank column, sent back, and in the end an empty table.
- **Better advice than in Part 3:** send it back when no rows came, or when the number that was asked for is blank. Not because of any blank column. (Not tested.)

## The guesses

| # | Guess | What happened | |
|---|---|---|---|
| Public guess | An ontology gives better answers than the others | 180 against 189 and 185 | wrong |
| 1 | The three forms are a draw | 9 of 252 between best and worst | right |
| 2 | Numbers: behind Power BI | 44 against 52 | right |
| 3 | Links: ahead of Power BI | 38 against 37 | wrong |
| 4 | Links: own SQL keeps up with the ontology | 48 against 38 | right |
| 5 | People: a draw | 43, 35 and 45 | wrong |
| 6 | Rules: the ontology is ahead | 53 against 57 and 61 | wrong |
| 7 | The plain graph stays under half | 36 percent | right |
| 8 | Money counted twice in 3 percent of its number answers | none | wrong |
| 9 | The page misleads the most of the three | 45, 37 and 36 | right |
| 10 | The ontology costs more than Power BI for every model | cheaper with Haiku, level with DeepSeek, dearer with Opus | wrong |
| 11 | Opus cares least about the form | level with DeepSeek (4 percent), Haiku 7 | right by the letter |
| 12 | The rules find the same claims as SQL | 13 and 13 | right |
| X1 | With the page the plain graph reaches 60 percent | 67 | right |
| X2 | It stays behind the ontology by more than a draw | 12 of 252, just inside a draw | wrong |
| X3 | What the ontology has over it are people and rules | people 45 to 36, but rules 53 to 61 | wrong |

Of the 15 guesses on paper 8 were right and 7 wrong. The public one was wrong.

## Judging

Judges did not know the setup, and answers of all setups were mixed. In three batches: 560, 140 and 560 new answers. A second judge agreed on 92 of 100, 59 of 60 and 113 of 120. Old answers judged again: 79 of 80 and 116 of 120 the same. One correction by hand: `extra-run/tally_all.py` (P3 in Power BI, misleading to useless, fine answers unchanged).

## What to be careful with

- One tidy database, 28 questions, one builder for each form, all of them AIs. Ontologies are praised for joining many untidy sources and for sharing meaning between companies. **This test shows nothing about that.**
- The fifth setup (plain graph + page) was added after the first count. It is two files that existed already, read together.
- `extra.md` was written by somebody who knew what had gone wrong in Part 3.
- An empty table counts as misleading when an answer exists. Nobody handled the one typo in a name well ("harold yeats").
- One DeepSeek answer with Power BI (P5) shows error texts of our own engine in 74 cells. That is our fault, not DeepSeek's. It changes no finding.
- DeepSeek cost $0.71 for 560 answers, Claude $8.04 at list price for 700. My limit for DeepSeek was raised from 0.40 to 0.90 dollars during the run. It had stopped nothing.
- Earlier work points both ways, 100 against 57 percent for an ontology in one study without a vendor, on tables that a program had made.

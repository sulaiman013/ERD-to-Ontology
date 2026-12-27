# The 100 questions on Microsoft Fabric

**The question of the whole test**: What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

2026-12-27, written by the builder before anything was asked that counts. Rules for all platforms: `../FOUR-PLATFORMS.md`. How it is counted, when a step is proven and who judges: `../part-7/TEST-DESIGN.md`, round 3b. All of that holds here without a change. This page says what is built on Fabric and what is special here.

## The pieces, in the order in which one builds them

| | Setup | What the chatbot gets | What somebody had to do for it |
|---|---|---|---|
| 1 | `raw` | the names of 22 tables as they came, and their columns | load the files |
| 2 | `clean` | the names of 9 tidied tables, and one sentence: the reporting date was never recorded | right types, double records linked, codes turned into words |
| 3 | `star` | the names of 10 tables and how they connect | design the star schema |
| 4 | `star_described` | the same, with a sentence or two for every table and column | write 80 descriptions |
| 5 | `layer` | a list of agreed numbers. It asks for a number by name, a program writes the query | agree on each number and write it down once |
| 6 | `raw_ontology` | 1, and the ontology: things, how they hang together, rules, and what we do not have. It can search and open entries | write 40 pages, and give each statement its place in the ontology |
| 7 | `star_ontology` | 4, and the same ontology | 4 and the ontology |
| 8 | `layer_ontology` | 5, and the same ontology | 5 and the ontology |
| 9 | `layer_text` | 5, and all 40 pages pasted in, nothing to search | 5 and the pages |
| 10 | `view_from` | what Fabric brings along: the agreed numbers as a semantic model of Power BI | a program makes it from the list of 5 |
| 11 | `view_from_extras` | 10, with other names for the same thing and a percent format | the same program |
| 12 | `view_from_ontology` | 11, and the same ontology | 11 and the ontology |

Two AIs: DeepSeek V4.1 Flash 1214, asked three times, and Opus 5.6, asked once. 100 x 12 x 4 = **4,800 answers**. At most eight steps, one more try after an error, one check after an empty result.

## What is the same as on Snowflake, and how that is checked

`python runner/runner.py --check` compares and stops if one differs:
- 19 files letter for letter: data, layer, pages, descriptions, the brief of the judges, the programs for judging and counting
- the loop, the day, the eight steps, both AIs and their effort, the names and the order of the setups
- the prompts of `layer` and `layer_text` letter for letter, those of the other seven of the first nine except "T-SQL" for "Snowflake SQL"

Besides that, `data/test_star.py`: all 503,824 cells of the raw tables against the files, all 186,425 of the tidied tables and all 262,925 of the star against Part 7.

## What differs, and why

| | Snowflake, Databricks | Fabric | Why |
|---|---|---|---|
| Language on the tables | their SQL | T-SQL, capitals count in names | the product. Setups 1 to 4, 6 and 7 |
| Schema left out | works by itself | our guard writes it in front | T-SQL has no "use schema" |
| SQL of my layer | runs as it is | a fixed program turns it into T-SQL (`layer/tsql.py`) | the layer itself may not change |
| Model of the platform | asked in SQL | **asked in DAX** | the product. The step keeps its name `sql`, because the loop is the same everywhere, but the prompt says "one DAX query" |
| How many models | one view, three views | one model with 13 tables | a Power BI model can start at three fact tables |
| Cover limit in 10 to 12 | goes by the year, wrong on a day in the middle of a year | **as `metrics.yml` says it, right on every day** | DAX can say the rule. The others could not |
| Hidden columns | the tables behind a view cannot be reached | our guard refuses them when they are named | in DAX they could be used, and then the agreed numbers would not be the only way |
| Ontology | 40 pages: ours in tables on Snowflake, their product on Databricks | **Fabric's own: 10 things, 39 properties, 10 relationships, 27 rules.** Every sentence of the 40 pages is in it, word for word, and 13 percent new text that such an ontology needs (short definitions, how many on each side) | the product, and his decision |
| What a search shows | up to ten entries, three pages at most | up to ten of 45 entries, always the same for the same words | Fabric has no search without its AI, so the search is ours, by the rule of Snowflake |
| Where an entry comes from | live | the words that Fabric gave back before the freeze (`ontology/live.json`, with a hash) | they cannot change during the run, and nothing is billed for them |
| Extras | more on Snowflake | synonyms and one format | the rest is a preview and made for Copilot |
| Empty text | is something else than nothing | looks like nothing | the T-SQL service answers in CSV. No text in our data is empty |
| Queries at the same time | 8, 4 | 4 | one node, and nobody says how many questions the preview service allows |

**The exact cover limit is an advantage of Fabric's model** in questions about cover on a day. It is not a favour: every number is translated as it stands in the file. It has to be said when setups 10 to 12 are compared between platforms.

**Nothing was added because of a known weak point.** The help text says nothing about policies without claims or about the loss ratio by catastrophe. What the file forbids stands in the description of the number ("Not by claim details"), as on the other platforms, and Power BI does not stop it.

**The ontology step is not a contest of products.** Another result can come from the other form (things and rules, not pages), from the 13 percent of new text, or from chance. `layer_text` gets the 40 pages as everywhere, letter for letter, without the new text. So `layer_ontology` against `layer_text` compares a little more than searching against pasting here.

**No name of a table, a column or a join reaches the chatbot from the ontology,** on any ground. `runner.py --check` looks for them in every entry. Without a layer the field names of the layer are taken out too (`ontology/plain.py`, the same everywhere).

A cold reader who saw only the 45 entries could draw the company from them and found no name of a table. Most of what he found unclear stands in the 40 pages, which stay the same on every platform. One heading was changed.

## Kept results

A query that was asked before is not sent again, as on every platform. Fabric also keeps results of T-SQL by itself (result set caching, on by default). The data does not change, so that changes nothing but the time.

## Who judges

As on Databricks: judge A (Opus 5.6, the main count) isolated from the first verdict on, judge B (DeepSeek), program C (no AI). The 92 anchors of Snowflake go into the packets of judge A (`runner/anchors.py`).

## What will be looked at apart, written down before the first answer

1. **Known and unseen questions,** as everywhere. A sentence needs the same direction in both.
2. **The questions of the kind "limit"** (what the data cannot say, where it ends) against all the others. The ontology and the descriptions speak of limits, the raw tables do not, so a step can come from these questions alone. If it does, it is said.
3. **Clear** is a step only by the rule of all platforms: more than five points, the range of judge A free of zero, strict and mild, judge B in the same direction, known and unseen in the same direction. Five points or less is a draw. Everything between is "points that way, not proven".
4. **Setups 10 to 12 with questions about cover on a day** are named one by one if they decide anything, because Fabric's model is right there and the others are not.
5. **Failed queries** are counted for each setup: T-SQL and DAX are other languages than on the other platforms.

## A round of its own after the twelve: one more sentence

"It reaches further than the data: the last events and claims are from the end of December 2024."

| New | Is | Where the sentence stands |
|---|---|---|
| `star_note` | `star` | under the table dim_date, as on Snowflake |
| `layer_note` | `layer` | at the end of the note on the calendar in the help text, as on Snowflake |
| `view_note` | `view_from` | in the description of the table coverage_calendar, once and word for word, in a model of its own (`acme_model_note`) |

The third model is there from the start, because nothing in Fabric learns from our queries. So everything is frozen once.

## What the builder knew

- The questions, runs, verdicts, results, drafts and the public repository were never opened. For trying out only the 8 open questions of Part 8 were used (124 answers).
- A text that came with the task held **one result of Databricks**: how many good answers DeepSeek gave in three setups around the ontology. It could not be unseen. At that moment nothing was built here.
- When the folder of Databricks was listed, names of files of its judges were shown (numbers of questions, nothing else).
- The task named the weak points of the other platforms, and `../FOUR-PLATFORMS.md` says that 29 keys speak of the end of the data. Nothing was changed because of either.

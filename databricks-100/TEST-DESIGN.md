# The 100 questions on Databricks

**The question of the whole test**: What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

2026-12-27, written by the builder before anything was asked that counts. Rules for all platforms: `../FOUR-PLATFORMS.md`. How it is counted, when a step is proven, both bets and who judges: `../part-7/TEST-DESIGN.md`, round 3b. All of that holds here without a change. This page says what is built on Databricks and what is special here.

## The pieces, in the order in which one builds them

One made-up insurer, one chatbot, the same 100 questions. Only what the chatbot gets changes.

| | Setup | What the chatbot gets | What somebody had to do for it |
|---|---|---|---|
| 1 | `raw` | the names of 22 tables as they came, and their columns | load the files |
| 2 | `clean` | the names of 9 tidied tables, and one sentence: the reporting date was never recorded | right types, double records linked, codes turned into words |
| 3 | `star` | the names of 10 tables ordered by "what is counted" and "what one splits by", and how they connect | design the star schema |
| 4 | `star_described` | the same, with a sentence or two for every table and column | write 80 descriptions |
| 5 | `layer` | a list of agreed numbers such as "loss ratio". It asks for a number by name, a program writes the query | agree on each number and write it down once |
| 6 | `raw_ontology` | 1, and pages about words, rules and what we do not have. It can search and open them | write 40 pages |
| 7 | `star_ontology` | 4, and the same pages | 4 and the pages |
| 8 | `layer_ontology` | 5, and the same pages | 5 and the pages |
| 9 | `layer_text` | 5, and all 40 pages pasted in, nothing to search | 5 and the pages |
| 10 | `view_from` | what Databricks brings along: the agreed numbers as metric views | a program makes them from the list of 5 |
| 11 | `view_from_extras` | 10, with other names for the same thing, display names and a percent sign | the same program |
| 12 | `view_from_ontology` | 11, and the pages | 11 and the pages |

- **A step is the difference between two rows,** for example cleaning is 2 against 1. The ontology is measured on four grounds: 6 against 1, 7 against 4, 8 against 5, 12 against 11.
- **Two AIs:** DeepSeek V4.1 Flash 1214, asked three times, and Opus 5.6, asked once. 100 x 12 x 4 = **4,800 answers**.
- In every row: at most eight steps, one more try after an error, one check after an empty result. It may ask back, and it may say "we do not have that".

## What is the same as on Snowflake, and how that is checked

`python runner/runner.py --check` compares and stops if one differs:
- 19 files letter for letter: data, layer, pages, descriptions, the program that takes field names out, the brief of the judges and all programs for judging and counting
- the loop, the day, the eight steps, both AIs and their effort, the names and the order of the setups
- the prompts of `layer` and `layer_text` letter for letter, those of the other seven of the first nine except the word Databricks for Snowflake

Besides that:
- all 186,425 cells of the tidied tables and all 262,925 of the star (`data/test_star.py`)
- all 40 pages as they are read in the four setups that search and open them, letter for letter, live (`ontology/test_pages.py`)

## What differs, and why

| | Snowflake | Databricks | Why |
|---|---|---|---|
| Ontology | ours, in tables | their product, Unity Ontology | Snowflake's own is a preview and not switched on |
| What a search shows | up to ten names, always the same for the same words | three pages at most, sometimes none, and not always the same | the product. It is written down for every search |
| An opened page | description, text, formula, connected pages | the text. The description stands in the search | the product. The prompt still says "how they are connected", because prompts stay the same |
| Model of the platform | one semantic view | three metric views | a detail of a claim cannot stand in a view of coverage years, see `DATABRICKS-FACTS.md` |
| Extras | other names, sample values, instructions, example queries | other names (ten at most), display names, one percent sign | the rest belongs to Databricks' own AI |
| Help text in 10 to 12 | for one view, `AGG` | the same text for three views, `MEASURE`, no direct joins | the product |
| Queries at the same time | 8 | 4 | one small warehouse |

**So the ontology step is not a contest of products,** and a different result there can come from three pages instead of ten.

## Pages without field names

In `raw_ontology` and `star_ontology` there is no layer, so the field names of the layer would send the chatbot looking for things that do not exist. **Our program takes them out when a page is opened, not Databricks** (`ontology/plain.py`, the same on every platform). 36 of the 40 pages change. All setups search the same 40 pages. A second set was not possible: a search in Unity Ontology cannot be limited to one set.

## Kept results and learned knowledge

- A query or a search that was asked before is not sent again. That is the same on every platform.
- Unity Ontology can learn from the queries of this very test. Such snippets are not shown to the chatbot. Each one is written down in `runner/learned/`, and the number is reported.
- Its search is not steady: the same words can bring other pages one minute later, although no page has changed. For 49 everyday phrases the right page was there 34 to 39 times, depending on the moment. So a part of every ontology step here is luck of the search. On Snowflake the same words always bring the same. **How much that could have cost is measured on the side:** all different searches of the run are asked again five times at another hour, without any AI (`ontology/search_cost.py`). The page the answer needed is the page that the good answers to a question opened most often, at least twice. A tryout, not for print: on the 49 searches with open questions, only 15 brought the same list all five times, but the page that a chatbot had opened was missing in only 4 of 30 cases at least once, and in none every time.

## Who judges

As on Snowflake: judge A (Opus 5.6, the main count), judge B (DeepSeek), program C (no AI). **One thing is better here:** judge A gets nothing but the brief, the key and the replies from the first verdict on (`judging/judge_clean.py`). On Snowflake the judges could also read notes of the project, and a sample of 480 answers showed that it made no difference that matters.

If money or quota runs short, the order is: the answers, judge A, the round with one more sentence, judge B. A check that is missing is named.

## Are the judges here as strict?

92 judged answers from Snowflake, one for a question, go into the packets of judge A without a word (`runner/anchors.py`). At least 90 percent have to get the same "good or not good", otherwise the same setup may not be compared between the two platforms, only the steps inside each one.

## A round of its own after the twelve: one more sentence

Written on 2026-12-27, before anything of the twelve was asked here. The reasons and the rules stand in `../part-7/TEST-DESIGN.md`, round 4: on Snowflake it turned out that the described star says where the data ends, and the layer, the plain star and the view do not. **The twelve stay as they are, and the numbers of this round never go into their table.**

Three setups get the one sentence from the description of the calendar table: "It reaches further than the data: the last events and claims are from the end of December 2024."

| New | Is | Where the sentence stands on Databricks |
|---|---|---|
| `star_note` | `star` | under the table dim_date, as on Snowflake |
| `layer_note` | `layer` | at the end of the note on the calendar in the help text, as on Snowflake |
| `view_note` | `view_from` | at the end of the comment of `coverage_year_month`, in views of their own (`acme_view_note`) |

**`view_note` differs from Snowflake in two things:**
- **One word.** On Snowflake the sentence stands in the comment of the calendar and begins with "It". In a metric view the calendar is a join, and a join cannot carry a comment (tried: refused). So it stands in the comment of a detail that comes from the calendar. There "It" would mean the month, so it says **"The calendar** reaches further than the data: ...". That is the only word that differs.
- **Three times instead of once.** Each of the three metric views has a calendar of its own, so the chatbot reads the sentence three times.

The three views are made only after the twelve have been asked (`python views/make_view.py --note`), so that Unity Ontology cannot learn from them before.

## What the builder knew

The 100 questions were never opened. But the results of Part 7 quote a few of its questions, and the task named the weak points of Snowflake's view. The builder knew these when he made the metric views. The decision for three views comes from the documentation. Nothing was added to the help text about policies without claims, the cover on a day or the catastrophe.

## Bets

- **My two,** both as on Snowflake: "my bet is the ontology", and "Cheap AI, best data work" against the expensive AI on raw data.
- **Guess of the builder:** the metric views come closer to the described star than Snowflake's view did, because policies without claims stay in them. DeepSeek picks the wrong one of the three now and then. The extras add less than on Snowflake. The ontology adds less than on Snowflake for DeepSeek, because one page in five that it opened there stood at place four or later.

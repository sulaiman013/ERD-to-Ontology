# Part 7 pilot: which pieces help a chatbot in Snowflake, and what do you still write yourself?

2026-12-27. Written by the builder of the setups, who has not seen the new questions, before anything was asked.

**The question:** the same test as on Databricks, plus what Snowflake brings along by itself and how much that helps. The ontology has to be a step of its own. Snowflake's own AI is not used: the chatbot runs on the same two models on every platform.

So one chatbot of ours answers in every setup, with the same two models. Only the piece under test changes, never the AI.

## Nine setups, one star

| | Setup | What the AI knows | What it can use |
|---|---|---|---|
| 1 | `raw` | names of the 22 raw tables and their columns | its own Snowflake SQL |
| 2 | `star` | names of tables, columns and keys of the star | its own SQL |
| 3 | `star_described` | the same, plus the comments that stand in Snowflake | its own SQL |
| 4 | `layer` | our semantic layer in code (`layer/metrics.yml`) | requests to the layer |
| 5 | `layer_ontology` | the same as 4 | the layer, plus my ontology: search and open |
| 6 | `layer_text` | the same as 4, plus the 40 pages as text | the layer |
| 7 | `view` | a semantic view in Snowflake, made by program from the same `metrics.yml` | SQL on that view only |
| 8 | `view_extras` | the same view with what Snowflake offers on top without AI: synonyms, sample values, instructions, verified queries | SQL on that view only |
| 9 | `view_ontology` | the same as 8 | the view, plus my ontology: search and open |

- **For 7 to 9 the AI reads the definition that Snowflake gives back** (`GET_DDL`), word for word, and nothing we retold.
- **Here the definition is enforced:** the AI can only ask through the view, and Snowflake works out the numbers.
- **Same for all nine:** today's date, up to eight steps, one more try after an error, one check after an empty result, the freedom to ask back, to answer in words, or to say "cannot". The loop is the one of Part 6.

## The ontology is ours, in Snowflake tables

Snowflake's Business Ontology is a preview ([documentation](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology)) and is not switched on in this account: `CREATE ONTOLOGY DOMAIN` is a syntax error, its functions answer "Unsupported feature" (tested 2026-12-27, `ontology/check_native.py` tests it again).

So we built one: the 40 pages of Part 6 as entries in a table (domain, name, kind, definition, synonyms, formula, status) and their relationships in a second one, with the fields and the relationship types of the Business Ontology, so that it could be moved over later. The chatbot gets **search** (a few names with short descriptions) and **open** (the whole entry and its neighbours). Both run as SQL in Snowflake, without AI.

It is called "my ontology, in Snowflake tables", never "Snowflake's ontology". No result here says anything about Snowflake's product.

The relationships add no new knowledge: each one is backed by a sentence of a page.

## Repaired since Part 6, for every setup alike

1. **The cover limit.** The layer of Part 6 added it up over the renewals: 388.4 million for New Orleans, where 46.2 is right. Repaired in two ways, because the two tools can say different things:
   - **Our layer** shows for each group what still held on the last first day in it. That is right for a whole city, for one year, and for any single day.
   - **Snowflake's view** can only say `NON ADDITIVE BY (coverage_year)`: keep the last year. That gives 46.2 for New Orleans too. But with a day in the middle of a year it drops every policy that started the year before: 322.2 million on 30 June 2022, where 663.6 is right. The comment of the number says how to ask for one day. With the start date instead of the year the view gives 3.6 million for New Orleans.
   - One sentence of the page "Cover limit" described the old fault and was changed in all setups that use the pages.
   - All these numbers come from plain queries, without AI. Setups 1 to 3 have no such number, so there is nothing to repair. The repair belongs to setup 7, not to the extras.
2. **The reporting date.** Empty in all 2,397 claims, dropped by cleaning in Part 6, and then the chatbot gave the opening date instead. It is back as `reported_date` from the star upwards, with the same sentence in 2 to 9.

## Questions, models, answers

- 36 new questions, written by a separate AI and sealed. 14 of them ask for something we do not have or must not add up (6 in Part 6; the post says so). The open questions are for trying out. Before the freeze their author replaced six sealed questions that were too close to older ones.
- DeepSeek V4.1 Flash 1214 through OpenRouter: 9 setups, 3 runs, **972 answers**.
- Claude Opus 5.6 through his plan (`claude -p`): 9 setups, 1 run, **324 answers**.
- **1,296 answers.** Cut: the second Opus run. In Part 6 Opus had 97 to 100 percent from the star upwards, so one run in all nine setups tells more than two runs in five.

## Judging

As in Part 6 (`runner/JUDGE-BRIEF.md`): fresh AIs as judges, codes instead of setups and models, no SQL shown. Good, fair, useless or misleading. A second judge on 150 answers. The builder neither opens the sealed questions nor judges.

## What counts as a result

- Main measure: share of good answers per setup, with the misleading ones always next to it.
- **Five points or less is a draw.** For a larger gap we draw the 36 questions again 10,000 times. If the 95 percent range includes zero, we write "points that way, not proven".
- **The single steps:** 2 against 1, 3 against 2, 4 against 3, 5 against 4, 7 against 3, 8 against 7, 9 against 8. Next to them: 7 against 4 (Snowflake's view or our own layer).
- **Whose bet wins:** the single step that adds the most good answers for DeepSeek, compared with the same setup without it. The ontology has two chances in this ranking, 5 against 4 and 9 against 8, so both numbers are always shown. Misleading answers are ranked the same way and reported, they do not decide.
- **Pasted text (6 against 4) is not ranked.** It holds the same 40 pages, so it is the comparison for the ontology and not a competing piece. It stands right beside it. The same counting as in Part 6.
- Everything is kept, failed runs included. A change after the first sealed run is a new round and is named as such.

## What is fixed when

Before the freeze: data, comments, layer, views, ontology, prompts, both bets, models, runs. `runner.py --freeze` takes fingerprints of all files, of the sealed questions, and of the tables, views and ontology in Snowflake. After that nothing changes: the runner stops when a fingerprint differs.

## What would be unfair, and what we do about it

- **Extras written towards the questions.** Synonyms and instructions come from the 40 pages by program, verified queries from the examples in the layer's own help text. All of it was written before the builder could know a question, and he still does not.
- **The extras know less than the ontology.** Setup 8 has the words and a few rules, setup 9 all pages. That is the point of the step, and it is said.
- **Different hours.** Jobs are mixed, not run one setup after the other.
- **The 14 limit questions favour whoever has the pages.** So every kind of question is reported on its own.
- **Our own search instead of Snowflake's.** It is simple word matching. A better search could do better, and Part 6 showed that pasted text did just as well.

## Bets, frozen before the first sealed run

- **My bet** (2026-12-27 12:35, before the freeze): "my bet is the ontology"
- **Plan:** the star is again the largest step for DeepSeek. The ontology is the largest step after it. Snowflake's view and our own layer end within five points of each other. The extras add less than five points. Pasted text and ontology end within five points.

## Budget, with a stop

| What | Expected | Stop |
|---|---|---|
| Snowflake warehouse, everything together | 3 credits | 10 credits, then he is told |
| DeepSeek, tryout and sealed run | 1.10 dollars | 2.00 dollars |
| Opus 5.6 | from his plan, 324 answers | if the plan says stop, save and go on later |
| Snowflake AI | none | none |

# Round 2, written after round 1 was counted and before its own first question

2026-12-27. Everything above stands as it was frozen at 13:01 (`runner/round-1-frozen-files.zip`, `runner/FROZEN-round-1.json`). Round 1 is not changed and not replaced.

**Why:** in round 1 the chatbot had to ask the view with `SEMANTIC_VIEW(...)`. DeepSeek stumbled over it, and Snowflake [recommends the other form](https://docs.snowflake.com/en/user-guide/views-semantic/querying): the view after FROM, the numbers in `AGG(...)`. Without testing that form nothing fair can be said about semantic views.

**What changes, and nothing else**

| | Round 1 | Round 2 |
|---|---|---|
| 7 | `view` | `view_from` |
| 8 | `view_extras` | `view_from_extras` |
| 9 | `view_ontology` | `view_from_ontology` |

1. The part "How to ask" of the help text: the same example and the same lines, in the other form. What is said about names, `AGG`, `HAVING`, joins and window functions comes from Snowflake's page, not from the answers of round 1. One half line comes from our own plain queries: a result must not carry the name of its metric, or `HAVING` fails ("Aggregate functions cannot be nested").
2. The SQL of the three verified queries, in a view of its own (`insurance_extras_from`). The questions, synonyms, comments, rules and instructions are the same.

Not changed although round 1 showed the weakness: the view still leaves out policies without claims, still answers the split by catastrophe, and no word was added about either. Both were checked with plain queries and are the same in this form. Repairing them now would be learning from the answers.

**Same as in round 1:** questions, loop, data, view, ontology, models. DeepSeek 3 runs, Opus 1 run: 432 answers. The questions have been answered before, but no chatbot remembers anything, and nobody has built towards them.

**Judging:** three fresh judges. 60 answers of round 1 are mixed in without anybody being told, one for each question and the rest by chance. Their agreement with round 1 is reported. If it is below 85 percent on "good or not good", the two rounds are not put side by side.

**Counting:** the ranking for the bet stands as frozen for round 1. Next to it stands the same ranking with the view as asked in round 2. Both are also shown in the milder way, with "fair" counted as good, because round 1 showed that the order depends on it. A sentence holds only if it holds in both ways of counting.

**Guess of the plan:** fewer failed steps, five to ten points more for the view with DeepSeek, nothing for Opus. The view gets level with the described star and does not beat it.

# Round 3, the 100 questions that every platform gets

2026-12-27, written before it was asked. The rules for all platforms are in `../METHODOLOGY.md`, section 9.

- **Nothing in any setup changes.** Prompts, loop, data, layer, views, ontology and models are those of rounds 1 and 2. `runner.py --check` compares their fingerprints and stops if one differs.
- **Setups:** 1 to 6 of round 1, and 7 to 9 in the recommended form of round 2.
- **Answers:** 36 questions have theirs already (rounds 1 and 2). The other 64 are asked now: DeepSeek 3 runs, 1,728 answers, Opus 1 run, 576 answers. Together 3,600.
- **Judging starts from zero:** fresh judges for all 3,600, the old answers too, so that one kind of strictness holds for everything. Nobody is told which are old. A second judge on 200.
- **Counting:** strict and mild, 10,000 draws of the questions, by kind, and by the part a question was first written for (6, 7, 8). A step counts as proven only if it is above five points with a range without zero in both ways of counting, and points the same way in all three thirds.
- **Bet:** my bet stays "my bet is the ontology". The ranking is the one of round 1, with the view as in round 2. Pasted text is beside it and not ranked.
- **Guess of the plan:** the ontology on the layer stays between 4 and 8 points for DeepSeek. The descriptions and the star change places depending on the count. The view alone stays behind the described star, with extras and ontology it is level with the layer with ontology.
- **Budget:** DeepSeek 2.50 dollars more, Opus from the plan at a calm pace.

**Stopped on 2026-12-27 at about 14:12, after 43 new answers.** I wanted the 100 questions checked first against how people really ask at work. Nobody has read, judged or counted the 43. They are kept in `runner/runs-hundred-stopped-1/`, the freeze in `runner/FROZEN-round-3-stopped.json`. When the questions are final, round 3 is frozen again. An answer is used again only if its question, its history and the prompt of its setup are the same letter for letter.

## Round 3, second start

2026-12-27, written before the freeze. I approved the questions. The questions are `../questions-100/questions.json`; the runner stops if they differ from `APPROVED.json`. What stands above for round 3 stays, with these changes:

- **Questions:** 42 known (20 of Part 6, 18 of Part 7, 4 reworded) and 58 unseen (50 new, 8 of Part 8). The builder of the setups has not seen the 58, and has not opened the file. He has seen only counts of kinds, types, traits and origins.
- **Answers:** those to the 18 of Part 7 are used again, and those of the stopped run where nothing has changed. The others are asked. Together 3,600.
- **The split that matters:** known against unseen, instead of the three thirds. A step counts as proven only if it is above five points with a range without zero in both ways of counting over all 100, and points the same way for known and for unseen questions.
- **Judging:** fresh judges for all 3,600. A second judge on 200. Ten questions have a rubric in words, among them the "why" questions: two judges for each of their 360 answers, and a third one decides where the two differ.
- **Also counted:** by type and by trait, and five pairs that ask the same in other words: how often a chatbot does equally well on both.
- **Budget:** DeepSeek 3 dollars for this round.
- **Setups, bet and guesses:** unchanged.

# Round 3b, three setups that were missing

2026-12-27, written while the nine setups of round 3 were still being asked. **Nothing of round 3 had been read, judged or counted.**

**The question of the whole test**: What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

The goal, in my words: "our general goal is to compare how each data engineering aspects help with AI agent chatbot, like impact of data only vs cleaned data vs data model vs coded semantic layer vs ontology vs mixing couple of them as relevant". For that three setups were missing. Same 100 questions, loop, models and runs: DeepSeek 3 runs, Opus 1 run, 1,200 answers. Together twelve setups and **4,800 answers**.

| New setup | What the AI knows | What it can use |
|---|---|---|
| `clean` | names of the 9 cleaned tables and their columns | its own SQL |
| `raw_ontology` | the same as `raw` | its own SQL on the raw tables, plus my ontology: search and open |
| `star_ontology` | the same as `star_described` | its own SQL on the star, plus my ontology: search and open |

The prompts are put together by the program from the parts of the other setups. `runner.py --check` proves it letter for letter.

## What each setup shows of keys and connections

| Setup | Names of tables and columns | Keys and how the tables connect | The sentence on the empty reporting date | Descriptions |
|---|---|---|---|---|
| `raw`, `raw_ontology` | yes | no | no | no |
| `clean` | yes | **no** | yes | no |
| `star` | yes | **yes** | yes | no |
| `star_described`, `star_ontology` | yes | yes | yes | yes |
| `layer`, view | not the tables | the layer and the view join by themselves | yes | meanings of the numbers |

- **`clean` against `raw` is cleaning alone.** In the first draft `clean` also showed keys. That was changed before the freeze and before any of the 100 questions was asked in this setup. Its tryout with the open questions was done again.
- **`star` against `clean` is two things at once:** the shape, and the connections that come with it. The star schema comes with its diagram. The ERD is not a step of its own (my decision).

## What cleaning did, and what it did not

| Did (`data/2_clean.sql`) | Did not |
|---|---|
| dates and numbers got their type, before all was text | add up or work out anything new |
| 22 tables with 128 columns became 9 with 50: agreement and policy, claim and event, place and address were folded together. **Every record is kept** | say how the 9 connect, or what a row is |
| the four kinds of claim money got their names in words, before one had to look which of four tables lists a number | say what "total loss" is |
| premium and cover limit stand in columns of their own | say that a limit must not be added up over the years |
| state names next to the codes, roles as words | |
| a person who was entered twice has one common number, `person_number`. **Both records stay** | make one row of one person. The star does |
| empty columns are gone, except the reporting date of a claim. So are a few that only repeat another one, such as the full name of a person | |

**The empty reporting date** is treated as in the star: the column is there, with the same sentence. It says something about the data that cleaning found out. The raw tables have the column without the sentence.

## The pages in setups without a layer

35 of the 40 pages use field names of the layer, 15 speak of it. On raw tables and on the star these names do not exist. So the ontology would look worse there than it is. I decided before any number of round 3 was seen: **the same pages, without the field names.** On the layer and on the view they stay word for word, because there the names do exist.

- One set of 40 entries and one search for all. When `raw_ontology` or `star_ontology` opens a page, `ontology/plain.py` takes the field names out by a fixed rule. 36 pages change: in 56 sentences only a name becomes plain words, 5 are shortened, 13 go. All 18 places and where their knowledge still stands: `ontology/plain-pages.md`. `ontology/test_plain.py` proves that nothing is added and that no name gets through.
- The program is shared by all platforms.

## What had to change in the program

Four files of rounds 1 and 2: `prompts.py` (the three prompts), `door.py` (fingerprint of the cleaned tables, the field names), `context.json` (the cleaned tables), `runner.py` (first and last date of the cleaned tables). `runner.py --check` compares every part of these files with round 2 and stops if another part differs. The twelve old prompts are the same letter for letter.

## How it is counted

**The main table follows the list of pieces.** Single steps, each against the setup without it:

| Piece | Step |
|---|---|
| Cleaning | `clean` against `raw` |
| Star schema, with its connections | `star` against `clean` |
| Descriptions | `star_described` against `star` |
| My semantic layer | `layer` against `star_described` |
| **Ontology, on four grounds** | `raw_ontology` against `raw`, `star_ontology` against `star_described`, `layer_ontology` against `layer`, `view_from_ontology` against `view_from_extras` |
| Snowflake's view | `view_from` against `star_described` |
| Its extras | `view_from_extras` against `view_from` |

Pasted text (`layer_text`) stands beside it and is not ranked, as before. The two steps of Snowflake stay in the ranking, although they are not in the list of pieces: they were ranked in rounds 1 and 2, and leaving them out now would help the bet.

**Bet 1, unchanged:** "my bet is the ontology". Each step stands for itself. The ontology is shown with its best and with its average gain. It has four chances to be the best, every other piece has one, so **the average decides**: the bet is won if the average gain of the ontology is larger than the gain of every other piece, strict, DeepSeek. If only its best one is, we say so.

**Bet 2,** mine, 2026-12-27 about 15:35, before any number of round 3 was seen. Asked what gives more good answers out of the same 100 questions, I took **"Cheap AI, best data work"** against the expensive AI on raw data. Rule: the best setup of DeepSeek against Opus on `raw`, strict, five points or less is a draw. "Best" is picked from twelve, so the same is shown for `layer_text`, the best of rounds 1 and 2, and for `layer_ontology`, the best one with an ontology there.

**Which mix is enough:** all setups within five points of the best one, the one with the fewest pieces to make first, then the lowest cost per answer. For each AI, strict and mild.

**The two AIs:** the distance between them in every setup.

**When a step counts as proven,** one definition for every platform (fixed at 16:05, before any verdict of round 3 existed). All four have to be true:

1. more than five points,
2. the range of judge A is free of zero, in the strict and in the mild count,
3. judge B shows the same direction, in both counts,
4. known and unseen questions show the same direction, in both counts.

Otherwise "points that way, not proven", or "a draw" (five points or less).

## Who judges, without a person

I do not judge, because I do not have the time. **So no person checks the verdicts, and Opus would judge Opus.** Three checks that do not depend on each other:

| | Who | What |
|---|---|---|
| **A, the main count** | fresh Opus 5.6 judges, blind, as in rounds 1 and 2 | every answer. A second one on 200, two on the questions with a rubric in words |
| **B** | DeepSeek V4.1 Flash, the same brief and the same key | every answer |
| **C** | a program, no AI | the questions whose right answer is a number, a name or a list, and which a program can check. It may only confirm right answers |

- **Before anybody judges, a program takes out of every reply what gives its author away:** bold, bullets, dashes, line breaks, greetings. The same for both AIs (`judging/bare.py`). **It does not hide the author.** We tried it on 60 replies of rounds 1 and 2, 30 of each AI. A fresh Opus that was told the two names guessed 59 of 60 right on the replies as they were written, and still 58 of 60 on the bare ones, by what is said and not by how it looks: Opus adds a second count and says what it assumed, DeepSeek gives one figure and one definition, or asks back (`judging/guess-the-author/`). In that try most questions stood there twice, once from each AI, which made it easier, but in the packets of the judges it is the same. So the judges are blind to the setup, they are not told the author, but a judge who wanted to know could tell. That is why no sentence about the two AIs may rest on judge A alone.
- **B and C were tried on answers that judge A had already judged,** and are frozen before they see anything of round 3 (`judging/FROZEN.json`).
  - **B:** 216 answers of round 1, the same as judge A on good or not good in 92.6 percent (kappa 0.81), the format kept every time. The limit was 85. Six replies at a time gave the same 92.6, at the same cost. It gets each reply alone, so that no reply colours the next.
  - **C failed its first test** (12 questions kept aside: 57.6 percent the same as judge A), was repaired, and had a second one on all 36 questions of Part 6, which it had not seen. When it said "right", judge A said good in 392 of 410 cases. When it said "wrong", judge A agreed in only 60 of 87. **So its "wrong" is not used at all.** It counts only on questions that the key makes checkable, decided before any reply is read, and it gives a floor: the share of answers that a program confirms as right.
- **DeepSeek against Opus** (fixed at 16:05, before any verdict of round 3 existed): a sentence holds only if over all twelve setups together the three checks point the same way, A and B strict and mild, and if in no single setup two checks contradict each other by more than five points each in opposite directions. Up to five points is a draw and contradicts nothing. All three stand side by side, also counted on exactly those questions that C can check, with their number.
- **The brief is the same for A and B,** and so are the packets and the codes.
- **Kindness to one's own kind** is shown: the share of good that A gives to the answers of Opus minus the share that B gives them, and the same for DeepSeek.
- Steps between setups: A counts, B has to point the same way, C stands beside it.

- **Added at 16:47, when all answers were in and before any verdict was looked at:** 297 of the 4,800 replies (6 percent) hold a word that hints at the setup, such as "the view", "query" or a column name (`judging/hints.py`), in `raw` 60 of 400. So everything is counted a second time without them. For DeepSeek the share comes from the tries that are left. If a step changes its sign or its "proven" that way, it is not called proven, and the post says so.

**Budget:** DeepSeek 1.50 dollars for the answers of round 3b, 2 dollars for judging.

**Guess of the plan:** cleaning alone adds 5 to 10 points for DeepSeek, the star 5 to 10 more. The ontology helps most on the raw tables, because there it is the only one who says what a code means, and least on the described star. With a plain star and an ontology DeepSeek comes within five points of its best setup. Opus on raw data stays behind the best setup of DeepSeek.

## Added after round 3 was counted

Nothing here changes a number of round 3.

- **Why the layer lost:** every lost question was read (`runner/results-100/why-the-layer-lost.csv`). The sorting is the builder's and not blind.
- **How much hangs on the end of the data:** `judging/end_of_data.py`, a split of the questions made after the results were seen.
- **The side test on Oscar:** `side-test/`, 150 answers, checked by a program.

# Round 4, one more sentence

2026-12-27, written before it was asked. **Added after the results of round 3 were seen.** I said yes to it before it ran. It explains one of them and changes none. Its numbers never go into the table of round 3.

**Why:** in round 3 my layer lost to the described star, and 13 of the 14 questions that Opus lost had one cause. The described star says where the data ends, the layer does not. So the step did not change one thing, it changed two. The same holds for the star without descriptions and for the plain view.

**What changes:** exactly one sentence, the one of the description of the calendar table, word for word: "It reaches further than the data: the last events and claims are from the end of December 2024."

| New | Is | The sentence stands |
|---|---|---|
| `star_note` | `star` | under the table dim_date, where the described star has it |
| `layer_note` | `layer` | at the end of the note on the calendar in the help text |
| `view_note` | `view_from` | in the comment of the calendar of the coverage year, in a view of its own |

**What stays:** questions, runs, models, loop, data, layer, views. 1,200 answers. The questions have been answered before, but no chatbot remembers that. The builder has read the answers of round 3 by now, so nothing but this sentence may change.

**Judging:** fresh judges A with 92 answers of round 3 mixed in and not told. Below 90 percent on good or not good, the two rounds are not compared. Judge B as before. A step is proven by the same four conditions.

**What is counted:** what the sentence alone adds, and the steps of round 3 again when both sides have it: descriptions, my layer, the view, its extras, the ontology and the pasted pages on my layer.

**Guess:** the layer of Opus gets level with the described star. The sentence adds 5 to 10 points for the layer and the view, less for DeepSeek than for Opus. The extras add less than five points over a view that has it.

# The judges knew more than they should

2026-12-27, found by a judge of round 4 itself, before any verdict of round 4 was looked at.

**What happened:** judge A were AIs working inside the project. Their prompt held more than the brief.
- **Rounds 1 to 3:** the notes of the project and the index of the memory. They name the series, both AIs, and that I prefer my own layer. Neither bet stands there.
- **Round 4:** also messages from the chat, with the second bet and the question that says what round 4 hopes to show.
- None of them was told which setup or which AI a reply came from. Judge B and program C got nothing of all this.

**What is done:** `judging/judge_clean.py`. The same AI, Opus 5.6, through the isolated command line that the chatbots use, with nothing but the brief, the key and the replies.
1. **Round 4** is judged again by it, and that is its main count. The verdicts of the ten first judges stand beside it.
2. **Round 3:** a sample.

**The rule for round 3, written at 17:39, before any verdict of the isolated judge was seen:** 480 answers by chance, 40 for each setup, the two AIs in their natural share, seed 34. The count of round 3 stands only if all of this holds between judge A and the isolated judge:
- the same on good or not good for at least 95 percent,
- the net shift in good answers is at most 2 points for DeepSeek and at most 2 points for Opus,
- no lean towards what the judges could read: judge A minus isolated judge, for the three setups with my layer (`layer`, `layer_ontology`, `layer_text`), is at most 3 points larger than for all other setups. The same for the four setups with the ontology.

If one of them fails, all 4,800 answers are judged again in isolation and that becomes the main count.

**Result:** all of it holds. 465 of 480 the same (96.9 percent). DeepSeek 56.8 by judge A and 58.2 isolated, Opus 86.8 and 85.1. The setups with my layer 69.2 and 71.7, so judge A was a little harder on them and not kinder. The count of round 3 stands.

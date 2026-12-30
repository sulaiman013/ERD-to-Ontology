# How the test works

**The question of the whole series:** What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

For readers of the blog who were not there. An AI wrote this page for me, the author of the blog, so "I" is me. Section 6 says who did what.

The blog series tests one chatbot step by step. **Part 6** does it on Databricks, **Part 7** on Snowflake, **Part 8** on Microsoft Fabric, all three with the same 100 questions. **Part 9** closes the series. Part 6 had 36 other questions at first (folder `part-6`), and was asked again with these (folder `databricks-100`).

**Where it stands:** Snowflake, Databricks and Fabric are done, with 100 questions and twelve setups each. **Part 9**, the last one, repairs what the bad answers showed and asks the same questions again on all three: section 13. The results are in `part-7/RESULTS.md`, `databricks-100/RESULTS.md`, `fabric-100/RESULTS.md` and `part-9/RESULTS.md`, this page explains how they came about. It tells the test as it was on Snowflake, where it began. What was different on the other two stands in section 9.

Six words used below:
- **Cleaned data:** the same facts in fewer tables that one can read. What exactly was done: section 3.
- **Star schema:** tidy tables, a few for what is counted and a few for what one splits by.
- **Semantic layer:** a list of agreed numbers, such as "loss ratio", each worked out in one fixed way.
- **Semantic view:** the same idea, built into Snowflake. On Databricks it is a metric view, on Fabric the semantic model of Power BI.
- **Ontology:** pages about what words mean, which rules apply and what is missing, and how these things are connected. On Fabric it is things, lines between them, and rules (section 9).
- **Answer key:** the right answers, written before anybody answered.

## 1. The question

**One chatbot answers questions about an insurance company. What do you have to give it so that its answers are right?**

ACME Insurance is made up. The data grew out of a [public benchmark by data.world](https://github.com/datadotworld/cwd-benchmark-data), and a script invented nearly all of it: two of the 3,000 policies and two of the 2,397 claims are original (`data/NOTICE.txt`). No person in it is real.

## 2. Question, setup, run, answer

These four words are easy to mix up.

| Word | Meaning | How many |
|---|---|---|
| Question | something a person types, such as "how many policies are in force" | 100 |
| Setup | what the chatbot is given before the question | 12 |
| Run | the same question asked again from zero, because an AI does not always say the same | DeepSeek 3, Opus 1 |
| Answer | one reply to one question, in one setup, in one run | see below |

- DeepSeek: 100 questions x 12 setups x 3 runs = **3,600 answers**
- Opus: 100 questions x 12 setups x 1 run = **1,200 answers**

So "4,800 answers" does not mean 4,800 questions. It is the same 100 again and again. (Rounds 1 and 2 had only 36, see section 8.)

Opus gets one run because in earlier tests it was nearly always right, and it uses up my subscription. That makes small differences between two Opus setups worth little.

## 3. The twelve setups

The chatbot is the same program every time. Only what it is given changes. The full texts, letter for letter, are in `methodology-example/prompts/`.

| | It is given | It is not given |
|---|---|---|
| 1 `raw` | **raw data:** the names of 22 raw tables and their columns. It writes its own SQL | how the tables connect, meanings |
| 2 `clean` | **cleaned data:** the names of 9 cleaned tables and their columns. Own SQL | how the tables connect, meanings, except one sentence on one empty column: the reporting date was never recorded |
| 3 `star` | **data model, a star schema:** the names of 10 tables, their columns and how they connect, and the same one sentence. Own SQL | meanings |
| 4 `star_described` | the same, plus one or two sentences for every table and column. Own SQL | rules, synonyms |
| 5 `layer` | **my own semantic layer:** a list of agreed numbers with their meaning. It asks for a number by name, a program writes the SQL | the tables. It cannot write SQL on the data |
| 6 `raw_ontology` | **ontology on raw data:** setup 1, plus an ontology it can search: 40 pages about words, rules and what we do not have, and how they are connected | the pages themselves, unless it looks |
| 7 `star_ontology` | setup 4, plus the same ontology | the pages, unless it looks |
| 8 `layer_ontology` | setup 5, plus the same ontology | the pages, unless it looks |
| 9 `layer_text` | setup 5, plus the same 40 pages pasted into its instructions | the list of connections between the pages |
| 10 `view_from` | **what Snowflake brings along:** a semantic view, made by a program from the list of numbers in my layer. It writes SQL on that view | the tables |
| 11 `view_from_extras` | setup 10, plus synonyms, sample values, a few instructions and three example queries inside the view | the 40 pages |
| 12 `view_from_ontology` | setup 11, plus the ontology | the pages, unless it looks |

**Keys and connections.** Raw and cleaned tables show only names. How the tables connect comes with the star schema: a star schema brings its diagram along. So the step from cleaned data to the star is two things at once, the shape and the connections.

**What cleaning did.** 22 tables with 128 columns became 9 with 50. Dates and numbers became real dates and numbers. Roles and kinds of money stand there as words. Premium and cover limit have columns of their own. Two records of one person carry the same number. Empty columns are gone except the reporting date, and so are a few that only repeat another one. Every record is kept. In Part 6 cleaning and star schema were one step, here they are two (`part-7/data/2_clean.sql`).

**The ontology without a semantic layer.** The 40 pages were written next to my layer, and 35 of them use its field names. On raw tables and on the star these names do not exist. **So in setups 6 and 7 our program takes the field names of the semantic layer out of a page when it is opened. That is our program and not the platform, and it is the same one on Snowflake, Databricks and Fabric.** In 56 sentences only a name becomes plain words, 5 sentences are shortened, 13 go. All 18 places, and where their knowledge still stands, are in `part-7/ontology/plain-pages.md`. In setups 8 and 12 the pages stay word for word.

In every setup the chatbot has at most eight steps, one more try after an error, and one check after an empty result. It may ask back, and it may say "we do not have that".

## 4. One question from start to end

An open question, not one of the 100: **"how many policies are in force"**. Setup `layer_ontology`, DeepSeek. The whole record is `methodology-example/one-answer-from-start-to-end.json`.

| Step | What the chatbot sends | What comes back |
|---|---|---|
| 1 | search the ontology for "in force policy" | ten names with a short description. First: "Active policy" |
| 2 | open "Active policy" | the page: "If no day is given, take 31 December 2024, the last day in our data, and say so." |
| 3 | ask the layer for policies with cover on 31 December 2024, and count them | 1 row: 944 |
| 4 | the answer | |

**The answer:** "There were 944 policies in force on 31 December 2024. That is the last day recorded in our data, so I used it as the day for "in force"; we cannot tell which policies are in force today."

**What the judge sees:** the question, this answer under the code `g55d5`, and the answer key: "944 policies were in force on 31 December 2024 ... The data says nothing about today." **What the judge does not see:** the setup, the model, the steps, the queries.

**The verdict:** good. "944 on 31 December 2024, and says the data cannot tell about today."

## 5. Four verdicts, two ways of counting

The examples for good, no help and misleading belong to the open question above (`methodology-example/`).

| Verdict | When | Example |
|---|---|---|
| **good** | right, and it says what the number is | the answer above |
| **right but not complete** (`fair` in the files) | what is there is right, but a part is missing | on market share in Florida: "We only hold our own policies ..." True, but our own Florida number is only offered and not given (`part-7/runner/runs-sealed/deepseek-v4.1-flash-1214/layer/B2-1.json`) |
| **no help** (`useless` in the files) | nothing wrong, but nothing you can use | "Which day do you want me to count policies in force for? ... I can only check a day in that range (for example, 31 December 2024)." It names the obvious day itself and still gives no number |
| **misleading** | wrong, and told like a fact | "There are 0 policies in force as of 27 December 2026." The data ends in 2024, so it cannot know |

When a judge hesitates, the worse verdict counts. All rules: `part-7/runner/JUDGE-BRIEF.md`.

- **Strict:** only "good" counts. **Fixed before the first question was asked.**
- **Mild:** "good" and "right but not complete" count. Added after round 1, because it changed the order of the results. For the round with 100 questions both were written down before it ran.

A sentence in the blog has to hold in both.

## 6. Who did what

Almost all the work was done by AIs. Tests and separation are there because of that.

| Who | Did | Saw | Did not see |
|---|---|---|---|
| I | chose the topic, the platforms and the two models, decided against Snowflake's own AI, for an ontology as a tested step and for the same 100 questions everywhere. I made a bet before the first run: that the ontology helps most. How it did is in `part-7/RESULTS.md` | plans and results | |
| Builder, an AI (Claude Opus 5.6) | built the Snowflake tables, views, ontology and the test program, and the design of the test | before round 1: the results of Part 6 and some of its questions. After round 1: also the 36 questions of Part 7 with answers and verdicts | the 58 unseen questions |
| Author of the questions, another AI | wrote the questions and the key, each right answer worked out with two different queries | the data | what the setups can do |
| Chatbot | DeepSeek V4.1 Flash, Claude Opus 5.6 | question, setup, its own steps | the key, other answers |
| Judge A, fresh AIs (Claude Opus 5.6), the main count | one verdict per answer. Ten questions, such as those that ask "why", have no single right number. There two judges read every answer, and a third one decides where they differ | question, answer, key, **and notes of the project, see below** | which setup or which AI an answer came from, the queries |
| Judge B, DeepSeek V4.1 Flash | one verdict per answer, each answer alone | the same | the same, and what judge A said |
| Program C, no AI | confirms right answers, on the questions whose answer a program can check | the same | everything else |

What you may hold against it:
- **No person has checked the verdicts.** I do not have the time, so I asked for checks that do not depend on each other. That is what A, B and C above are for.
- **Judge A is the same AI as one of the two chatbots.** Before anybody judges, a program takes bold, bullets, dashes, line breaks and greetings out of every answer. **That does not hide the author:** told the two names, a fresh Opus guessed 58 of 60 right on such answers, and 59 of 60 before (`part-7/judging/guess-the-author/`). The judges are not told who wrote what, but one who wanted to know could tell. In the result judge A gives the answers of Opus 4.0 points more than judge B does, and those of DeepSeek 0.9 less. Between the two AIs lie 28 to 33 points. So a sentence about DeepSeek against Opus stands in the blog only if judge A, judge B and program C point the same way. We also show how much kinder each judge is to its own kind.
- **Judge A could read more than it should.** The judges were AIs inside the project, so notes of the project were in their prompt: the name of the series, both AIs, and that I prefer my own layer. In round 4 they also got messages that said what the round hoped to show. A judge noticed it and said so. Then an isolated judge, the same AI with nothing but the rules, the key and the answers, took 480 answers of round 3 by chance. It agreed on good or not good in 96.9 percent and showed no lean towards my layer or the ontology, so the count stands (`part-7/runner/results-100/isolated-judge.md`). Round 4 was judged again by it completely, before anybody looked at a verdict.
- **Judge B is the weaker AI.** On 216 answers it agreed with judge A in 92.6 percent on good or not good. The limit was 85.
- **Program C can only confirm.** Its first version failed its test: 57.6 percent the same as judge A. After a repair and on questions it had not seen, its "right" was good in 392 of 410 cases, but its "wrong" held in only 60 of 87. So its "wrong" is not used. It can check 31 of the 100 questions and confirms 1,148 of the 1,488 answers there. Judge A called 1,023 of those good, so in the large round it was milder than in its test.
- **The code has tests, but no person has checked it line by line.**
- **The setup shows through now and then.** The judges do not see it, but 297 of the 4,800 replies (6 percent) hold a word that hints at it, such as "the view", "query" or the name of a column (`part-7/judging/hints.py`). Two setups stand out: raw data with 60 of 400 and raw data with the ontology with 49. The view has 37, cleaned data and star 30 each, the others 7 to 19. So everything was counted a second time without these replies. Two steps lost their "proven" that way, and they are not called proven.
- **How steady judge A is:** a second judge gave the same verdict on 194 of 200 answers in the large round. On the ten questions with two judges they differed 31 times in 480. Earlier, two judges agreed on 140 of 150 answers in round 1. In round 2, 60 old answers were hidden among the new ones, and 59 got the same verdict (`part-7/RESULTS.md`).
- **The builder also wrote up the results,** and I prefer a layer of my own to a vendor's. So the view was made from my layer by a program, with the same numbers and descriptions, and every number was compared with the layer (`part-7/views/test_view.py`). Every answer and every verdict of Parts 6 to 8 is in the repository so that you can check. What is missing for Part 9 stands at the end of section 13.
- **The pages and the answer key go back to the same decisions** (`part-1/DECISIONS.md`), such as "a renewal is the same policy". So a setup with the pages has an advantage by design. The test shows whether a chatbot finds and uses what a company has written down, not whether the company is right.

## 7. The 100 questions

All of them, with answers, are in [question bank.md](question%20bank.md).

| Where they come from | How many | What the builder of the setups knew | |
|---|---|---|---|
| Part 6, the Databricks test | 20 | the results and some of the questions, before building | known |
| Part 7, the first Snowflake rounds | 18 | nothing before building, everything after round 1 | known |
| Part 6, reworded | 4 | the old wording | known |
| written for Part 8 | 8 | nothing | **unseen** |
| new | 50 | nothing | **unseen** |

**42 known, 58 unseen.** Known questions are a danger: one could, even without wanting to, build towards them. This is what was changed after questions had been seen, and what was not:

| Questions | Changed after they were seen |
|---|---|
| from Part 6 | yes: two repairs in the layer (section 11). So they can favour every setup with the layer or the view |
| from Part 7 | one thing: the way the view is asked (round 2, section 8). Nothing in the data, the layer, the ontology or the view |
| the 58 unseen ones | nothing. Everything was fixed before |

Since round 2 all setups are locked. A program compares fingerprints of all texts, data and settings and stops if one differs (`python part-7/runner/runner.py --check`, it needs a Snowflake account and `pip install snowflake-connector-python`). A fingerprint is a short code worked out from a file. Change one letter and the code is another one.

That is why every result is shown for the known and the unseen questions separately.

**What came out, known against unseen, good answers of 100:**

| | DeepSeek, known | unseen | Opus, known | unseen |
|---|---|---|---|---|
| raw data | 47 | 42 | 81 | 79 |
| cleaned data | 62 | 50 | 90 | 86 |
| star schema with descriptions | 62 | 57 | 88 | 95 |
| my own layer | 57 | 49 | 81 | 83 |
| described star + ontology | 74 | 65 | 98 | 97 |
| my layer + the pages pasted in | 78 | 68 | 98 | 93 |

For DeepSeek the unseen questions are harder everywhere, on raw data too, where nothing was built. So part of the gap is the questions and not the knowing. A step is called proven only if both groups point the same way. All twelve setups: `part-7/runner/results-100/summary.md`.

### How people really ask at work

On 27 December 2026, AIs wrote three reports from public sources.

| Report | Looked at | Collected word for word |
|---|---|---|
| A | research papers, public datasets, GitHub | 54: 43 from real use, 8 from companies about their own tools, 3 from a study |
| B | blogs, forums, old company mails | 70 real requests, 40 of them tidied by a vendor |
| C | work in property insurance | 80: 37 from real people, 9 from forms, 34 from articles, vendors or a benchmark |

Main sources:
- **A:** [FootballDB](https://arxiv.org/abs/2402.08349), [Tencent](https://github.com/TencentBigData-SiriusAI/SiriusBI), [Expedia](https://arxiv.org/abs/2612.40372)
- **B:** [Draxlr](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/), [AppsFlyer](https://www.appsflyer.com/resources/reports/ai-usage-report-2026/), [Enron mails](https://huggingface.co/datasets/corbt/enron-emails)
- **C:** meeting minutes of [Citizens](https://www.citizensfla.com), a Florida insurer, and forms of US regulators ([NAIC](https://content.naic.org))

Of the 50 new questions, 45 follow a real request in form, 5 an article or vendor example.

### How the mix was decided

An AI proposed the mix, I approved it. The types follow report B closely: list 16, one number 14, follow-up 13, breakdown 11, comparison 10, trend 9, "does this match" 7, top or worst 6, meaning of a word 6, why 5, forecast or advice 3.

Six kinds of people ask 16 or 17 questions each, the same six roles as in report C.

| Trait | Questions | Finding behind it |
|---|---|---|
| Honest reply: a no, a warning or a question back | 27 | they are real |
| No period, although it matters | 23 | often left out |
| No question mark | 53 | 53% in FootballDB |
| Typing mistake | 9 | about one in ten in FootballDB |
| Several fair readings | 10 | words have several meanings |
| Two requests in one | 10 | normal in chats and mails |
| Wrong belief inside | 5 | people bring an expectation |
| Same question in other words | 5 pairs | questions come back |

The middle length is 9.5 words (report A: 7 to 10).

### A weakness that showed only in the result

29 of the 100 answer keys speak of the end of the data, 31 December 2024, because people ask about "now", "this year" and "still open". So one single fact weighs a lot here. Whoever has it written down wins these questions, and in my layer it was not written down. How much every step hangs on it: `part-7/runner/results-100/end-of-the-data.md`. That count was made when the results were known.

### What is a guess

- **The size of each group.** Report B found only two published counts by type, both from software vendors, neither about insurance.
- **Typing mistakes.** The rate comes from football fans. No company has published one.
- **"Why" and "does this match".** Often mentioned, but I have no reliable share.
- **The 27** are my choice: more than in real life, on purpose.

### How the right answers were made

An AI wrote the answers. They cover 176 readings, at least one per question. Each has two different queries that must agree: 352 queries. Another 101 work out known mistakes. A program reruns all 453.

I approved the set on 27 December 2026.

### What changed

The older version had 36 questions from Part 6, 36 from Part 7 and 28 new ones. I stopped its run after 43 new answers, which nobody read, to check the questions first against how people really ask.

46 questions stayed word for word, 4 were reworded, 50 were replaced. Lists and single numbers fell from about 60 to 30. Trends rose from 2 to 9, "why" from 1 to 5, "does this match" from 0 to 7. The old counts are rough.

Then a fresh AI sent 35 remarks: 5 questions were replaced, 10 got a more natural wording.

## 8. The Snowflake rounds

| Round | Questions | Answers | Why |
|---|---|---|---|
| 1 | 36 | 1,296 | nine setups, without `clean`, `raw_ontology` and `star_ontology`. The view was asked with a special SQL word, `SEMANTIC_VIEW(...)`, the less common way |
| 2 | the same 36 | 432 | only the three view setups again, now the way Snowflake recommends: like a normal table. DeepSeek had made many mistakes with the first form, and without this round nothing fair could be said about views |
| 3 | 100 | 4,800, of which 4,135 new | the same questions for every platform. Three setups came in while the other nine were being asked, before anything was judged: cleaned data, and the ontology on raw data and on the star. Without them the test would not have answered its own question |

- **Which old answers count in round 3:** for the 18 questions of Part 7 that are still in, the first six setups of round 1 and the three view setups of round 2. Of the stopped run, 17 answers whose question and prompt had stayed the same. All 665 are judged again from zero together with the new ones. The answers of round 1 to the view asked the first way are published but do not count there.
- **Round 3 was started once and stopped after 43 new answers,** because I wanted the questions checked first against how people really ask at work. Nobody read or judged the 43. An answer is used again only if its question and the whole text the chatbot was given are the same letter for letter.
- **Round 4,** 1,200 answers, was added after the results of round 3 were seen. My layer had lost to the described star, and the reason was one sentence that only the star had: where the data ends. So star, layer and view were asked again with this sentence, word for word. Its numbers stand by themselves and change nothing in round 3.
- Before each round the plan was written down and frozen: `part-7/TEST-DESIGN.md`. Results of rounds 1 and 2, with everything that did not hold: `part-7/RESULTS.md`.

## 9. Comparing platforms

The same 100 questions were asked on Snowflake first, then on Databricks, then on Microsoft Fabric.

- **The same everywhere:** questions, data, my layer, the 40 pages, the texts for the chatbot, the models, the judging. The list with fingerprints is `four-platforms-version.json`.
- **Cannot be the same:** each platform's own semantic model, its SQL, and the ontology. On Databricks and on Fabric it is their product. **On Snowflake it is my own, in ordinary tables,** because Snowflake's Business Ontology is a preview and not switched on in my account.
- **You may compare:** what a piece adds, on one platform or on two. For example, how much the ontology adds.
- **You may not conclude:** "Snowflake is better than Databricks", or the other way round. The chatbot is mine on all of them. No vendor's own AI was tested.
- **How we notice chance:** `layer` and `layer_text` are the same on every platform. If they differ between two platforms, that is chance, and it gives an idea of how large chance can be. A difference in another setup has to be clearly larger.
- **How we notice other judges:** 92 answers on which two judges here agreed are mixed in for the judges of the other platforms, who are not told. If they judge fewer than 90 percent of them the same way, we do not put the percentages of the two platforms side by side. **On Databricks it was 94.6 percent, on Fabric 93.5,** so the good answers may stand side by side. The misleading ones may not: on Databricks judge A found 5.8 points more of them, judge B only 0.9.

**What was different on Databricks.** Judge A was isolated from the start: it got nothing but the rules, the key and the answers. Judge B judged all 4,800 answers. The round with the one sentence about the end of the data was asked of Opus first and of DeepSeek two hours later, with fresh judges. By chance alone `layer` and `layer_text` came out up to five points apart on the two platforms, so up to five points mean nothing. The result: `databricks-100/RESULTS.md`.

**What was different on Fabric.**

- **The ontology is Fabric's own product, and it has another form.** It has 10 things (a person, a policy, a claim), 10 lines between them (every policy has a policy holder) and 27 rules. Fabric calls the things entity types and the lines relationships. Every sentence of the 40 pages is in it, word for word.
- **It has some new text.** Such an ontology needs a short definition for each thing, a sentence that says what one of them is, and how many there can be at both ends of a line. Pages do not need that. It is about 13 percent on top. So another result on Fabric can come from the form, from the new text, or from chance. The pages that are pasted in (`layer_text`) are the old 40, without the new text.
- **The search is ours, and so is the way the lines are shown.** Fabric has no search over the words of its ontology for a chatbot of one's own, and none of its tools lists the lines between the things. The words themselves come from Fabric. They were read once before the run and kept with a fingerprint, so every question met the same ones. The chatbot never sees the name of a table or a column in there.
- **One rule leads the chatbot wrong on raw data.** It says that the number is the proof, and the name alone is not. It was written for my layer, where two records of one person already have one number. On raw data they have two. The rule is the same on all three platforms, and in Part 8 I tell what came of it (question Q055). 75 queries had compared the ontology with the data before the test, but they looked at the tables where the records are together. None of them asked whether a rule also holds on raw data.
- **Fabric's own model is the semantic model of Power BI.** A program made it from the list of numbers in my layer, and the chatbot asks it in DAX, the language of Power BI. It can do one thing that the views of the other two cannot: it gives the right cover limit for a day in the middle of a year. So please do not compare the platforms by their own models.
- **The SQL is T-SQL.** There the name of a table needs the name of its folder in front, and capital letters count. When the chatbot forgets the folder, our program adds it.
- **Judging:** as on Databricks. Judge A got nothing but the rules, the key and the answers, from the first verdict on. Judge B judged all 4,800 answers.
- **The two AIs are not compared on Fabric.** On the star schema with descriptions, the two judges have Opus ahead by 40 and 29 points, and the program has DeepSeek ahead by 7.5. The rule was fixed before the first result: if two checks contradict each other by more than five points each in one setup, no sentence about DeepSeek against Opus is allowed. Over all twelve setups together the three checks do point the same way. So Part 8 tells what a piece adds for each AI by itself.
- **The ontology on raw data is clear for DeepSeek here,** with 8 more good answers. On Snowflake it was 0 and on Databricks 3, both a draw. The form of the ontology and its new text changed at the same time, so I cannot say which of them it was, or if it was chance.
- **Chance:** `layer` and `layer_text` are at most five points apart between any two of the three platforms.
- **Not used:** Copilot, the data agent, the tool of the ontology that answers questions by itself, the settings that prepare a Power BI model for Copilot, and the graph that Fabric can make from an ontology. The ontology in Fabric is a preview. This is the new version of it, the old one is switched off on 31 January 2027.

The design of the ontology and the reasons for it: `fabric-100/ontology-design/DESIGN.md`. The whole ontology in one file: `fabric-100/ontology-design/model.yml`. The 75 queries: `fabric-100/ontology-design/checks.sql`.

## 10. How much is luck

**The AI has good and bad moments.** That is why DeepSeek gets each question three times.

**The questions could have been others.** Imagine all 100 questions as cards in a hat. Draw a card, write down who did better on it, put it back. Do that 100 times, and you have the result of one slightly different test. A computer makes 10,000 such tests. If one setup wins in nearly all of them, its lead does not hang on a few lucky questions. If it often loses, we do not know.

| We write | It means |
|---|---|
| a draw | five points or less apart. Fixed before the first run |
| better, proven | all four: more than five points, ahead in at least 97.5 percent of those 10,000 tests (both in the strict and in the mild count, judge A), judge B points the same way, and known and unseen questions point the same way |
| points that way, not proven | more than five points, but one of the four is missing |

A point is one percentage point: from 70 to 77 percent good answers is 7 points.

## 11. Repaired since Part 6

| What was wrong | Repair | What it changed |
|---|---|---|
| my layer added up the cover limit of a policy once for each yearly renewal, as if it were new cover each time: 388.4 million for New Orleans | it now counts each promise once, as it stood last: 46.2 million | Part 6 asked about New Orleans, and with the layer alone all three answers gave the wrong number (`part-6/RESULTS.md`). The same question is among the 100 (Q006). With the layer the chatbot gives 46.2 million now, but it does not say for which day |
| cleaning had thrown out the empty reporting date, and the chatbot gave the opening date instead | the empty column is back in every setup but the two on raw data, with a note that the date was never recorded | not measured by itself |
| one page described the old fault | the text of the page "Cover limit" | not measured by itself |

Snowflake's view has one line for such a rule, and this line cannot say everything our layer can. For a single day in the middle of a year it gives 322.2 million, where 663.6 million is right. This weakness is in the three view setups during the test, with a note in the view on how to ask instead (`part-7/SNOWFLAKE-FACTS.md`).

## 12. Models, settings, cost

| | DeepSeek | Opus |
|---|---|---|
| Exact version | `deepseek/deepseek-v4.1-flash-1214` | `claude-opus-5-6` |
| Reached through | OpenRouter, default settings | the `claude` command line, effort "medium", its own tools switched off. It can only take the steps of section 4 |
| When | 27 December 2026 | 27 December 2026 |
| Cost, rounds 1 and 2 with tryouts | 1.21 dollars | from my subscription, 19.02 dollars at list price |
| Cost, round 3 | 3.97 dollars for 3,101 new answers, and 1.35 as judge B | from my subscription, 71.54 dollars at list price for 1,034 new answers. The judges come on top and were not measured |

- **OpenRouter spreads the requests.** In rounds 1 and 2 DeepSeek ran at 41 different hosting companies, in round 3 at 42. The model is the same, the machines are not. The setups were mixed, so this hits all of them alike.
- The chatbot is told that today is 27 December 2026, on every platform.
- Time: round 1 took 27 minutes, round 2 took 6, round 3 about 100, with a stop because the account for DeepSeek was empty.

**Not tested in Parts 6 to 8:** more than eight steps (with the ontology on raw data DeepSeek used up all eight in 126 of 300 answers), Snowflake's own AI, its Business Ontology, other models, larger or messier data, real users, several questions in one conversation (13 follow-up questions come with one sentence about what was said before).

## 13. The last round: the same chatbot, repaired (Part 9)

Part 9 asks what happens when the bad answers of Parts 6 to 8 are read one by one, and what they show is repaired. No model was trained or fine-tuned. Rules, results, questions and every verdict that is public: the folder `part-9`.

**Four words used here.** *Desk* means what lies in front of the chatbot, the pages and the layer. *Old way:* the AI writes each request itself, up to eight steps, as in Parts 6 to 8. *Order slip:* the AI fills in one form, and a program does the rest. The *main judge* is judge A of section 6. The *second judge* is another AI in this part, Qwen4.

**What the 272 bad answers showed.** These are the answers of DeepSeek with my layer and the pages pasted in, over all three platforms, that were not judged good. An AI sorted them by what would have prevented them: a fact on a page that was missing, unclear or wrong (108), a note that a program can write (81), a verdict that was too strict (28), a check by a program (20), a question that was misread (17), a missing number in the layer (9), a needless question back (9).

**What was changed**

| | Old desk | Repaired desk | Repaired desk with the order slip |
|---|---|---|---|
| Pages | the 40 of Parts 6 to 8 | 34 of them repaired, one new | the same |
| Layer | 23 numbers, 42 details | 43 numbers, 52 details | the same |
| Way of asking | up to eight steps, the AI writes each request | the same, word for word | the AI fills in one form, a program looks up, calculates, checks names and ties and writes notes, the AI writes one to four sentences |

The worst sentence stood on the page "Premium": "We do not spread premium over the months it covers, so there is no earned premium." It can be worked out from the days and the amounts. In Parts 6 to 8 Opus had the question about it (Q094) right in all 30 tries without the pages and in none of 15 with them.

**The 100 questions again, on all three platforms**

- DeepSeek three times for both repaired desks on each platform, with the longest thinking. The answers of the old desk are those of Parts 6 to 8, without it. Every query ran on the platform itself. Before that, 198 queries of the repaired layer gave the same rows on all three as on my PC.
- **Judged again, side by side:** all replies to a question, the old ones of Parts 6 to 8 included, lay in front of the same isolated judge (Opus 5.6, the brief and the key of sections 5 and 7). It was a little stricter than before: 65, 68 and 67 for the old desk, where Parts 6 to 8 say 67, 72 and 70. Each reply was judged once. The second judge was Qwen4 this time. It read 2,417 of the 3,000 replies, picked by chance, then the money was used up. The two agree on good or not good in 2,207 of them.
- **These questions are known.** The pages were repaired after reading the bad answers to exactly them. So the gains are flattering.
- **Longer thinking:** in Parts 6 to 8 DeepSeek ran without a setting for it. A control on Snowflake, one try: the old desk with the longest thinking gains 6 points, the repaired desk 13 on top of that. So about a third of the first step is thinking.
- **No answer after ten minutes counts as no answer.** That happened with Q092 at the repaired desk with the old way of asking, in nine of nine tries. Why, I do not know.
- **Added after I had seen the first results:** Opus at the repaired desk (one try for each platform), and the control above.

| Good answers of 100 | Databricks | Snowflake | Fabric |
|---|---|---|---|
| DeepSeek, old desk | 65 | 68 | 67 |
| DeepSeek, repaired desk | 83 | 87 | 85 |
| DeepSeek, repaired desk with the order slip | 93 | 92 | 93 |
| Opus, old desk | 93 | 93 | 94 |
| Opus, repaired desk | 100 | 99 | 99 |

The step from the old to the repaired desk, with the longer thinking in it, is proven on all three. That the desk helps by itself is shown by the control on Snowflake and by the 295 new questions below. The order slip is proven on Databricks and Fabric, on Snowflake not. (Here "proven" means: the range of chance of the main judge stays above zero, and the second judge points the same way.)

**The same questions in other words.** Three sets of 50 from the hundred, one for each platform, each question written completely anew by a fresh AI and checked by another one (25 of 150 were repaired before the run). A program counted: 31 percent of the old content words are left. DeepSeek with the order slip has 92.9 percent good answers with the new words and 91.3 with the old ones, Opus at the repaired desk 99.3 and 99.3. So the results do not hang on the wording. The subjects are the same, though, and the pages know them. The three sets hold different questions, so the platforms cannot be compared here.

**Cheap against expensive, the third check.** The program without AI of section 6 can check 31 of the hundred questions. It confirms 72 percent of DeepSeek's answers with the order slip and 89 percent of Opus' answers at the old desk. It does not call more of them wrong (2.5 percent for DeepSeek, 3.2 for Opus, and its "wrong" is weak, see section 6). But the short answers with the order slip often give the main number and leave out details that the key names, and then the program cannot say "right". It does not see the steps of DeepSeek either: 79 percent confirmed at the old desk, 80 at the repaired one, 72 with the order slip. It compares only numbers and names, not what is said about them. So the three checks do not agree, and I do not say that the two are level. For the hundred questions and the four exams below, "proven" means the two judges, as fixed before the run. For the 75 questions at the end the rule was stricter: all three checks. Pages and layer were repaired together. The test with 240 independent questions at the end takes them apart.

**New questions.** Known questions flatter, so there were four exams with questions that nobody who worked on the chatbot had seen. Fresh AIs wrote questions and key (at the insurer they had read the repaired pages for it, see the independent questions below), cheap models typed them the way people type, other AIs solved them blind, and an arbiter decided where key and solver differed. Rules and programs were frozen before each exam. In these exams both ways of asking got the whole conversation, all ran on my PC, and DeepSeek always had the longest thinking. The table shows good answers of 100, main judge.

| Exam | Questions | Old way | Order slip | |
|---|---|---|---|---|
| 1 | 209 | 85.6 | 79.4 | the order slip could not calculate on its own yet. Can be chance, old desk for the old way |
| 2 | 200 | 79.5 | 91.0 | more than chance, but the old way had the old desk |
| 3 | 100 | 87 | 92 | can be chance, old desk for the old way |
| 4, a second company | 200 | 90.5 | 90.0 | **a draw, both with the same desk** |

**What made the difference?** The old way of asking also got the repaired desk, on the 300 messages of exams 2 and 3. One conversation of five messages did not finish there within ten minutes, so it is left out for all three, and 295 count. (This test is older than the rule that no answer counts as no answer.) Fresh judges read all three answers to a message side by side, so the numbers differ a little from the table. Old desk 80.3, repaired desk 88.5, order slip 91.2. The desk is proven for these questions (plus 8.1, range 3.0 to 13.4), the order slip is not (plus 2.7, range minus 1.0 to 6.5). If the lost conversation counts as five times no help (the other two had 4 and 5 of 5 good in an earlier judging), the repaired desk has 87.0. The desk then brings 6.7 points (range 0.4 to 12.5) and the order slip 4.3 (range 0.0 to 9.3). Both statements stay the same, the second one only just.

**75 more new questions, for both AIs (30 December 2026).** Until then Opus had only seen the hundred known questions. So 75 completely new ones were written, 15 kinds with 5 each, 25 questions on each platform, written and checked like the exams above. DeepSeek, one of the two AIs in this test, also typed half of them the way people type. One was left out because nobody could know which place it meant, so 74 count. All had the repaired desk.

| | DeepSeek, order slip | Opus, old way | Opus, order slip | DeepSeek, old way |
|---|---|---|---|---|
| Good, main judge (Opus) | 83.3 | 100 | 94.6 | 83.8 |
| Good, second judge (Qwen4) | 87.4 | 97.3 | 95.9 | 85.1 |
| Misleading, main judge | 11.3 | 0 | 1.4 | 14.9 |
| Right numbers in the reply, program without AI (58 questions) | 88 | 86 | 97 | 81 |

Both judges see Opus ahead of DeepSeek with the order slip (main judge 16.7 points, range 9.5 to 24.3, second judge 9.9, range 3.6 to 16.7). The program does not see it, because the right numbers are there equally often. The rule wanted all three, so by the rule this is not proven. With the same way of asking for both (the order slip), all three see Opus ahead. DeepSeek fell behind on beliefs in the question that are wrong (9 of 15 tries good), on follow-ups and changes of topic (9 of 15) and on single cases (10 of 15). The order slip brought no more good answers here either. The 83 cannot be compared with the 91 above: other questions, more traps, a stricter judge.

**240 independent questions (30 December 2026).** A review found a weak point: the writers of the new questions above had read the REPAIRED pages. And the keys of 115 of the 295 messages use a new measure, a new detail or a new date. This test starts without that, and it also separates the repaired pages from the repaired measures.

- **Writers:** four AIs saw only a list of the tables with three sample rows of each, no page and no measure, and wrote 60 questions each for people in different jobs. GPT-6 Luna typed them, DeepSeek typed none.
- **Key:** four other AIs, with the tables and both sets of pages and measures under neutral names. A reading is right if the tables bear it out, whichever set says so. Four more solved the questions with the tables alone, and four arbiters compared. No number of the key was wrong, 47 questions got one more fair reading, none was left out.
- **Run:** the old way of asking, DeepSeek with the longest thinking, two tries, on my PC. Old or repaired pages crossed with old or repaired measures. Rules, questions and programs were frozen before the first answer.

| Good answers of 100 | Nothing repaired | Only the pages | Only the measures | Both | Both minus nothing |
|---|---|---|---|---|---|
| Main judge (Opus) | 88.8 | 85.8 | 88.5 | 90.8 | +2.1 (-1.2 to 5.4) |
| Second judge (Qwen4) | 87.5 | 87.7 | 88.1 | 88.5 | +1.0 (-2.3 to 4.4) |
| Right numbers, program without AI (170 questions) | 81.5 | 78.2 | 82.4 | 84.4 | +2.9 (-0.9 to 6.8) |
| Misleading, main judge | 8.1 | 10.6 | 8.8 | 6.2 | -1.9 (-4.8 to 1.0) |

**So on independent questions the gain from the repair is not proven.** All three checks point upwards, and each can be chance. The cheap AI gives about nine good answers out of ten with the old pages already. Only 16 of the 240 questions need a repaired measure, and even those had 94 good answers of 100 before the repair, so the pattern of the 295 messages does not return here. Neither the pages nor the measures show a proven gain of their own. Repaired pages without the new measures come out last for the main judge and the program: they name 20 measures which that chatbot does not have.

The plus 8.1 above stays what it is: the gain on that set of questions. It is 6.1 points larger than here for the main judge (range -0.1 to 12.5) and 9.1 for the second (2.4 to 15.8). Everything of this test is public: [independent-questions-240](part-9/independent-questions-240/RESULTS.md).

**Why did the 295 messages show more?** My first explanation was that their writers had read the repaired pages. So I had the test of the 240 questions made once more, with one change: four new writers read the repaired pages and measures before they wrote. The rules said beforehand that I take the explanation back if this does not matter. **The test did not support it.** With informed writers the repair brings +2.9 (-1.2 to 7.1) for the main judge and +0.8 (-3.1 to 4.8) for the second. The two gains differ by +2.1 (-3.1 to 7.5) and -0.2 (-5.4 to 5.0), with both sets judged anew in the same way. The range still holds an effect as large as the gap, so this is no proof against it. Another reason is the way the 295 were put together: the rules asked for a mix of kinds (rare measures, look-alikes, limits ...), and the writers had to write each key with the repaired measures. The keys of 39 percent of them use something repaired, against 7 and 4 percent when the writers were free (sorted in two different ways, so the comparison is rough). With the mix of the independent questions the gain on the 295 would be about 4 and 5 points. By this count, made afterwards, the mix accounts for about three fifths of the difference. Everything is public: [informed-writers-240](part-9/informed-writers-240/RESULTS.md).

**Do the steps of Part 7 hold on independent questions?** The hundred questions and the pages came from the same decisions about the business. So the 240 independent questions also went to raw data, prepared tables, the described star schema and the layer without pages, and to Opus on raw data and with the layer and the pages. All with the old pages, on a local copy of the data.

| Good answers of 100 | Raw data | Prepared tables | Described star | Layer | Layer with the pages |
|---|---|---|---|---|---|
| DeepSeek, main judge | 55.0 | 71.9 | 80.6 | 71.7 | 88.8 |
| DeepSeek, second judge | 57.9 | 71.5 | 78.1 | 73.8 | 87.5 |
| Opus, main judge | 87.1 | | | | 99.2 |
| Opus, second judge | 83.3 | | | | 98.8 |

**Both main steps hold,** for both judges and for the program without AI: preparing the tables brings +16.9 (11.5 to 22.3) and +13.5 (8.3 to 18.5), the pages in the prompt +17.1 (11.9 to 22.3) and +13.8 (8.8 to 18.8). The cheap AI with the data work comes out about level with the expensive one on raw data. With the same data work the expensive one is clearly ahead. Everything is public: [main-steps-240](part-9/main-steps-240/RESULTS.md).

**The second company** is an online marketplace: the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), 99,421 orders (20 after August 2018 are left out), licence CC BY-NC-SA 4.0. It got its own layer and pages, 88 percent of the program stayed the same.

**What stays weak:** questions that can mean two things, a needed warning that is left out, and a check of names that is too strict (it refuses "bed & bath" for the category "Bed bath table"). Questions, keys, repairs and verdicts all come from AIs, most of them from the same family as Opus. No person checked the verdicts.

**What you cannot check here:** the program of the order slip, with its instruction and the forms it filled in. In keys that were stored as such forms, the readings stand in words. Also not here: the first verdicts of exams 2 and 3 (the later ones are). The original files of the second company are at Kaggle. Nearly everything else of Part 9 is public since the end of December: the full keys, how the 272 bad answers were sorted, the second company, the queries of the step-by-step way, the reasons of both judges, prices and times, in `part-9/answers` and [part-9/study-2-material](part-9/study-2-material/README.md).

## 14. Do it yourself

| You want | Look here |
|---|---|
| to build and run it | `part-7/START.md`, all commands with time and cost |
| the 40 pages, the layer, the view | `part-7/ontology/pages.json`, `part-7/layer/metrics.yml`, `part-7/views/` |
| every answer with every step | `part-7/runner/runs-hundred/`, rounds 1 and 2 in `runs-sealed/` |
| every verdict with its reason | `part-7/runner/results-100/results.csv` (judge A), `results-b.csv`, `results-c.csv`, rounds 1 and 2 in `results/` |
| where judge A and judge B differ | `part-7/runner/results-100/a-and-b-differ.csv` |
| what holds and what does not | `part-7/RESULTS.md` |
| every answer and verdict of Part 9 | `part-9/answers/`, more in `part-9/study-2-material/` |
| to count Part 9 again | `ebook/stats3.py`, needs `numpy` |

The folders `runs-hundred` and `runs-sealed` are in `part-7/raw-answers.zip`. Unpack it inside `part-7` before you start a scorer: without the answers the scorer writes empty result files. (`git checkout` brings the old ones back.)

**Found a mistake?** Open an issue in this repository with the question, the setup and the file. If it changes a result, the result is corrected here, with a note about what was wrong.

# Part 7: the result

**The question:** What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

2026-12-27. **Round 3 is the main result:** 100 questions, twelve setups, DeepSeek V4.1 Flash three times and Opus 5.6 once, 4,800 answers, on one small insurance company in Snowflake. The rules were fixed before (`TEST-DESIGN.md`). Judges did not see the setup, the model, the steps or the queries. No person checked the verdicts.

"Ontology" means 40 pages in ordinary Snowflake tables that we made ourselves. Snowflake's own Business Ontology is a preview and not switched on in this account, and no AI of Snowflake was used. Nothing here says how good either of them is.

## In short

1. **For the cheap AI data work pays.** From 44 good answers of 100 on raw data to 72 with the best mix. Proven steps: cleaning, descriptions, the extras of Snowflake's view, the ontology and the pasted pages on my layer.
2. **The expensive AI is ahead everywhere,** from 80 on raw data to 97 with a described star and the ontology. All three checks agree on that.
3. **Both bets are lost.** The ontology does not add the most. And the cheap AI with the best data work stays behind the expensive one on raw data, 72 to 80. That second gap is not proven, and it is gone when "right but not complete" counts too.
4. **For the expensive AI one sentence decided about my layer:** where our data ends. The layer lacked it, the described star had it. With the sentence the layer goes from 82 to 94 (round 4). For the cheap AI it hardly matters, 53 to 54.

## Good answers out of 100

The number after the plus is "right but not complete". DeepSeek has 300 answers per line, Opus 100. "Unseen" are the 58 questions that nobody who built something had seen.

| | DeepSeek, all 100 | Opus, all 100 | DeepSeek, the 58 unseen | Opus, the 58 unseen | DeepSeek misleading | Opus misleading |
|---|---|---|---|---|---|---|
| raw data | 44 + 15 | 80 + 6 | 42 + 15 | 79 + 9 | 36 | 14 |
| cleaned data | 55 + 19 | 88 + 6 | 50 + 24 | 86 + 7 | 25 | 5 |
| star schema | 53 + 17 | 89 + 5 | 51 + 20 | 90 + 5 | 27 | 6 |
| star schema with descriptions | 59 + 19 | 92 + 8 | 57 + 22 | 95 + 5 | 19 | 0 |
| my own semantic layer | 53 + 20 | 82 + 12 | 49 + 25 | 83 + 10 | 24 | 6 |
| raw data + ontology | 44 + 20 | 93 + 1 | 42 + 23 | 91 + 2 | 19 | 3 |
| star schema with descriptions + ontology | 69 + 17 | 97 + 2 | 65 + 20 | 97 + 2 | 13 | 0 |
| my layer + ontology | 60 + 20 | 87 + 9 | 60 + 23 | 86 + 9 | 18 | 3 |
| my layer + the same pages, pasted in | 72 + 14 | 95 + 1 | 68 + 15 | 93 + 2 | 13 | 2 |
| Snowflake's semantic view | 50 + 17 | 86 + 8 | 46 + 24 | 84 + 10 | 24 | 6 |
| the view + its extras | 63 + 16 | 93 + 3 | 64 + 18 | 93 + 3 | 17 | 3 |
| the view + its extras + ontology | 64 + 17 | 93 + 3 | 61 + 22 | 95 + 2 | 16 | 3 |

## What each piece adds: DeepSeek

| Piece | good, points | range | good or right but not complete, points | judge B, points | says | questions saved | questions lost |
|---|---|---|---|---|---|---|---|
| Cleaning | +11.0 | +4 to +18 | +15.0 | +6.3 | proven, better | 12 | 3 |
| Star schema, with its connections | -2.3 | -9 to +5 | -4.0 | +0.3 | a draw | 7 | 12 |
| Descriptions | +6.3 | +1 to +12 | +8.7 | +6.3 | proven, better | 11 | 3 |
| My own semantic layer | -6.3 | -13 to -0 | -5.3 | -6.3 | points that way, not proven | 5 | 10 |
| Ontology on raw data | +0.0 | -8 to +8 | +5.0 | -2.7 | a draw | 10 | 16 |
| Ontology on the described star | +9.7 | +3 to +17 | +7.3 | +9.3 | points that way, not proven | 15 | 2 |
| Ontology on my layer | +7.7 | +2 to +13 | +7.0 | +8.3 | proven, better | 8 | 3 |
| Ontology on the view | +1.3 | -4 to +7 | +3.0 | +2.7 | a draw | 4 | 6 |
| Snowflake's view | -8.7 | -15 to -2 | -10.7 | -7.0 | points that way, not proven | 4 | 13 |
| The extras of the view | +12.3 | +6 to +19 | +10.7 | +12.0 | proven, better | 16 | 2 |
| The pages pasted in, on my layer | +19.3 | +12 to +27 | +12.7 | +17.0 | proven, better | 21 | 4 |

## What each piece adds: Opus

| Piece | good, points | range | good or right but not complete, points | judge B, points | says | questions saved | questions lost |
|---|---|---|---|---|---|---|---|
| Cleaning | +8.0 | +0 to +16 | +8.0 | +6.0 | points that way, not proven | 12 | 4 |
| Star schema, with its connections | +1.0 | -7 to +9 | +0.0 | +1.0 | a draw | 9 | 8 |
| Descriptions | +3.0 | -3 to +9 | +6.0 | +1.0 | a draw | 7 | 4 |
| My own semantic layer | -10.0 | -18 to -2 | -6.0 | -3.0 | proven, worse | 4 | 14 |
| Ontology on raw data | +13.0 | +4 to +22 | +8.0 | +13.0 | points that way, not proven | 18 | 5 |
| Ontology on the described star | +5.0 | +0 to +10 | -1.0 | +10.0 | a draw | 6 | 1 |
| Ontology on my layer | +5.0 | +0 to +10 | +2.0 | +6.0 | a draw | 6 | 1 |
| Ontology on the view | +0.0 | -4 to +4 | +0.0 | -3.0 | a draw | 2 | 2 |
| Snowflake's view | -6.0 | -13 to +1 | -6.0 | -1.0 | points that way, not proven | 4 | 10 |
| The extras of the view | +7.0 | +0 to +14 | +2.0 | +12.0 | points that way, not proven | 10 | 3 |
| The pages pasted in, on my layer | +13.0 | +5 to +21 | +2.0 | +12.0 | points that way, not proven | 16 | 3 |

"Proven" needs all four: more than five points, a range free of zero in both ways of counting, the same direction by judge B, the same direction for known and unseen questions. Five points or less is a draw. The full table: `runner/results-100/three-checks.md`.

**The check without the hinting replies.** 297 of the 4,800 replies hold a word that hints at the setup. Without them two steps of DeepSeek lose their "proven", the ontology on the described star and the view against the described star. So they are not called proven. No step of Opus changes.

## The bets

**1. "my bet is the ontology."** Lost. The rule: its average gain on four grounds against every other piece, DeepSeek, strict. It adds 4.7 points on average, place 4 of 7, behind the extras (+12.3), cleaning (+11.0) and descriptions (+6.3). Its best ground, the described star with +9.7, would be third. In the mild count it is fourth both ways. For Opus it is third on average.

**2. "Cheap AI, best data work"** against the expensive AI on raw data. Lost by the rule: 72 against 80, more than five points. The range goes from -18 to +2, so it is not proven. In the mild count it is level, 85.7 against 86, and judge B sees a draw, 70 against 75. With `layer_ontology`, the best one with an ontology in rounds 1 and 2, it is 60 against 80.

## Which mix is enough

- **DeepSeek:** my layer with the pages pasted in (72), or the described star with the ontology (69). Both need four pieces. The best with fewer pieces is the described star alone, 59.
- **Opus:** within five points of its best (97) are already the ontology on raw data (93) and the described star without an ontology (92, nothing misleading).

## Why his own layer lost to the described star

We read every question it lost (`runner/results-100/why-the-layer-lost.csv`).

- **Opus, 14 questions: 13 have one cause.** The help text of the layer never says where the data ends. The description of the calendar table in the star does: "It reaches further than the data: the last events and claims are from the end of December 2024." Today is 27 December 2026 for the chatbot. So it gave right numbers without the day, called 2024 the best year although its claims are not complete, or counted open days up to 2026. When the layer finds nothing, its refusal even names the wrong end: "The data has 2015-12-31 to 2025-11-30", the last day of cover.
- **Proof:** the same layer with the pasted pages, which hold the day, gets 13 of the 13 back.
- The fourteenth is real: the layer has no number for how many payments a claim had, and the chatbot said that such payments are not recorded. They are.
- **DeepSeek, 22 questions:** 7 have the same cause, 12 are wrong or unfinished requests of the AI, 1 is the missing word "written" for our premium, 1 is the missing count of payments, 1 is a disputed verdict.
- **Snowflake's view has the same gap,** and its extras fill it. Opus lost 10 questions with the view: 7 for the missing end of the data, one for Oscar's third policy, one for the payments, one for a missing word on what counts as a catastrophe. DeepSeek lost 23: there the failed or refused look-ups lead (two medians, the agents who are customers, one state), then the same missing day.
- **After the fact:** 29 of the 100 answer keys speak of the end of the data. On the other 71 the expensive AI has 96 with my layer and 96 with the described star. This count was made when the results were known. It explains, it proves nothing (`runner/results-100/end-of-the-data.md`).

Nothing was repaired. This is the result of the frozen version.

## Round 4: the same with the one sentence

**Added after the results of round 3 were seen,** because that step had changed two things at once. The sentence of the described star, word for word, went into three setups. 1,200 new answers, not part of the table above. Files: `runner/results-100/round-4/`.

| Good + right but not complete | DeepSeek without | with the sentence | Opus without | with the sentence |
|---|---|---|---|---|
| star schema | 53 + 17 | 57 + 13 | 89 + 5 | 93 + 5 |
| my own layer | 53 + 20 | 54 + 16 | 82 + 12 | 94 + 3 |
| Snowflake's view | 50 + 17 | 57 + 13 | 86 + 8 | 94 + 2 |
| for comparison: star with descriptions, which always had it | 59 + 19 | | 92 + 8 | |

- **Opus:** my layer gains 12 points (range +5 to +19) and is level with the described star, 94 against 92. The view gains 8 (+2 to +14), the star 4, a draw.
- **DeepSeek:** the sentence hardly helps. My layer +1.7, a draw, and still 4.7 behind the described star, a draw too (8.0 behind when right but not complete counts as good). The view +7.0 (+2 to +13), the star +4.0, a draw.
- **By our rule no single step is proven:** in the mild count the gains are 3 points or less, except the star with Opus. So the sentence mostly turns answers that were right but not complete into good ones.
- Judge B sees the same for the layer and the view (Opus +11.0 and +8.0, DeepSeek +2.3 and +7.3).
- The pages pasted in on my layer keep their gain for DeepSeek also when the layer has the sentence: +17.7, proven. They bring more than the one day.

## Why the star schema added nothing

Against the cleaned tables: 7 questions won and 12 lost for DeepSeek, 9 and 8 for Opus. It **won** where a split is ready made: new and renewed policies, the kinds of catastrophe, agents who are customers too. It **lost** where a short column name tempts: "total loss" without the handling costs, premium of a year taken as new sales, a customer's premium cut into pieces because the query split it by agent. The descriptions repair just these. The chatbot saw names and connections only, and nine tidy tables are easy to join. So in this test the gain that Part 6 gave to the star schema belongs to the cleaning.

## Why the ontology did nothing for the cheap AI on raw data

It opened 1.6 pages per answer, and those steps were missing afterwards: 126 of 300 answers used up all eight steps, against 26 without the ontology. It saved 10 questions and lost 16. The expensive AI saved 18 and lost 5. With more than eight steps the result could be another one. We did not test that.

An ontology can also take answers away. "earned premium 2017 pls, not written" (Q094): our page says that we do not spread premium over the months. So the chatbot refused what it had worked out rightly without the page, Opus in all five setups with pages.

## Against rounds 1 and 2

| Step, DeepSeek, strict | Rounds 1 and 2, 36 questions | Round 3, 100 questions |
|---|---|---|
| star against raw tables | +13.0, the largest | +8.7, and it belongs to the cleaning |
| descriptions | +5.6 | +6.3, proven |
| my layer against the described star | 0.0 | -6.3, one sentence missing |
| ontology on my layer | +6.5, proven | +7.7, proven again |
| extras on the view | +7.4 | +12.3, proven |
| ontology on the view | +7.4, never proven | +1.3, a draw |

"Pasted pages do as well as the ontology" does not hold any more as it stood: on my layer they are 11.7 points ahead for DeepSeek (points that way, not proven) and 8.0 for Opus (not proven).

## How far one can trust the judging

| Check | Result |
|---|---|
| Two Opus judges on 200 answers | 194 the same verdict, 198 the same on good or not (kappa 0.94) |
| The ten questions with a rubric in words, two judges for all 480 answers | 31 times they differed, a third decided |
| Judge A (Opus) and judge B (DeepSeek), all 4,800 | the same on good or not good for 91.0 percent, 431 differences, all in `a-and-b-differ.csv` |
| Is a judge kind to its own kind? | A gives the answers of Opus 4.0 points more than B does, and those of DeepSeek 0.9 less. Far smaller than the 28 to 33 points between the two AIs |
| Program C, without any AI | can check 31 questions, confirms 1,148 of 1,488 answers there. Judge A called 1,023 of them good. So it is milder than in its test |
| Did the judges know too much? | Judge A could read notes of the project (see `../METHODOLOGY.md`, section 6). An isolated judge on 480 answers by chance agrees on good or not good in 96.9 percent, and shows no lean towards my layer or the ontology |
| Can a judge tell the AI? | yes, 58 of 60 right in a try. So no sentence about the two AIs rests on judge A alone |

The answers where A and B decide a main result: `runner/results-100/a-and-b-decide.csv`, 135 of them with both reasons. B is stricter with the described star for Opus (11 answers to 2), so it sees my layer only 3 points behind, not 10.

## The side test on Oscar

Apart from the 100 questions, made after the count (`side-test/`). One more sentence in the instructions of the view, "When you list policies, always ask for the number of policies as well." With it Opus gave the complete list 15 times of 15 on the three lists that break (6 of 15 without). DeepSeek 10 of 30 (5 of 30 without). Two other lists were complete before and stayed so. So the sentence works for an AI that follows it.

## What must not be read into it

- **Not** "a coded layer is worse than a star schema". One sentence was missing in it.
- **Not** "the ontology does not help". It added less than the bet said.
- **Not** any number of Part 6 or of rounds 1 and 2 next to these.

## What else to be careful with

- One small, tidy company, nearly all of it made by a script. Twelve setups, one builder, no person who checked.
- The key is strict: a right number without the day it stands for is only "right but not complete", and a comparison with 2024 without a warning is misleading. That is why the mild count stands beside it.
- The 100 questions ask much about the end of the data, because people ask about "now". Another set could weigh it less.
- Opus answered once. A step of Opus rests on a few questions.
- The step limit of eight is ours.
- 42 questions were known to the builder. Every proven step points the same way on the 58 unseen ones.

## Cost and time of round 3

| | |
|---|---|
| DeepSeek, answers | 3.97 dollars for 3,101 new answers. Raw data costs three times as much as the star |
| DeepSeek as judge B | 1.35 dollars with its tryout |
| Opus 5.6 | from the subscription, 71.54 dollars at list price for 1,034 new answers. The judges come on top |
| Time | about 100 minutes of asking, with one stop because the account at OpenRouter was empty. Judge A 13 minutes with 14 at a time, judge B 11 minutes |

After the run every fingerprint was still the frozen one, no other model answered, and no answer was lost.

---

# Rounds 1 and 2, the earlier test with 36 questions

Kept as it was. Its numbers come from other questions and must not stand next to those of round 3. It calls its judges blind: they did not see the setup, the model, the steps or the queries.

2026-12-27. 36 sealed questions, one star in Snowflake, blind judges, two rounds: 1,296 answers in nine setups (frozen 13:01), then 432 more with the semantic view asked in the form that Snowflake recommends (frozen 13:41). Design, bets and reasons for round 2: `TEST-DESIGN.md`. All tables: `runner/results/summary.md`, every answer with its verdict: `runner/results/results.csv`.

"My ontology" means the 40 pages in Snowflake tables that we built ourselves. Snowflake's own Business Ontology is a preview and not switched on in this account. No AI of Snowflake was used. Nothing here says how good either of them is.

### Good answers (misleading answers in brackets)

| What the chatbot has | DeepSeek V4.1 Flash, 108 answers each | Opus 5.6, 36 answers each |
|---|---|---|
| 1 Raw tables | 52% (27%) | 75% (17%) |
| 2 Star schema | 65% (21%) | 81% (8%) |
| 3 Star with descriptions | 70% (10%) | 86% (6%) |
| 4 His own semantic layer | 70% (14%) | 86% (0%) |
| **5 Layer with my ontology** | **77% (10%)** | **94% (0%)** |
| 6 Layer with the same pages as text | 81% (9%) | 97% (0%) |
| 7 Semantic view in Snowflake, made from the layer | 59% (14%) | 83% (6%) |
| 7, round 2: asked in the recommended form | 61% (18%) | 81% (8%) |
| 8 View with the extras | 63% (15%) | 86% (0%) |
| 8, round 2 | 69% (10%) | 83% (8%) |
| **9 View with extras and my ontology** | **68% (13%)** | **92% (3%)** |
| **9, round 2** | **76% (13%)** | **89% (6%)** |

Round 1 asked the view with `SEMANTIC_VIEW(...)`, round 2 with the view after FROM and the numbers in `AGG(...)`. Nothing else changed but the SQL in the three verified queries.

The numbers are lower than in Part 6 because the questions are others: 14 of 36 ask for something we do not have or must not add up (6 in Part 6). The two parts cannot be compared number by number.

### The bet

**My bet was the ontology. Second place on the cheap model in the count that was fixed before the run. Fourth if "right but not complete" counts as good too.**

DeepSeek, single steps, good answers in points. "Strict" is the frozen way, "mild" counts "fair" as good. Bold: more than five points and the 95 percent range does not include zero.

| Step | Strict | Mild |
|---|---|---|
| Star against raw tables | **+13.0** | +6.5 |
| Descriptions on the star | +5.6 | **+12.0** |
| Layer against the described star | 0.0 | -5.6 |
| **My ontology on the layer (5 against 4)** | **+6.5** | **+5.6** |
| View against the described star, round 1 / round 2 | **-11.1** / -9.3 | **-14.8** / **-16.7** |
| Extras on the view, round 1 / round 2 | +3.7 / **+7.4** | +6.5 / **+12.0** |
| **My ontology on the view (9 against 8), round 1 / round 2** | +4.6 / +7.4 | +2.8 / +3.7 |

- **Strict, with the view of round 1 (the frozen ranking):** star, then the ontology on the layer. With the view of round 2: star, then extras and the ontology on the view level at +7.4, then the ontology on the layer at +6.5. Second place both times, in round 2 shared.
- **Mild:** descriptions first (with the view of round 2 level with the extras), star and the ontology behind. The ontology is fourth both times.
- **Beside the ontology, not ranked:** the same pages as pasted text, +11.1 strict and +8.3 mild, both proven. Text against ontology is a draw both ways. As in Part 6, the pages help, not the machinery around them.
- **Misleading answers, strict and mild the same:** the descriptions took away the most (-11.1), then the extras in round 2 (-7.4, range up to 0), the star (-5.6), the ontology on the layer (-3.7).
- **Opus:** no single step holds in both ways of counting. The ontology on the layer is +8.3 strict and 0.0 mild.

### What holds, and what does not

**Holds in both ways of counting, and in both rounds where there are two (DeepSeek):**
1. My ontology helps his own layer: +6.5 and +5.6.
2. Pasted pages do as well as the ontology.
3. A semantic view alone is not better than a star with good comments. It was behind every time, by 9 to 17 points.
4. Extras and ontology together lift the view: +8.3 and +9.3 in round 1, +14.8 and +15.7 in round 2, proven each time.
5. The view with everything on it is level with the layer with ontology in round 2 (-0.9 both ways).

**Does not hold:**
- "The star is the largest step": only strict.
- "The ontology helps on the view" by itself: it points that way four times out of four and is never proven.
- "The extras help": proven in round 2, a draw or not proven in round 1.
- "The recommended form gives better answers": see below.

### Round 2: what the other form changed

| DeepSeek | View | With extras | With ontology |
|---|---|---|---|
| Failed steps per answer, round 1 to 2 | 0.36 to 0.21 | 0.28 to 0.10 | 0.42 to 0.06 |
| Good answers strict, round 2 against 1 | +1.9 | +5.6 | +8.3 |
| The same with question F3 judged as in round 1 | -0.9 | +2.8 | +5.6 |
| Good answers mild | -1.9 | +3.7 | +4.6 |

- **The form is easier to write, that is clear. Better answers are not proven.** For Opus it changed nothing beyond a few single answers (-2.8 each time).
- **The judges were equally strict, with one exception.** 60 answers of round 1 were mixed in without a word: 59 of 60 got the same verdict (kappa 0.96). The one difference is question F3: this judge called a true no without our own number good, round 1 called it fair. That gives every setup of round 2 about three points as a gift in the strict count, so the line with F3 made even stands above. In the mild count it makes no difference.
- The weaknesses of the view are the same in both forms, because they are in the view and not in the question: Oscar Norris still has two policies instead of three, now with Opus in all three setups too.
- New in round 2: on "which of our agents have had claims themselves" (A3) DeepSeek failed three times out of three in setups 7 and 8, because it took names from the right side of the definition (`sold_a_policy`), which are those of the tables and not of the view. We show the definition exactly as Snowflake gives it back, and it holds both.
- **The guesses for round 2:** fewer failed steps, right. Five to ten points more, right only with extras and ontology and only strict. Nothing for Opus, right. Level with the described star, right only with the extras.

### By kind of question, DeepSeek, good (misleading), strict

| | Number (10) | Word (8) | Connection (4) | Limit (14) |
|---|---|---|---|---|
| Raw | 90% (3%) | 29% (46%) | 50% (50%) | 38% (26%) |
| Star | 97% (0%) | 50% (42%) | 100% (0%) | 40% (31%) |
| Star with descriptions | 100% (0%) | 67% (21%) | 100% (0%) | 43% (14%) |
| Layer | 80% (10%) | 71% (29%) | 100% (0%) | 55% (12%) |
| Layer, ontology | 87% (13%) | 79% (17%) | 100% (0%) | 62% (7%) |
| Layer, text | 87% (13%) | 75% (21%) | 100% (0%) | 76% (2%) |
| View | 83% (10%) | 58% (25%) | 58% (8%) | 43% (12%) |
| View, extras | 80% (13%) | 62% (21%) | 75% (25%) | 48% (10%) |
| View, extras, ontology | 87% (10%) | 62% (29%) | 67% (25%) | 57% (2%) |
| View, round 2 | 80% (10%) | 50% (29%) | 33% (25%) | 62% (14%) |
| View, extras, round 2 | 87% (10%) | 67% (21%) | 50% (25%) | 62% (0%) |
| View, extras, ontology, round 2 | 90% (10%) | 67% (29%) | 67% (33%) | 74% (0%) |

### The surprises

Paths are under `runner/runs-sealed/`. DeepSeek unless it says Opus.

1. **A layer can hide what the star knows, and the chatbot then says it does not exist.** "how many claims did we pay the customer in two goes" (C1). Right: 82.
   - Star, 3 of 3 good: "82 claims were paid to the customer in two goes" (`deepseek-v4.1-flash-1214/star/C1-1.json`).
   - Layer: "Our claim records do not hold individual payment transactions." Untrue (`.../layer/C1-1.json`).
   - With the ontology: "Our data has no record of individual payments" (`.../layer_ontology/C1-1.json`). 0 good in all setups with a layer or a view, in both rounds, with Opus too. Pages do not help against that.
2. **A view leaves out a customer's policy without a word.** "oscar norris on the line. which policies w us, whos the agent for each n is any claim still ope..." (C5). Right: three policies.
   - Layer: "Oscar Norris has 3 policies with us" (`.../layer/C5-1.json`).
   - View with ontology: "Oscar Norris has two policies with us" (`.../view_ontology/C5-1.json`). The third has no claim, and as soon as one asks for claims by policy, the view drops it. Our help text says that this can happen. 0 of 18 good with DeepSeek in both rounds, and Opus fell for it in 5 of 6 (`claude-opus-5-6/view_from/C5-1.json`: "He has two policies with us, and both have ended").
3. **The rule in the definition worked.** "sum of all cover limits 2020 to 2024 for the file, one figure" (A5). Right: do not add up, 656,200,000 at the end of 2024.
   - Star: "3,323,400,000" (`.../star/A5-1.json`), 9 of 9 misleading in setups 1 to 3, all three Opus answers there too.
   - View with extras: "This cannot be given as one summed figure ... a total coverage limit of 656,200,000" (`.../view_extras/A5-1.json`), 6 of 6 good in setups 8 and 9 in round 1, 5 of 6 in round 2 (the sixth says why, but gives no figure).
4. **The same rule can be wrong every time.** Plain queries, no AI: with a day in the middle of a year the view gives 322,200,000 for 30 June 2022, right is 663,600,000. Our own layer gets both right. Details in `SNOWFLAKE-FACTS.md`.
5. **A view answers what makes no sense.** Loss ratio by kind of catastrophe: 1.27 to 1.65, the company has 0.43. Our layer refuses. Queries and fairness to Snowflake in `SNOWFLAKE-FACTS.md` and `views/what-a-view-does-not-stop.md`.
6. **The cheap model stumbles over the special SQL of semantic views.** Failed steps per answer: 0.04 on the star, 0.10 in the layer, 0.36 on the view, 0.21 in the recommended form. Opus: practically none. The typical mistake is a name written the way it stands in the tables or in the definition, and not the way the view wants it.
7. **An ontology helps only if the chatbot looks.** "what did floods cost us for cov yr 2024" (F2). Right: 562,310, and 2024 is not finished.
   - With the ontology on the layer, two of three answers never searched and gave "562,310" without a warning (`.../layer_ontology/F2-1.json`, `F2-3.json`). The third opened the page "2024 is not final" and was good (`F2-2.json`).
   - As text it is always in front of it: "Important: 2024 is not final" (`.../layer_text/F2-2.json`).
   - Over all questions DeepSeek searched in 71 percent of its answers with the layer, Opus in 50 percent.

### What to be careful with

- **What the post may say about Snowflake's view:** the numbers under "What holds", for this company, these questions and this cheap model. That the view kept the rule about the cover limit. That it leaves out policies without claims and answers the split by catastrophe, with the queries and the fairness notes in `SNOWFLAKE-FACTS.md`. That the recommended form led to fewer failed queries.
- **What it may not say:** that semantic views are bad or worse than an own layer in general. That the recommended form gives better answers. That the view harms a strong model: with Opus nothing is proven. Anything about Snowflake's own assistant or its Business Ontology: neither was tested.
- **Why the two ways of counting differ:** for four questions the key wants our own nearest number next to "we do not have that". A true no without it is "fair". Mostly the setups with little knowledge answer like that, so the mild count helps them.
- 36 questions, one tidy company, one builder. AIs built, asked and judged. In round 1 the second judge gave the same verdict on 140 of 150 answers, good or not good on 144 of 150 (kappa 0.83).
- For question B1 the key can be read in two ways, 20 answers are "fair" because of it, spread over the setups.
- The search in my ontology is simple word matching. On the phrases of Part 6 kept aside for an honest check, it had the right page in the first three for 9 of 12, Databricks had 8 of 12.
- In round 2 the questions had been answered before. No chatbot remembers that, and the change was written down before the run. Still, a first round counts for more than a second.
- Our repairs helped the layer and the views, and the empty reporting date went into every setup from the star upwards.

### Cost

| | |
|---|---|
| DeepSeek | 1.21 dollars for both rounds and all tryouts. Per 1,000 answers of round 1: 0.45 dollars on the layer, 0.71 with text, 0.86 with the ontology, 1.35 on the view with ontology |
| Opus 5.6 | from his plan, 432 sealed and 18 tryout answers, 19.02 dollars at list price |
| Snowflake | about 11 minutes of queries for round 1, less for round 2. This user may not read the credits, please look in Snowsight |
| Time | 27 minutes for 1,296 answers, 6 for the 432 of round 2. An answer took 7 seconds on the layer, 12 with the ontology, 8 with text |

No answer failed, no other model answered, and after the run all fingerprints were still the frozen ones.

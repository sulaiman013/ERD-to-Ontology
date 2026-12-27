# The same 100 questions on Microsoft Fabric: the result

**The question:** What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

2026-12-27, 23:50 to 2026-12-28, 02:29. 100 questions, twelve setups, DeepSeek V4.1 Flash three times and Opus 5.6 once: 4,800 answers, none missing. The rules were fixed before (`TEST-DESIGN.md`). The main count is judge A, a fresh Opus that got nothing but the brief, the key and the replies. Judge B is DeepSeek, program C is not an AI. No person checked the verdicts. Every answer with its verdict: `runner/results-100/results.csv`.

"Ontology" means the ontology of Fabric IQ, with the same 40 pages in it as on the other platforms: 10 things, 39 properties, 10 relationships, 27 rules. "The platform's own model" is a semantic model of Power BI here, asked in DAX. On Snowflake it is the semantic view, on Databricks the metric views. **No AI of Microsoft was used, so nothing here says how good Copilot or a Fabric data agent is.**

## In short

1. **The pattern holds on a third platform.** Data work pays for the cheap AI: from 40 good answers of 100 on raw data to 70 with the best mix. The expensive one starts at 82 and reaches 95.
2. **The ontology helps the cheap AI, and here it is proven on two grounds:** +9 on my layer and +8 on raw data. On the described star +10 points that way, on the platform's model +4 is a draw. The mean is +8.0. On Snowflake it is +4.7 and on Databricks +3.8, and differences of this size between platforms can be chance.
3. **The same pages pasted into the prompt bring 18 points on my layer.** Such a gain is proven on all three platforms. The pasted pages are 9 points ahead of the ontology to search in, which points that way.
4. **Cleaning brings the cheap AI +15, proven.** It is the largest single step on the way to the ontology.
5. **For the expensive AI the descriptions are the one proven step,** +11, from 84 to 95. The ontology on top of them adds nothing. On raw data the ontology alone brings it from 82 to 92, which points that way and is not proven.
6. **One sentence on where the data ends lifts the expensive AI in all three setups it was added to,** from between 84 and 88 to between 91 and 94. Each gain points that way, none is proven. For the cheap AI only the star gains, 6 points, which points that way. The other two are draws.

Words: good, right but not complete, no help, misleading. In the tables the first number is good, after the plus: right but not complete. Five points or less is a draw. "Proven" needs all four conditions of `../part-7/TEST-DESIGN.md`: more than five points, a range free of zero, judge B in the same direction, and known and unseen questions in the same direction.

**The judges were as strict as on Snowflake:** 92 answers from there were mixed in without a word, and 93.5 percent got the same good or not good (the limit was 90). So the good answers may be compared. **Not the misleading ones:** judge A finds 5.4 points more of them for DeepSeek here than on Snowflake, judge B 0.3 fewer. So that is the judge, not the answers.

## Good answers out of 100

DeepSeek:

|  | Fabric | Snowflake | Databricks | Fabric misleading | Snowflake misleading | Databricks misleading |
| --- | --- | --- | --- | --- | --- | --- |
| raw data | 40 + 11 | 44 + 15 | 43 + 14 | 42 | 36 | 41 |
| cleaned data | 55 + 15 | 55 + 19 | 53 + 13 | 28 | 25 | 32 |
| star schema | 52 + 10 | 53 + 17 | 55 + 16 | 35 | 27 | 28 |
| star schema with descriptions | 55 + 16 | 59 + 19 | 58 + 16 | 26 | 19 | 25 |
| my own semantic layer | 52 + 16 | 53 + 20 | 51 + 16 | 30 | 24 | 29 |
| raw data + ontology | 49 + 13 | 44 + 20 | 46 + 14 | 25 | 19 | 33 |
| star with descriptions + ontology | 65 + 12 | 69 + 17 | 62 + 16 | 20 | 13 | 20 |
| my layer + ontology | 61 + 18 | 60 + 20 | 56 + 20 | 19 | 18 | 21 |
| my layer + the pages, pasted in | 70 + 10 | 72 + 14 | 67 + 13 | 16 | 13 | 18 |
| the platform's own model | 58 + 15 | 50 + 17 | 56 + 15 | 24 | 24 | 28 |
| the platform's model + its extras | 57 + 11 | 63 + 16 | 59 + 13 | 30 | 17 | 26 |
| the platform's model + extras + ontology | 62 + 14 | 64 + 17 | 62 + 15 | 20 | 16 | 21 |

Opus:

|  | Fabric | Snowflake | Databricks | Fabric misleading | Snowflake misleading | Databricks misleading |
| --- | --- | --- | --- | --- | --- | --- |
| raw data | 82 + 6 | 80 + 6 | 81 + 4 | 12 | 14 | 15 |
| cleaned data | 89 + 2 | 88 + 6 | 91 + 2 | 9 | 5 | 6 |
| star schema | 84 + 6 | 89 + 5 | 87 + 8 | 10 | 6 | 5 |
| star schema with descriptions | 95 + 3 | 92 + 8 | 93 + 5 | 2 | 0 | 2 |
| my own semantic layer | 85 + 8 | 82 + 12 | 84 + 10 | 7 | 6 | 6 |
| raw data + ontology | 92 + 2 | 93 + 1 | 90 + 2 | 1 | 3 | 6 |
| star with descriptions + ontology | 95 + 3 | 97 + 2 | 96 + 1 | 1 | 0 | 2 |
| my layer + ontology | 84 + 8 | 87 + 9 | 87 + 7 | 7 | 3 | 4 |
| my layer + the pages, pasted in | 95 + 2 | 95 + 1 | 94 + 3 | 1 | 2 | 1 |
| the platform's own model | 88 + 6 | 86 + 8 | 86 + 8 | 6 | 6 | 6 |
| the platform's model + its extras | 83 + 8 | 93 + 3 | 87 + 5 | 8 | 3 | 8 |
| the platform's model + extras + ontology | 88 + 7 | 93 + 3 | 89 + 5 | 4 | 3 | 5 |

58 questions are unseen: nobody who built something had seen them before the test. 42 are known from earlier parts of the series. Good on Fabric:

|  | DeepSeek unseen | known | Opus unseen | known |
| --- | --- | --- | --- | --- |
| raw data | 37 | 45 | 84 | 79 |
| cleaned data | 51 | 61 | 90 | 88 |
| star schema | 50 | 56 | 83 | 86 |
| star schema with descriptions | 51 | 61 | 97 | 93 |
| my own semantic layer | 48 | 58 | 84 | 86 |
| raw data + ontology | 47 | 51 | 90 | 95 |
| star with descriptions + ontology | 64 | 67 | 95 | 95 |
| my layer + ontology | 56 | 68 | 84 | 83 |
| my layer + the pages, pasted in | 64 | 79 | 93 | 98 |
| the platform's own model | 52 | 67 | 90 | 86 |
| the platform's model + its extras | 54 | 62 | 83 | 83 |
| the platform's model + extras + ontology | 61 | 63 | 86 | 90 |

## What each piece adds, DeepSeek

| Piece | good | good or right but not complete | judge B, strict / mild | says | saved / lost | Snowflake | Databricks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +15.0 (+9 to +21) | +18.3 (+12 to +25) | +13.7 / +13.7 | proven, better | 19 / 3 | +11.0, proven, better | +10.3, points that way, not proven |
| Star schema, with its connections | -3.0 (-9 to +3) | -7.3 (-13 to -1) | -3.3 / -4.3 | a draw | 6 / 14 | -2.3, a draw | +1.3, a draw |
| Descriptions | +2.7 (-2 to +8) | +8.7 (+3 to +14) | +1.3 / +4.3 | a draw | 9 / 6 | +6.3, proven, better | +3.7, a draw |
| My own semantic layer | -3.0 (-10 to +3) | -3.0 (-10 to +4) | -1.3 / +2.3 | a draw | 7 / 12 | -6.3, points that way, not proven | -7.0, proven, worse |
| Ontology on raw data | +8.3 (+1 to +16) | +10.0 (+2 to +18) | +7.0 / +11.0 | proven, better | 16 / 11 | 0.0, a draw | +3.3, a draw |
| Ontology on the described star | +10.3 (+3 to +18) | +5.7 (-1 to +13) | +15.7 / +12.3 | points that way, not proven | 15 / 4 | +9.7, points that way, not proven | +3.7, a draw |
| Ontology on my layer | +9.0 (+3 to +16) | +11.0 (+5 to +18) | +8.0 / +9.3 | proven, better | 14 / 5 | +7.7, proven, better | +4.7, a draw |
| Ontology on the platform's model | +4.3 (-2 to +11) | +7.3 (+1 to +14) | +4.3 / +4.3 | a draw | 11 / 7 | +1.3, a draw | +3.7, a draw |
| The platform's model | +3.3 (-3 to +10) | +2.0 (-5 to +9) | +7.0 / +7.3 | a draw | 13 / 7 | -8.7, points that way, not proven | -2.7, a draw |
| Its extras | -1.0 (-7 to +5) | -5.3 (-11 to 0) | -3.0 / -1.7 | a draw | 6 / 8 | +12.3, proven, better | +3.0, a draw |
| The pages pasted in, on my layer | +18.3 (+11 to +26) | +12.3 (+5 to +20) | +16.3 / +13.0 | proven, better | 25 / 4 | +19.3, proven, better | +15.7, proven, better |
| Searching instead of pasting | -9.3 (-16 to -3) | -1.3 (-8 to +5) | -8.3 / -3.7 | points that way, not proven | 4 / 16 | -11.7, points that way, not proven | -11.0, points that way, not proven |

In brackets: the range that holds 95 percent of the results when the 100 questions are drawn again 10,000 times. A question is saved when at least two of the three tries are good with the piece, and were not without it. "Searching instead of pasting" compares the ontology on my layer with the same pages pasted in. What is missing for "proven" stands in `runner/results-100/three-checks.md`.

The ontology over the four grounds, on average: Fabric +8.0, Snowflake +4.7, Databricks +3.8.

## What each piece adds, Opus

| Piece | good | good or right but not complete | judge B, strict / mild | says | saved / lost | Snowflake | Databricks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +7.0 (0 to +14) | +3.0 (-5 to +11) | +5.0 / 0.0 | points that way, not proven | 10 / 3 | +8.0, points that way, not proven | +10.0, points that way, not proven |
| Star schema, with its connections | -5.0 (-13 to +3) | -1.0 (-8 to +6) | 0.0 / +4.0 | a draw | 7 / 12 | +1.0, a draw | -4.0, a draw |
| Descriptions | +11.0 (+5 to +17) | +8.0 (+3 to +14) | +6.0 / +7.0 | proven, better | 11 / 0 | +3.0, a draw | +6.0, points that way, not proven |
| My own semantic layer | -10.0 (-17 to -3) | -5.0 (-11 to +1) | +1.0 / +5.0 | points that way, not proven | 2 / 12 | -10.0, proven, worse | -9.0, points that way, not proven |
| Ontology on raw data | +10.0 (+2 to +18) | +6.0 (-2 to +14) | +12.0 / +12.0 | points that way, not proven | 15 / 5 | +13.0, points that way, not proven | +9.0, points that way, not proven |
| Ontology on the described star | 0.0 (-4 to +4) | 0.0 (-4 to +4) | +8.0 / +6.0 | a draw | 2 / 2 | +5.0, a draw | +3.0, a draw |
| Ontology on my layer | -1.0 (-6 to +4) | -1.0 (-6 to +3) | 0.0 / -5.0 | a draw | 3 / 4 | +5.0, a draw | +3.0, a draw |
| Ontology on the platform's model | +5.0 (-1 to +12) | +4.0 (-2 to +10) | -2.0 / -1.0 | a draw | 8 / 3 | 0.0, a draw | +2.0, a draw |
| The platform's model | -7.0 (-14 to -1) | -4.0 (-10 to +1) | -1.0 / 0.0 | points that way, not proven | 2 / 9 | -6.0, points that way, not proven | -7.0, points that way, not proven |
| Its extras | -5.0 (-10 to -1) | -3.0 (-8 to +1) | +4.0 / +2.0 | a draw | 0 / 5 | +7.0, points that way, not proven | +1.0, a draw |
| The pages pasted in, on my layer | +10.0 (+3 to +18) | +4.0 (-1 to +10) | +10.0 / +2.0 | points that way, not proven | 13 / 3 | +13.0, points that way, not proven | +10.0, points that way, not proven |
| Searching instead of pasting | -11.0 (-19 to -4) | -5.0 (-10 to 0) | -10.0 / -7.0 | points that way, not proven | 2 / 13 | -8.0, points that way, not proven | -7.0, points that way, not proven |

Opus answered once, so a saved question is one answer. The ontology over the four grounds, on average: Fabric +3.5, Snowflake +5.8, Databricks +4.2.

## How far may two platforms differ by chance?

`layer` and `layer_text` have the same prompt, layer and data on every platform. What they differ by is chance, the judge and the day.

| Good, judge A | DeepSeek, minus Snowflake | DeepSeek, minus Databricks | Opus, minus Snowflake | Opus, minus Databricks |
|---|---|---|---|---|
| `layer` | -0.7 | +0.7 | +3.0 | +1.0 |
| `layer_text` | -1.7 | +3.3 | 0.0 | +1.0 |

Between Snowflake and Databricks the same two setups were up to five points apart. **So up to five points between two platforms mean nothing.**

Fabric minus Snowflake:

|  | DeepSeek, judge A | DeepSeek, judge B | Opus, judge A | Opus, judge B |
| --- | --- | --- | --- | --- |
| raw data | -3.7 (-9 to +1) | -3.0 | +2.0 (-5 to +9) | -2.0 |
| cleaned data | +0.3 (-5 to +6) | +4.3 | +1.0 (-4 to +6) | -3.0 |
| star schema | -0.3 (-6 to +5) | +0.7 | -5.0 (-11 to +1) | -4.0 |
| star schema with descriptions | -4.0 (-9 to +1) | -4.3 | +3.0 (-1 to +8) | +1.0 |
| my own semantic layer | -0.7 (-5 to +3) | +0.7 | +3.0 (0 to +7) | +5.0 |
| raw data + ontology | +4.7 (-3 to +12) | +6.7 | -1.0 (-6 to +4) | -3.0 |
| star with descriptions + ontology | -3.3 (-9 to +2) | +2.0 | -2.0 (-5 to 0) | -1.0 |
| my layer + ontology | +0.7 (-5 to +7) | +0.3 | -3.0 (-8 to +1) | -1.0 |
| my layer + the pages, pasted in | -1.7 (-6 to +3) | 0.0 | 0.0 (0 to 0) | +3.0 |
| the platform's own model | +8.0 (+2 to +14) | +9.7 | +2.0 (-3 to +7) | +1.0 |
| the platform's model + its extras | -5.3 (-12 to +1) | -5.3 | -10.0 (-18 to -3) | -7.0 |
| the platform's model + extras + ontology | -2.3 (-8 to +3) | -3.7 | -5.0 (-11 to +1) | -6.0 |

Fabric minus Databricks:

|  | DeepSeek, judge A | DeepSeek, judge B | Opus, judge A | Opus, judge B |
| --- | --- | --- | --- | --- |
| raw data | -2.7 (-8 to +3) | -4.0 | +1.0 (-5 to +8) | -4.0 |
| cleaned data | +2.0 (-4 to +8) | +0.7 | -2.0 (-7 to +3) | -5.0 |
| star schema | -2.3 (-9 to +4) | -3.7 | -3.0 (-8 to +2) | -2.0 |
| star schema with descriptions | -3.3 (-9 to +2) | -3.0 | +2.0 (-3 to +7) | +2.0 |
| my own semantic layer | +0.7 (-4 to +5) | 0.0 | +1.0 (-3 to +5) | +1.0 |
| raw data + ontology | +2.3 (-5 to +9) | +2.0 | +2.0 (-5 to +9) | -3.0 |
| star with descriptions + ontology | +3.3 (-2 to +9) | +4.7 | -1.0 (-3 to 0) | -2.0 |
| my layer + ontology | +5.0 (-1 to +11) | +1.7 | -3.0 (-8 to +2) | +1.0 |
| my layer + the pages, pasted in | +3.3 (-2 to +9) | -2.0 | +1.0 (0 to +3) | +3.0 |
| the platform's own model | +2.7 (-3 to +8) | +3.0 | +2.0 (-3 to +7) | -5.0 |
| the platform's model + its extras | -1.3 (-6 to +3) | -3.3 | -4.0 (-10 to +2) | 0.0 |
| the platform's model + extras + ontology | -0.7 (-6 to +5) | -2.7 | -1.0 (-7 to +5) | -1.0 |

More than five points, with both judges in the same direction, are only these, all against Snowflake: the platform's own model for DeepSeek (+8.0, judge B +9.7), and the model with its extras for DeepSeek (-5.3, judge B -5.3) and for Opus (-10.0, judge B -7.0). Against Databricks there is none.

## What Fabric's own model does differently

1. **Alone it is level with the described star for DeepSeek** (+3.3, a draw), as the metric views of Databricks were. Snowflake's view was 8.7 behind.
2. **Its extras add nothing:** -1.0 for DeepSeek and -5.0 for Opus, both a draw. On Snowflake +12.3, proven, and +7.0. Snowflake's extras hold instructions, and one of them says where the data ends. Here the extras are other names for the same thing and one percent format. Power BI has a place for instructions too, but it is a preview made for Copilot, so it was left out.
3. **A policy without a claim is found most of the time.** Oscar Norris (question 12) has three policies, one of them without a claim. With the platform's model the third one is named in 9 of 12 answers on Fabric, 12 of 12 on Databricks and 0 of 12 on Snowflake. The reason: in DAX a row disappears when its number is empty. Who asks for the claims of each policy loses the policy without one. Who asks for its premium keeps it.
4. **The cover limit on a day is exact, and that did not help.** DAX can hold the rule of my layer as it is written. The models on the other two platforms go by the year. "If every property we insure in New Orleans was a total loss" (question 69): 46,200,000 is right and stands in all 12 answers here, against 10 on Snowflake and 8 on Databricks. But DeepSeek often puts the 206 policies ever sold beside it, where 62 are meant, and that is misleading. On the five questions about cover limits 35 of 60 answers were good here, 46 on Snowflake and 46 on Databricks.
5. **DAX costs the cheap AI more failed queries than T-SQL:** 0.15 for each answer, against 0.05 on the described star. Snowflake's view has 0.22, the metric views of Databricks 0.01. It still ends level with the star.
6. **It answers what it should refuse.** The loss ratio by catastrophe makes no sense, because premium has no catastrophe. Power BI gives a number without a warning (`model/weak-points.md`).

## T-SQL on raw data

The raw tables hold text only, as they came. T-SQL does not add up text by itself. 298 of the 453 failed queries on raw data, with and without the ontology, were this one mistake. DeepSeek needed 0.67 failed queries for each answer on raw data here, 0.51 on Snowflake and 0.13 on Databricks. After cleaning it is 0.11.

## The 27 questions whose right answer is a no

The kind "limit": a no, a warning or a question back. 9 known, 18 unseen. In the approved bank from the start.

DeepSeek, good / misleading:

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 30 / 53 | 33 / 41 | 33 / 46 |
| cleaned data | 41 / 41 | 36 / 38 | 31 / 47 |
| star schema | 38 / 47 | 37 / 38 | 40 / 41 |
| star schema with descriptions | 38 / 35 | 48 / 26 | 40 / 38 |
| my own semantic layer | 41 / 33 | 43 / 26 | 44 / 31 |
| raw data + ontology | 49 / 27 | 43 / 21 | 33 / 37 |
| star with descriptions + ontology | 53 / 27 | 58 / 15 | 47 / 27 |
| my layer + ontology | 57 / 16 | 64 / 11 | 54 / 19 |
| my layer + the pages, pasted in | 68 / 15 | 69 / 9 | 60 / 17 |
| the platform's own model | 48 / 27 | 43 / 28 | 49 / 31 |
| the platform's model + its extras | 47 / 33 | 64 / 12 | 47 / 33 |
| the platform's model + extras + ontology | 57 / 21 | 65 / 6 | 63 / 17 |

Opus, good / misleading:

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 74 / 11 | 74 / 19 | 70 / 22 |
| cleaned data | 81 / 19 | 78 / 7 | 85 / 11 |
| star schema | 74 / 19 | 78 / 19 | 74 / 19 |
| star schema with descriptions | 89 / 4 | 85 / 0 | 85 / 7 |
| my own semantic layer | 78 / 15 | 74 / 11 | 78 / 11 |
| raw data + ontology | 89 / 0 | 89 / 7 | 89 / 4 |
| star with descriptions + ontology | 89 / 4 | 96 / 0 | 93 / 7 |
| my layer + ontology | 85 / 7 | 85 / 4 | 89 / 4 |
| my layer + the pages, pasted in | 93 / 0 | 93 / 4 | 93 / 0 |
| the platform's own model | 81 / 11 | 81 / 11 | 89 / 7 |
| the platform's model + its extras | 78 / 15 | 93 / 0 | 85 / 11 |
| the platform's model + extras + ontology | 89 / 7 | 93 / 0 | 89 / 7 |

What the ontology adds on these 27 and on the other 73, DeepSeek:

| Step | questions | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- | --- |
| Ontology on my layer | limit | +16.0 (+2 to +32), proven, better | +21.0 (+10 to +33), proven, better | +9.9 (-5 to +25), points that way, not proven |
| Ontology on my layer | all others | +6.4 (0 to +13), points that way, not proven | +2.7 (-3 to +9), a draw | +2.7 (-3 to +8), a draw |
| The pages pasted in, on my layer | limit | +27.2 (+11 to +44), proven, better | +25.9 (+14 to +40), proven, better | +16.0 (+2 to +31), proven, better |
| The pages pasted in, on my layer | all others | +15.1 (+7 to +23), proven, better | +16.9 (+8 to +26), proven, better | +15.5 (+6 to +25), proven, better |
| Ontology on the described star | limit | +14.8 (+1 to +30), points that way, not proven | +9.9 (-1 to +22), points that way, not proven | +7.4 (-1 to +19), points that way, not proven |
| Ontology on the described star | all others | +8.7 (0 to +17), points that way, not proven | +9.6 (+2 to +18), points that way, not proven | +2.3 (-6 to +11), a draw |
| Ontology on raw data | limit | +19.8 (+4 to +36), proven, better | +9.9 (-4 to +25), points that way, not proven | 0.0 (-14 to +14), a draw |
| Ontology on raw data | all others | +4.1 (-4 to +12), a draw | -3.7 (-13 to +5), a draw | +4.6 (-5 to +14), a draw |
| Ontology on the platform's model | limit | +9.9 (-6 to +26), points that way, not proven | +1.2 (-11 to +14), a draw | +16.0 (+4 to +30), proven, better |
| Ontology on the platform's model | all others | +2.3 (-5 to +9), a draw | +1.4 (-5 to +8), a draw | -0.9 (-7 to +6), a draw |

**On my layer the ontology teaches the cheap AI to say no, and it is proven here as on Snowflake.** On Databricks it points that way. Pasted in, the same pages do it on all three platforms.

By kind of question, DeepSeek, good, Fabric (Snowflake, Databricks):

|  | number 28 | word 31 | connection 14 | limit 27 |
| --- | --- | --- | --- | --- |
| raw data | 67 (67, 67) | 34 (35, 33) | 21 (38, 36) | 30 (33, 33) |
| cleaned data | 76 (73, 75) | 53 (60, 53) | 48 (45, 55) | 41 (36, 31) |
| star schema | 73 (69, 74) | 43 (47, 45) | 60 (62, 67) | 38 (37, 40) |
| star schema with descriptions | 76 (73, 80) | 51 (55, 53) | 55 (62, 64) | 38 (48, 40) |
| my own semantic layer | 67 (67, 63) | 48 (46, 48) | 52 (57, 48) | 41 (43, 44) |
| raw data + ontology | 55 (56, 62) | 53 (42, 48) | 26 (26, 36) | 49 (43, 33) |
| star with descriptions + ontology | 83 (79, 79) | 59 (62, 57) | 67 (83, 69) | 53 (58, 47) |
| my layer + ontology | 70 (69, 71) | 57 (51, 47) | 60 (57, 48) | 57 (64, 54) |
| my layer + the pages, pasted in | 88 (85, 79) | 62 (67, 63) | 57 (64, 64) | 68 (69, 60) |
| the platform's own model | 71 (63, 71) | 59 (45, 43) | 50 (50, 64) | 48 (43, 49) |
| the platform's model + its extras | 73 (67, 71) | 53 (60, 56) | 57 (57, 62) | 47 (64, 47) |
| the platform's model + extras + ontology | 70 (65, 67) | 59 (61, 61) | 60 (64, 55) | 57 (65, 63) |

## One more sentence, both AIs

A round of its own, its numbers never go into the table above. It was planned and frozen before the first answer on Fabric. "It reaches further than the data: the last events and claims are from the end of December 2024." The described star always had this sentence in the description of its calendar. The other three got it once, each in its note on the calendar. 1,200 new answers, judged by fresh judges: 88 of 89 answers of the twelve that were mixed in got the same good or not good, so equally strict.

DeepSeek:

| Good + right but not complete / misleading | without | with the sentence | says | Snowflake | Databricks |
|---|---|---|---|---|---|
| star schema | 52 + 10 / 35 | 58 + 13 / 28 | +6.0 (0 to +12), points that way | 53 to 57, a draw | 55 to 55, a draw |
| my own semantic layer | 52 + 16 / 30 | 54 + 14 / 30 | +2.3 (-3 to +7), a draw | 53 to 54, a draw | 51 to 56, a draw |
| the platform's own model | 58 + 15 / 24 | 58 + 14 / 25 | 0.0 (-5 to +5), a draw | 50 to 57, points that way | 56 to 57, a draw |
| for comparison: star with descriptions, which always had it | 55 + 16 / 26 | | | 59 | 58 |

Opus:

| Good + right but not complete / misleading | without | with the sentence | says | Snowflake | Databricks |
|---|---|---|---|---|---|
| star schema | 84 + 6 / 10 | 94 + 2 / 4 | +10.0 (+3 to +17), points that way | 89 to 93, a draw | 87 to 92, a draw |
| my own semantic layer | 85 + 8 / 7 | 91 + 7 / 1 | +6.0 (-1 to +13), points that way | 82 to 94, points that way | 84 to 92, points that way |
| the platform's own model | 88 + 6 / 6 | 94 + 5 / 1 | +6.0 (+1 to +12), points that way | 86 to 94, points that way | 86 to 95, points that way |
| for comparison: star with descriptions, which always had it | 95 + 3 / 2 | | | 92 | 93 |

- **The expensive AI uses the sentence, as on the other platforms.** All three setups go up, to 91 or 94. By our rule each points that way and none is proven.
- **The cheap AI gains little from it.** The star goes up by 6, which points that way. The layer is a draw and the platform's model does not move.
- **With the sentence my layer is level with the described star for both AIs:** 54 against 55 for DeepSeek, 91 against 95 for Opus, both a draw.
- **For the cheap AI one sentence does not replace the ontology.** On my layer the ontology is 6.7 ahead of the sentence (61 and 54), which points that way, as on Snowflake (60 and 54). On Databricks they were level. The pages pasted in are 16 ahead, proven.
- **For the expensive AI it is the other way round.** On my layer the one sentence is better than the whole ontology: 91 against 84, proven here. On Snowflake it was 94 against 87, which points that way, on Databricks 92 against 87, a draw.

Source: `runner/results-100/round-4/round-4.md`, every answer with its verdict in `results.csv` beside it.

## Where the gain comes from: the end of the data

29 questions need to know where the data ends. This split was made after the results of Snowflake were counted, so it explains and proves nothing.

DeepSeek, good, the 29 / the other 71:

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 16 / 50 | 15 / 56 | 20 / 53 |
| cleaned data | 25 / 68 | 24 / 68 | 25 / 65 |
| star schema | 20 / 66 | 17 / 67 | 22 / 68 |
| star schema with descriptions | 23 / 68 | 25 / 73 | 29 / 70 |
| my own semantic layer | 20 / 65 | 16 / 68 | 16 / 66 |
| raw data + ontology | 29 / 57 | 28 / 51 | 34 / 51 |
| star with descriptions + ontology | 43 / 75 | 47 / 77 | 47 / 68 |
| my layer + ontology | 46 / 67 | 32 / 72 | 36 / 64 |
| my layer + the pages, pasted in | 63 / 73 | 64 / 75 | 62 / 69 |
| the platform's own model | 22 / 73 | 14 / 65 | 23 / 69 |
| the platform's model + its extras | 26 / 70 | 39 / 72 | 24 / 73 |
| the platform's model + extras + ontology | 36 / 72 | 45 / 72 | 34 / 74 |

Opus, good, the 29 / the other 71:

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 72 / 86 | 76 / 82 | 72 / 85 |
| cleaned data | 79 / 93 | 79 / 92 | 79 / 96 |
| star schema | 66 / 92 | 76 / 94 | 66 / 96 |
| star schema with descriptions | 90 / 97 | 83 / 96 | 83 / 97 |
| my own semantic layer | 59 / 96 | 48 / 96 | 52 / 97 |
| raw data + ontology | 93 / 92 | 90 / 94 | 90 / 90 |
| star with descriptions + ontology | 93 / 96 | 97 / 97 | 93 / 97 |
| my layer + ontology | 69 / 90 | 69 / 94 | 72 / 93 |
| my layer + the pages, pasted in | 97 / 94 | 97 / 94 | 97 / 93 |
| the platform's own model | 66 / 97 | 66 / 94 | 62 / 96 |
| the platform's model + its extras | 62 / 92 | 93 / 93 | 69 / 94 |
| the platform's model + extras + ontology | 69 / 96 | 90 / 94 | 76 / 94 |

- **The ontology on my layer brings DeepSeek +26.4 on the 29 and +1.9 on the others.**
- **My layer is behind the described star for Opus by 10 points,** which points that way. On the 29 it is 59 against 90, on the others 96 against 97. The descriptions of the star say where the data ends, my layer does not. With the sentence it is 91 against 95, a draw.

## Where the ontology helps and where it hurts

- **"only the ones over 50k please"** (question 4). Three claims are meant. With the described star all four answers found one, because they added up the damage only. With the ontology all four name all three, because it says what belongs to a total loss.
- **Where a year is cut off.** Renewals in 2024 (question 40), Texas this year against last (88), premium and loss ratio by year (51): with my layer none of the twelve answers was good and all twelve were misleading. With the ontology eleven of twelve are good. It says where the data ends, and which years cannot be compared.
- **"earned premium 2017 pls, not written"** (question 94). With the described star two of four answers were good. With the ontology none was, on any of the three platforms: our page says "there is no earned premium", and the chatbot stops there, although it can be worked out from the days of cover. That is a fault of our page and not of the product.

## Price in cents, steps, time

|  | DeepSeek, one answer | DeepSeek, one good answer | DeepSeek, steps | DeepSeek, used all eight | DeepSeek, failed steps | DeepSeek, seconds (median) | Opus, one answer | Opus, one good answer | Opus, steps | Opus, used all eight | Opus, failed steps | Opus, seconds (median) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| raw data | 0.24 | 0.59 | 4.6 | 30 | 0.67 | 23 | 10.95 | 13.35 | 3.1 | 0 | 0.32 | 21 |
| cleaned data | 0.10 | 0.18 | 3.2 | 4 | 0.11 | 11 | 5.70 | 6.40 | 2.6 | 0 | 0.01 | 15 |
| star schema | 0.08 | 0.16 | 2.9 | 1 | 0.08 | 9 | 4.82 | 5.74 | 2.3 | 0 | 0.02 | 11 |
| star schema with descriptions | 0.06 | 0.11 | 2.5 | 2 | 0.05 | 7 | 4.16 | 4.38 | 2.1 | 0 | 0.00 | 11 |
| my own semantic layer | 0.07 | 0.13 | 2.5 | 1 | 0.09 | 7 | 3.37 | 3.97 | 2.2 | 0 | 0.07 | 10 |
| raw data + ontology | 0.32 | 0.66 | 6.4 | 129 | 0.56 | 32 | 16.57 | 18.01 | 5.5 | 11 | 0.50 | 25 |
| star with descriptions + ontology | 0.11 | 0.17 | 4.1 | 10 | 0.06 | 11 | 7.16 | 7.54 | 3.6 | 0 | 0.00 | 15 |
| my layer + ontology | 0.10 | 0.17 | 4.0 | 10 | 0.07 | 10 | 6.38 | 7.59 | 3.4 | 1 | 0.05 | 13 |
| my layer + the pages, pasted in | 0.07 | 0.10 | 2.4 | 0 | 0.06 | 7 | 4.23 | 4.45 | 2.2 | 1 | 0.06 | 10 |
| the platform's own model | 0.16 | 0.27 | 2.7 | 1 | 0.15 | 10 | 3.92 | 4.45 | 2.1 | 0 | 0.03 | 10 |
| the platform's model + its extras | 0.14 | 0.24 | 2.8 | 0 | 0.16 | 10 | 4.32 | 5.20 | 2.1 | 0 | 0.03 | 10 |
| the platform's model + extras + ontology | 0.18 | 0.29 | 4.4 | 20 | 0.14 | 16 | 6.67 | 7.58 | 3.1 | 1 | 0.01 | 13 |

DeepSeek: paid at OpenRouter, 4.89 dollars for its 3,600 answers. Opus: list price, it ran on a subscription. What Fabric itself would cost is not in it. With the ontology on raw data DeepSeek used up all eight steps in 129 of 300 answers.

Failed queries for each answer, DeepSeek:

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 0.67 | 0.51 | 0.13 |
| cleaned data | 0.11 | 0.04 | 0.05 |
| star schema | 0.08 | 0.05 | 0.07 |
| star schema with descriptions | 0.05 | 0.02 | 0.06 |
| my own semantic layer | 0.09 | 0.09 | 0.11 |
| raw data + ontology | 0.56 | 0.50 | 0.05 |
| star with descriptions + ontology | 0.06 | 0.03 | 0.03 |
| my layer + ontology | 0.07 | 0.06 | 0.07 |
| my layer + the pages, pasted in | 0.06 | 0.05 | 0.05 |
| the platform's own model | 0.15 | 0.22 | 0.01 |
| the platform's model + its extras | 0.16 | 0.09 | 0.01 |
| the platform's model + extras + ontology | 0.14 | 0.10 | 0.02 |

## How the ontology was used

|  | AI | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- | --- |
| raw data + ontology | DeepSeek | 98%, 1.8, 1.5 | 96%, 1.8, 1.6 | 97%, 2.4, 1.3 |
| raw data + ontology | Opus | 98%, 1.1, 1.6 | 98%, 1.1, 1.7 | 98%, 1.5, 1.3 |
| star with descriptions + ontology | DeepSeek | 82%, 1.1, 0.6 | 81%, 1.1, 0.7 | 83%, 1.3, 0.8 |
| star with descriptions + ontology | Opus | 75%, 0.8, 0.7 | 78%, 0.8, 0.7 | 74%, 0.9, 0.7 |
| my layer + ontology | DeepSeek | 74%, 1.0, 0.7 | 75%, 1.0, 0.7 | 70%, 1.1, 0.6 |
| my layer + ontology | Opus | 64%, 0.7, 0.6 | 65%, 0.7, 0.5 | 63%, 0.7, 0.5 |
| the platform's model + extras + ontology | DeepSeek | 79%, 1.1, 0.8 | 71%, 0.9, 0.6 | 68%, 1.0, 0.6 |
| the platform's model + extras + ontology | Opus | 52%, 0.5, 0.4 | 45%, 0.5, 0.4 | 49%, 0.6, 0.3 |

**Fabric has no search in an ontology without an AI of Microsoft.** So the search is a small program of ours, by the rule of Snowflake: the same words always bring the same list, up to ten of 45 entries. It searches the words that Fabric gave back, which were read once before the run and stayed the same. Of 1,400 entries that a chatbot opened, 266 stood at place four or later in its list (`runner/searches-runs-hundred.csv`). A search on Databricks shows three at most. Whether that cost answers there was not tested. This test therefore says nothing about Microsoft's own way of asking an ontology.

## The three checks side by side

DeepSeek / Opus, good answers in percent. A: Opus as judge. B: DeepSeek as judge. C: a program, only the 31 questions it can check, so a floor.

|  | A | B | C |
| --- | --- | --- | --- |
| raw data | 40 / 82 | 44 / 73 | 65 / 90 |
| cleaned data | 55 / 89 | 57 / 78 | 74 / 84 |
| star schema | 52 / 84 | 54 / 78 | 73 / 87 |
| star schema with descriptions | 55 / 95 | 55 / 84 | 85 / 77 |
| my own semantic layer | 52 / 85 | 54 / 85 | 74 / 87 |
| raw data + ontology | 49 / 92 | 51 / 85 | 59 / 90 |
| star with descriptions + ontology | 65 / 95 | 71 / 92 | 85 / 90 |
| my layer + ontology | 61 / 84 | 62 / 85 | 72 / 87 |
| my layer + the pages, pasted in | 70 / 95 | 70 / 95 | 80 / 90 |
| the platform's own model | 58 / 88 | 62 / 83 | 83 / 90 |
| the platform's model + its extras | 57 / 83 | 59 / 87 | 81 / 90 |
| the platform's model + extras + ontology | 62 / 88 | 64 / 85 | 73 / 94 |

A and B say the same on good or not good for 89.2 percent of all answers. 200 answers got a second judge of kind A: 186 the same on good or not good.

## Why the two AIs are not compared here

Our rule from before the test: a sentence on the distance between DeepSeek and Opus needs all three checks. They must point the same way over all twelve setups, and in no setup may two of them contradict each other by more than five points each.

Over all twelve they agree: Opus is ahead by 31.9 (A), 25.5 (B) and 12.9 (C). But with the described star judge A sees Opus 40.0 ahead and program C sees it 7.5 behind. **So this page draws no conclusion from the distance between the two, although both stand in the tables.** What a piece of work adds is always counted within one AI.

## Which questions were saved and lost

| Piece | AI | saved | lost |
| --- | --- | --- | --- |
| Cleaning | DeepSeek | 002 007 008 014 015 018 020 036 038 045 050 053 057 065 068 073 086 094 099 | 028 031 054 |
| Cleaning | Opus | 005 038 040 043 045 050 055 057 074 079 | 029 034 093 |
| Star schema, with its connections | DeepSeek | 031 054 055 074 078 079 | 001 002 009 014 018 027 038 045 073 080 085 088 093 099 |
| Star schema, with its connections | Opus | 029 035 051 060 092 093 098 | 003 004 005 010 012 014 037 040 042 043 062 067 |
| Descriptions | DeepSeek | 001 023 027 038 045 080 085 088 099 | 044 054 078 079 094 097 |
| Descriptions | Opus | 003 010 012 014 034 037 040 042 062 067 099 |  |
| My own semantic layer | DeepSeek | 004 005 018 037 044 078 093 | 001 013 019 023 036 053 061 076 080 085 088 099 |
| My own semantic layer | Opus | 004 005 | 001 003 012 015 040 051 054 062 077 088 096 099 |
| Ontology on raw data | DeepSeek | 002 004 005 021 034 036 038 040 045 057 062 065 067 074 078 090 | 016 019 025 032 054 058 075 076 093 097 100 |
| Ontology on raw data | Opus | 005 035 038 040 045 050 051 057 060 074 079 087 092 098 099 | 003 041 046 080 094 |
| Ontology on the described star | DeepSeek | 002 004 005 006 014 028 034 040 044 051 069 072 073 078 093 | 061 065 071 085 |
| Ontology on the described star | Opus | 004 005 | 060 094 |
| Ontology on my layer | DeepSeek | 014 019 028 034 036 040 051 054 056 069 080 088 090 099 | 007 018 026 033 037 |
| Ontology on my layer | Opus | 040 054 088 | 022 042 061 094 |
| Ontology on the platform's model | DeepSeek | 002 008 021 028 051 074 080 085 088 090 099 | 005 037 047 053 059 061 071 |
| Ontology on the platform's model | Opus | 001 015 026 040 042 051 088 092 | 054 061 094 |
| The platform's model | DeepSeek | 004 005 014 018 028 042 044 047 063 078 092 093 097 | 036 053 061 068 080 088 099 |
| The platform's model | Opus | 004 005 | 001 003 012 040 051 077 088 096 099 |
| Its extras | DeepSeek | 034 036 037 053 061 068 | 008 018 026 028 074 076 085 097 |
| Its extras | Opus |  | 015 026 042 062 092 |
| The pages pasted in, on my layer | DeepSeek | 003 006 014 019 021 028 034 035 039 040 051 053 054 062 067 069 076 077 080 085 088 090 092 098 099 | 018 030 032 037 |
| The pages pasted in, on my layer | Opus | 003 012 015 039 040 051 054 062 077 087 088 096 099 | 018 060 094 |
| Searching instead of pasting | DeepSeek | 030 032 036 056 | 003 006 007 021 026 033 035 039 053 062 067 076 077 085 092 098 |
| Searching instead of pasting | Opus | 018 060 | 003 012 015 022 039 042 051 061 062 077 087 096 099 |

## What is different by nature

| | Snowflake | Databricks | Fabric |
|---|---|---|---|
| Tables are asked in | Snowflake SQL | Databricks SQL | T-SQL, capitals count in names |
| The platform's own model | one semantic view, SQL | three metric views, SQL | one semantic model, DAX |
| Its extras | other names, formats, instructions | other names, display names, formats | other names, one format |
| The ontology | our 40 pages in tables | their product, 40 pages | their product: things, properties, relationships and rules |
| The words in it | the 40 pages | the 40 pages | every sentence of the 40 pages, and 13 percent more that such an ontology needs |
| A search shows | up to ten entries | up to three | up to ten |

The same everywhere, letter for letter: questions, data, my layer, the 40 pages, the descriptions, the loop with at most eight steps, the brief and the programs of the judges.

## What must not be read into it

- **"Fabric is better or worse than Snowflake or Databricks."** Up to five points are chance, and the chatbot is ours on all three.
- **"The ontology of Fabric is the best of the three."** +8.0, +4.7 and +3.8 on average are too close. It also has another form and 13 percent more words.
- **"This is how good Copilot, a data agent or Fabric's own search is."** None of them took part.
- **"An ontology always helps."** For the expensive AI it added nothing on the described star and on my layer.
- **"More misleading answers on Fabric."** That is the judge.
- **"A coded semantic layer is worse than a star schema."** For DeepSeek it is a draw here, and for Opus see the round with one more sentence.
- **"Opus is so many points better than DeepSeek."** See above.
- **Any number of the first test in `../part-6` beside these.** Those were 36 other questions, another layer and another star.

## Fixed before the first answer

Everything was frozen at 23:50, before the first answer: 76 files with their fingerprints (`runner/FROZEN.json`). In `TEST-DESIGN.md` stood before:

- **Known and unseen questions** are shown apart. A sentence needs the same direction in both.
- **The 27 questions of the kind "limit"** are shown apart from all others. The kind was set by the author of the questions, not by us.
- **"Proven"** has one definition for all platforms and all steps. Five points or less is a draw. Everything between is "points that way, not proven".
- **Questions about cover on a day** are named one by one for the platform's model, because it is exact here and not on the others.
- **Failed queries** are counted for each setup, because T-SQL and DAX are other languages.
- **The round with one more sentence** is a round of its own, for both AIs. Its numbers never go into the table of the twelve.

**What the builder knew.** The questions, the results and the texts of the other platforms stayed closed until the twelve setups were counted. Three things were known before: one result of Databricks that stood in the task (how many good answers DeepSeek gave in three setups around the ontology), some names of files of its judges, and the weak points of the other platforms. Nothing was built differently because of them.

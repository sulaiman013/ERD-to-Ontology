# The same 100 questions on Databricks: the result

**The question:** What does each piece of data work add to a chatbot on company data, alone and mixed, for a cheap and an expensive AI?

2026-12-27, 18:38 to 21:13. 100 questions, twelve setups, DeepSeek V4.1 Flash three times and Opus 5.6 once: 4,800 answers, no error. The rules were fixed before (`TEST-DESIGN.md`). The main count is judge A, a fresh Opus that got nothing but the brief, the key and the replies. Judge B is DeepSeek, program C is not an AI. No person checked the verdicts. Every answer with its verdict: `runner/results-100/results.csv`.

"Ontology" means the ontology of Databricks, with 40 pages of ours in it. No AI of Databricks was used, so nothing here says how good Genie is.

## In short

1. **The pattern of Snowflake repeats,** with other tables, another ontology and another model of the platform.
2. **For the cheap AI data work pays,** from 43 good answers of 100 on raw data to 67 with the best mix. The expensive one starts at 81 and reaches 96.
3. **Proven as single steps for the cheap AI:** the pages pasted in on my layer, +16, and my layer against the described star, 7 less. The second one is one missing sentence: where the data ends. With it the expensive AI goes from 84 to 92 and the cheap one from 51 to 56, and both are level with the described star. For the cheap one the gain is a draw by our rule.
4. **Cleaning brings about 10 for both,** more than any other step on the way to the ontology. It points that way, it is not proven here.
5. **The ontology brings the cheap AI 3 to 5 more on all four grounds.** By our rule each of them is a draw.

Words: good, right but not complete, no help, misleading. In the tables the first number is good, after the plus: right but not complete. Five points or less is a draw. "Proven" needs all four conditions of `../part-7/TEST-DESIGN.md`. "The platform's own model" is the metric views on Databricks and the semantic view on Snowflake.

**The judges were as strict as on Snowflake:** 92 answers from there were mixed in without a word, and 94.6 percent got the same good or not good (the limit was 90). So the good answers may be compared on both platforms. **Not the misleading ones:** judge A finds 5.8 points more of them for DeepSeek here, judge B only 0.9.

## Good answers out of 100

|  | DeepSeek | on Snowflake | Opus | on Snowflake | DeepSeek misleading | on Snowflake | Opus misleading | on Snowflake |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| raw data | 43 + 14 | 44 + 15 | 81 + 4 | 80 + 6 | 41 | 36 | 15 | 14 |
| cleaned data | 53 + 13 | 55 + 19 | 91 + 2 | 88 + 6 | 32 | 25 | 6 | 5 |
| star schema | 55 + 16 | 53 + 17 | 87 + 8 | 89 + 5 | 28 | 27 | 5 | 6 |
| star schema with descriptions | 58 + 16 | 59 + 19 | 93 + 5 | 92 + 8 | 25 | 19 | 2 | 0 |
| my own semantic layer | 51 + 16 | 53 + 20 | 84 + 10 | 82 + 12 | 29 | 24 | 6 | 6 |
| raw data + ontology | 46 + 14 | 44 + 20 | 90 + 2 | 93 + 1 | 33 | 19 | 6 | 3 |
| star with descriptions + ontology | 62 + 16 | 69 + 17 | 96 + 1 | 97 + 2 | 20 | 13 | 2 | 0 |
| my layer + ontology | 56 + 20 | 60 + 20 | 87 + 7 | 87 + 9 | 21 | 18 | 4 | 3 |
| my layer + the same pages, pasted in | 67 + 13 | 72 + 14 | 94 + 3 | 95 + 1 | 18 | 13 | 1 | 2 |
| the platform's own model | 56 + 15 | 50 + 17 | 86 + 8 | 86 + 8 | 28 | 24 | 6 | 6 |
| the platform's model + its extras | 59 + 13 | 63 + 16 | 87 + 5 | 93 + 3 | 26 | 17 | 8 | 3 |
| the platform's model + extras + ontology | 62 + 15 | 64 + 17 | 89 + 5 | 93 + 3 | 21 | 16 | 5 | 3 |

Unseen 58 / known 42, good:

|  | DeepSeek unseen | known | Opus unseen | known |
| --- | --- | --- | --- | --- |
| raw data | 36 | 53 | 83 | 79 |
| cleaned data | 52 | 55 | 88 | 95 |
| star schema | 50 | 61 | 84 | 90 |
| star schema with descriptions | 54 | 64 | 93 | 93 |
| my own semantic layer | 47 | 57 | 86 | 81 |
| raw data + ontology | 42 | 52 | 88 | 93 |
| star with descriptions + ontology | 56 | 71 | 97 | 95 |
| my layer + ontology | 53 | 60 | 84 | 90 |
| my layer + the same pages, pasted in | 63 | 72 | 93 | 95 |
| the platform's own model | 51 | 62 | 86 | 86 |
| the platform's model + its extras | 55 | 64 | 88 | 86 |
| the platform's model + extras + ontology | 59 | 67 | 90 | 88 |

## What each piece adds, DeepSeek

| Piece | good | good or right but not complete | judge B, strict / mild | says | questions saved / lost | on Snowflake |
| --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +10.3 (+3 to +17) | +9.3 (+2 to +16) | +9.0 / +7.3 | points that way, not proven | 17 / 9 | +11.0, proven, better |
| Star schema, with its connections | +1.3 (-6 to +9) | +4.0 (-3 to +11) | +1.0 / +2.0 | a draw | 11 / 10 | -2.3, a draw |
| Descriptions | +3.7 (-2 to +10) | +4.0 (-2 to +10) | +0.7 / +3.0 | a draw | 12 / 8 | +6.3, proven, better |
| My own semantic layer | -7.0 (-14 to -0) | -7.0 (-14 to -1) | -4.3 / -0.7 | proven, worse | 5 / 13 | -6.3, points that way, not proven |
| Ontology on raw data | +3.3 (-4 to +11) | +3.0 (-5 to +11) | +1.0 / +6.0 | a draw | 13 / 16 | +0.0, a draw |
| Ontology on the described star | +3.7 (-3 to +10) | +3.7 (-3 to +10) | +8.0 / +10.0 | a draw | 13 / 7 | +9.7, points that way, not proven |
| Ontology on my layer | +4.7 (-1 to +10) | +8.3 (+2 to +15) | +6.3 / +9.3 | a draw | 10 / 3 | +7.7, proven, better |
| Ontology on the platform's model | +3.7 (-2 to +10) | +5.0 (-1 to +11) | +3.7 / +2.3 | a draw | 10 / 6 | +1.3, a draw |
| The platform's model | -2.7 (-10 to +4) | -3.7 (-10 to +3) | +1.0 / +3.3 | a draw | 8 / 12 | -8.7, points that way, not proven |
| Its extras | +3.0 (-2 to +8) | +1.3 (-4 to +6) | +3.3 / +2.3 | a draw | 7 / 2 | +12.3, proven, better |
| The pages pasted in, on my layer | +15.7 (+8 to +24) | +12.7 (+5 to +20) | +18.3 / +16.3 | proven, better | 24 / 4 | +19.3, proven, better |

A question is saved when at least two of the three tries are good with the piece, and were not without it. What is missing for "proven" stands in `runner/results-100/three-checks.md`.

## What each piece adds, Opus

| Piece | good | good or right but not complete | judge B, strict / mild | says | questions saved / lost | on Snowflake |
| --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +10.0 (+3 to +17) | +8.0 (+1 to +16) | +6.0 / +7.0 | points that way, not proven | 12 / 2 | +8.0, points that way, not proven |
| Star schema, with its connections | -4.0 (-11 to +3) | +2.0 (-3 to +8) | -3.0 / -2.0 | a draw | 4 / 8 | +1.0, a draw |
| Descriptions | +6.0 (+0 to +12) | +3.0 (-1 to +8) | +2.0 / +4.0 | points that way, not proven | 8 / 2 | +3.0, a draw |
| My own semantic layer | -9.0 (-16 to -3) | -4.0 (-10 to +1) | +2.0 / +4.0 | points that way, not proven | 2 / 11 | -10.0, proven, worse |
| Ontology on raw data | +9.0 (+0 to +18) | +7.0 (-1 to +16) | +11.0 / +13.0 | points that way, not proven | 15 / 6 | +13.0, points that way, not proven |
| Ontology on the described star | +3.0 (-1 to +7) | -1.0 (-5 to +2) | +12.0 / +8.0 | a draw | 4 / 1 | +5.0, a draw |
| Ontology on my layer | +3.0 (-3 to +9) | +0.0 (-5 to +5) | +0.0 / -2.0 | a draw | 6 / 3 | +5.0, a draw |
| Ontology on the platform's model | +2.0 (-3 to +7) | +2.0 (-3 to +7) | -1.0 / -2.0 | a draw | 4 / 2 | +0.0, a draw |
| The platform's model | -7.0 (-14 to +0) | -4.0 (-9 to +0) | +6.0 / +3.0 | points that way, not proven | 3 / 10 | -6.0, points that way, not proven |
| Its extras | +1.0 (-4 to +6) | -2.0 (-6 to +2) | -1.0 / +2.0 | a draw | 4 / 3 | +7.0, points that way, not proven |
| The pages pasted in, on my layer | +10.0 (+3 to +18) | +3.0 (-1 to +8) | +8.0 / +2.0 | points that way, not proven | 13 / 3 | +13.0, points that way, not proven |

Opus answered once, so a saved question is one answer.

## How far may two platforms differ by chance?

`layer` and `layer_text` have the same prompt, layer and data on both platforms. What they differ by is chance, the judge and the day.

| Databricks minus Snowflake, good | DeepSeek, judge A | DeepSeek, judge B | Opus, judge A | Opus, judge B |
|---|---|---|---|---|
| `layer` | -1.3 | +0.7 | +2.0 | +4.0 |
| `layer_text` | -5.0 (-10 to -1) | +2.0 | -1.0 | 0.0 |

**So up to five points between the platforms mean nothing.** Of the other ten setups two are above that for DeepSeek: the star with ontology (-6.7 by judge A, only -2.7 by judge B) and the metric views (+5.3 by judge A, +6.7 by judge B). Only the second points the same way with both judges.

All setups, Databricks minus Snowflake, judge A:

|  | DeepSeek strict | DeepSeek mild | Opus strict | Opus mild |
| --- | --- | --- | --- | --- |
| raw data | -1.0 (-6 to +4) | -1.7 (-8 to +4) | +1.0 (-4 to +6) | -1.0 (-7 to +5) |
| cleaned data | -1.7 (-7 to +4) | -7.3 (-13 to -2) | +3.0 (-1 to +8) | -1.0 (-5 to +3) |
| star schema | +2.0 (-3 to +8) | +0.7 (-5 to +6) | -2.0 (-7 to +3) | +1.0 (-2 to +5) |
| star schema with descriptions | -0.7 (-6 to +5) | -4.0 (-9 to +1) | +1.0 (-4 to +6) | -2.0 (-5 to +0) |
| my own semantic layer | -1.3 (-6 to +3) | -5.7 (-11 to -0) | +2.0 (-3 to +7) | +0.0 (-4 to +4) |
| raw data + ontology | +2.3 (-5 to +9) | -3.7 (-11 to +4) | -3.0 (-10 to +3) | -2.0 (-8 to +3) |
| star with descriptions + ontology | -6.7 (-13 to -1) | -7.7 (-13 to -2) | -1.0 (-3 to +0) | -2.0 (-5 to +0) |
| my layer + ontology | -4.3 (-10 to +1) | -4.3 (-9 to +0) | +0.0 (-5 to +5) | -2.0 (-7 to +3) |
| my layer + the same pages, pasted in | -5.0 (-10 to -1) | -5.7 (-10 to -1) | -1.0 (-3 to +0) | +1.0 (+0 to +3) |
| the platform's own model | +5.3 (-1 to +11) | +3.0 (-3 to +9) | +0.0 (-4 to +4) | +0.0 (-4 to +4) |
| the platform's model + its extras | -4.0 (-11 to +3) | -6.3 (-14 to +1) | -6.0 (-13 to +1) | -4.0 (-10 to +2) |
| the platform's model + extras + ontology | -1.7 (-6 to +3) | -4.3 (-10 to +2) | -4.0 (-10 to +1) | -2.0 (-7 to +3) |

## What metric views do differently from Snowflake's view

1. **They do not lose a policy without a claim.** Oscar Norris (Q012) has three. With metric views both AIs name all three in all 12 answers, "Policy 31003000697, agent Angela Greer. No claims at all" (`deepseek-v4.1-flash-1214/view_from_extras/Q012-1.json`). On Snowflake all 12 answers missed one. The reason is where a view starts: ours at the year of cover, with the claims joined to it. A view that starts at the claim loses the policy on Databricks too.
2. **Alone they are level with the described star for DeepSeek** (-2.7, a draw). Snowflake's view was 8.7 behind, "points that way".
3. **The extras add next to nothing:** +3.0 for DeepSeek and +1.0 for Opus, both a draw. On Snowflake +12.3, proven, and +7.0. The reason: Snowflake's extras hold instructions, and one of them says where the data ends. A metric view has other names, display names and formats, and no place for an instruction. On the 29 questions that need the end of the data the extras bring +1.1 here (made after the count, it explains and does not prove).
4. **DeepSeek writes the queries well:** 11 of 1,397 failed. It took a name that the view does not have only 5 times. The builder had guessed otherwise.
5. **The same weakness as on Snowflake:** the cover limit of a whole city for one day. "If every property we insure in New Orleans was a total loss" (Q069): "$148,200,000", which adds up policies that ended long ago (`.../view_from/Q069-1.json`). Right: 46,200,000.
6. The loss ratio by catastrophe, which makes no sense, is not answered, because no single view holds both. Not because Databricks knows better (`views/weak-points.md`).

## The 27 questions whose right answer is a no

The kind "limit" in the approved bank: a no, a warning or a question back. 9 known, 18 unseen. The rule was fixed before the first verdict (`RESULTS.md`).

|  | DeepSeek good / misleading | on Snowflake | Opus good / misleading | on Snowflake |
| --- | --- | --- | --- | --- |
| raw data | 33 / 46 | 33 / 41 | 70 / 22 | 74 / 19 |
| cleaned data | 31 / 47 | 36 / 38 | 85 / 11 | 78 / 7 |
| star schema | 40 / 41 | 37 / 38 | 74 / 19 | 78 / 19 |
| star schema with descriptions | 40 / 38 | 48 / 26 | 85 / 7 | 85 / 0 |
| my own semantic layer | 44 / 31 | 43 / 26 | 78 / 11 | 74 / 11 |
| raw data + ontology | 33 / 37 | 43 / 21 | 89 / 4 | 89 / 7 |
| star with descriptions + ontology | 47 / 27 | 58 / 15 | 93 / 7 | 96 / 0 |
| my layer + ontology | 54 / 19 | 64 / 11 | 89 / 4 | 85 / 4 |
| my layer + the same pages, pasted in | 60 / 17 | 69 / 9 | 93 / 0 | 93 / 4 |
| the platform's own model | 49 / 31 | 43 / 28 | 89 / 7 | 81 / 11 |
| the platform's model + its extras | 47 / 33 | 64 / 12 | 85 / 11 | 93 / 0 |
| the platform's model + extras + ontology | 63 / 17 | 65 / 6 | 89 / 7 | 93 / 0 |

| DeepSeek, good on these 27, against the layer alone | Databricks | Snowflake |
|---|---|---|
| **the ontology on the layer** | **+9.9 (-5 to +25), points that way, not proven** | +21.0 (+10 to +33), proven |
| the same pages pasted in | +16.0 (+2 to +31), proven | +25.9 (+14 to +40), proven |

**So the title of the first post, "It Learned to Say No", did not pass its rule here, and the post has another one now.** The pages teach DeepSeek to say no when they lie in front of it: proven on both platforms. When it has to look for them, proven only on Snowflake.

By kind of question, DeepSeek, good, Databricks (Snowflake):

|  | number 28 | word 31 | connection 14 | limit 27 |
| --- | --- | --- | --- | --- |
| raw data | 67 (67) | 33 (35) | 36 (38) | 33 (33) |
| cleaned data | 75 (73) | 53 (60) | 55 (45) | 31 (36) |
| star schema | 74 (69) | 45 (47) | 67 (62) | 40 (37) |
| star schema with descriptions | 80 (73) | 53 (55) | 64 (62) | 40 (48) |
| my own semantic layer | 63 (67) | 48 (46) | 48 (57) | 44 (43) |
| raw data + ontology | 62 (56) | 48 (42) | 36 (26) | 33 (43) |
| star with descriptions + ontology | 79 (79) | 57 (62) | 69 (83) | 47 (58) |
| my layer + ontology | 71 (69) | 47 (51) | 48 (57) | 54 (64) |
| my layer + the same pages, pasted in | 79 (85) | 63 (67) | 64 (64) | 60 (69) |
| the platform's own model | 71 (63) | 43 (45) | 64 (50) | 49 (43) |
| the platform's model + its extras | 71 (67) | 56 (60) | 62 (57) | 47 (64) |
| the platform's model + extras + ontology | 67 (65) | 61 (61) | 55 (64) | 63 (65) |

## One more sentence, both AIs

A round of its own, its numbers never go into the table above. Added after the results of Snowflake were seen. The sentence says where the data ends. In the metric views it begins with "The calendar" instead of "It" and stands three times instead of once.

Opus answered at 21:20 (300 answers). DeepSeek answered after a top-up, at 23:17 (900 answers), and was judged by other fresh judges: 91 of 94 anchors the same, so equally strict. The verdicts on Opus were not touched.

| Good + right but not complete | DeepSeek without | with the sentence | on Snowflake | Opus without | with the sentence | on Snowflake |
|---|---|---|---|---|---|---|
| star schema | 55 + 16 | 55 + 12 | 53 to 57 | 87 + 8 | 92 + 2 | 89 to 93 |
| my own layer | 51 + 16 | 56 + 17 | 53 to 54 | 84 + 10 | 92 + 5 | 82 to 94 |
| the platform's own model | 56 + 15 | 57 + 15 | 50 to 57 | 86 + 8 | 95 + 3 | 86 to 94 |
| for comparison: star with descriptions, which always had it | 58 + 16 | | 59 | 93 + 5 | | 92 |

- **The expensive AI uses the sentence, as on Snowflake.** The layer gains 8 points (+2 to +14), the metric views 9 (+4 to +15). It points that way and is not proven, because the gain is small when right but not complete counts as good.
- **For the cheap AI it changes little, as on Snowflake.** Star +0.7 (-5 to +7), layer +5.0 (0 to +10), metric views +1.3 (-4 to +7). By our rule each is a draw. The layer is the closest to more: judge A sees +5.0 and in the mild count +6.3, judge B only +2.3.
- **With the sentence my layer is level with the described star for both AIs:** 56 against 58 for DeepSeek, 92 against 93 for Opus, both a draw.
- **For DeepSeek the sentence alone does what the whole ontology did on my layer:** 56 and 56. On Snowflake the ontology was 6 points ahead of it (54 and 60, points that way). The pages pasted in stay ahead of both: 67.

Source: `runner/results-100/round-4/round-4.md`, every answer with its verdict in `results.csv` beside it.

## Why the layer is behind the described star again

DeepSeek -7.0, proven. Opus -9.0, points that way. **It is the same one sentence.** On the 29 questions that need the end of the data Opus has 52 with the layer and 83 with the described star. On the other 71 it is 97 and 97. (Made after the count.) With the sentence both AIs are level: Opus 92 and 93, DeepSeek 56 and 58.

The ontology works the same way. On those 29 questions it brings DeepSeek +19.5 on the layer and +18.4 on the described star, on the other 71 nothing (-1.4 and -2.3).

## Price in cents, steps, time

|  | DeepSeek, one answer | one good answer | steps | used all eight | failed steps | seconds | Opus, one answer | one good answer | steps | used all eight | failed steps | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| raw data | 0.28 | 0.65 | 4.4 | 18 | 0.13 | 42 | 10.0 | 12.3 | 2.9 | 0 | 0.01 | 24 |
| cleaned data | 0.12 | 0.22 | 3.2 | 2 | 0.05 | 21 | 5.8 | 6.3 | 2.5 | 0 | 0.00 | 17 |
| star schema | 0.11 | 0.19 | 3.0 | 4 | 0.07 | 18 | 5.1 | 5.9 | 2.3 | 0 | 0.00 | 15 |
| star schema with descriptions | 0.09 | 0.15 | 2.5 | 1 | 0.06 | 15 | 3.9 | 4.2 | 2.1 | 0 | 0.00 | 13 |
| my own semantic layer | 0.06 | 0.12 | 2.4 | 0 | 0.11 | 13 | 3.7 | 4.4 | 2.3 | 1 | 0.09 | 13 |
| raw data + ontology | 0.26 | 0.57 | 6.4 | 121 | 0.05 | 41 | 11.1 | 12.3 | 5.2 | 7 | 0.01 | 29 |
| star with descriptions + ontology | 0.11 | 0.18 | 4.4 | 10 | 0.03 | 19 | 5.6 | 5.9 | 3.6 | 0 | 0.01 | 18 |
| my layer + ontology | 0.09 | 0.17 | 4.1 | 10 | 0.07 | 17 | 4.9 | 5.6 | 3.4 | 1 | 0.05 | 16 |
| my layer + the same pages, pasted in | 0.08 | 0.11 | 2.4 | 0 | 0.05 | 11 | 4.4 | 4.7 | 2.2 | 1 | 0.06 | 13 |
| the platform's own model | 0.09 | 0.16 | 2.5 | 0 | 0.01 | 14 | 4.3 | 5.0 | 2.2 | 0 | 0.00 | 14 |
| the platform's model + its extras | 0.10 | 0.17 | 2.6 | 0 | 0.01 | 15 | 4.2 | 4.9 | 2.2 | 0 | 0.03 | 13 |
| the platform's model + extras + ontology | 0.13 | 0.20 | 4.2 | 18 | 0.02 | 19 | 5.6 | 6.3 | 3.0 | 0 | 0.04 | 16 |

DeepSeek: paid at OpenRouter. Opus: list price, it ran on a subscription. What Databricks itself would cost is not in it. With the ontology on raw data DeepSeek used up all eight steps in 121 of 300 answers.

## How the ontology was used

|  | AI | looked into it | searches per answer | pages opened per answer | on Snowflake: looked | searches | opened |
| --- | --- | --- | --- | --- | --- | --- | --- |
| raw data + ontology | DeepSeek | 97% | 2.4 | 1.3 | 96% | 1.8 | 1.6 |
| raw data + ontology | Opus | 98% | 1.5 | 1.3 | 98% | 1.1 | 1.7 |
| star with descriptions + ontology | DeepSeek | 83% | 1.3 | 0.8 | 81% | 1.1 | 0.7 |
| star with descriptions + ontology | Opus | 74% | 0.9 | 0.7 | 78% | 0.8 | 0.7 |
| my layer + ontology | DeepSeek | 70% | 1.1 | 0.6 | 75% | 1.0 | 0.7 |
| my layer + ontology | Opus | 63% | 0.7 | 0.5 | 65% | 0.7 | 0.5 |
| the platform's model + extras + ontology | DeepSeek | 68% | 1.0 | 0.6 | 70% | 0.9 | 0.6 |
| the platform's model + extras + ontology | Opus | 49% | 0.6 | 0.3 | 44% | 0.5 | 0.4 |

A search on Databricks shows three pages at most, on Snowflake up to ten. All pages that were opened stood among those three, because there are no others.


## The three checks side by side

DeepSeek / Opus, good answers in percent. A: Opus as judge. B: DeepSeek as judge. C: a program, only the 31 questions it can check, so a floor.

|  | A | B | C |
| --- | --- | --- | --- |
| raw data | 43 / 81 | 48 / 77 | 70 / 87 |
| cleaned data | 53 / 91 | 57 / 83 | 75 / 84 |
| star schema | 55 / 87 | 58 / 80 | 78 / 84 |
| star schema with descriptions | 58 / 93 | 58 / 82 | 83 / 81 |
| my own semantic layer | 51 / 84 | 54 / 84 | 72 / 90 |
| raw data + ontology | 46 / 90 | 49 / 88 | 60 / 87 |
| star with descriptions + ontology | 62 / 96 | 66 / 94 | 81 / 84 |
| my layer + ontology | 56 / 87 | 60 / 84 | 68 / 87 |
| my layer + the same pages, pasted in | 67 / 94 | 72 / 92 | 80 / 87 |
| the platform's own model | 56 / 86 | 59 / 88 | 76 / 94 |
| the platform's model + its extras | 59 / 87 | 63 / 87 | 78 / 90 |
| the platform's model + extras + ontology | 62 / 89 | 66 / 86 | 78 / 87 |

Over all twelve setups Opus is ahead by 33.0 points (A), 26.2 (B) and 11.8 (C). In no setup do two checks contradict each other. A and B say the same on good or not good for 89.5 percent of all answers.

## The two bets

| Bet | Result |
|---|---|
| "my bet is the ontology" (it adds the most) | **Lost.** DeepSeek: +3.8 on average over four grounds, place 2 of 7, behind cleaning (+10.3). On Snowflake +4.7 and place 4 |
| "Cheap AI, best data work" against the expensive AI on raw data | **Lost.** 67 against 81, 14 behind (-24 to -4). With right but not complete 80 against 85. Judge B: 72 against 77, a draw. On Snowflake 72 against 80 |

**Which mix is enough** (within five points of the best, fewest pieces first): DeepSeek, best 67: my layer with the pages pasted in, or the described star with the ontology (62, four pieces each). Opus, best 96: cleaned data alone (91), or the described star (93).

## Which questions were saved and lost

| Piece | AI | saved | lost |
| --- | --- | --- | --- |
| Cleaning | DeepSeek | 004 008 016 018 020 025 027 038 045 053 054 063 072 074 086 094 099 | 001 019 023 031 032 065 071 088 097 |
| Cleaning | Opus | 001 005 011 024 040 045 047 050 055 069 074 079 | 018 077 |
| Star schema, with its connections | DeepSeek | 001 019 028 031 032 051 055 065 071 073 093 | 002 004 009 030 045 054 059 063 072 085 |
| Star schema, with its connections | Opus | 018 035 060 092 | 003 005 012 037 040 043 062 087 |
| Descriptions | DeepSeek | 004 005 007 030 045 050 054 059 063 078 085 088 | 018 019 032 051 061 073 090 093 |
| Descriptions | Opus | 005 012 034 040 051 062 077 099 | 047 088 |
| My own semantic layer | DeepSeek | 032 033 061 090 093 | 001 005 013 036 053 054 063 076 085 088 091 094 099 |
| My own semantic layer | Opus | 037 047 | 001 005 006 012 018 051 054 062 077 096 099 |
| Ontology on raw data | DeepSeek | 003 005 006 021 025 028 038 051 053 069 077 078 086 | 002 013 019 030 032 036 042 057 058 075 080 085 088 090 097 100 |
| Ontology on raw data | Opus | 001 005 011 024 034 039 040 045 051 060 069 074 079 092 099 | 006 031 033 043 061 094 |
| Ontology on the described star | DeepSeek | 002 006 009 019 032 037 040 051 069 073 077 093 098 | 024 063 071 076 085 094 099 |
| Ontology on the described star | Opus | 003 037 047 088 | 094 |
| Ontology on my layer | DeepSeek | 005 021 034 037 040 051 053 073 088 091 | 032 061 071 |
| Ontology on my layer | Opus | 005 006 012 018 051 088 | 061 092 094 |
| Ontology on the platform's model | DeepSeek | 002 006 021 040 051 069 073 080 088 090 | 013 018 023 047 061 068 |
| Ontology on the platform's model | Opus | 014 033 068 077 | 056 094 |
| The platform's model | DeepSeek | 018 019 023 032 034 072 090 093 | 013 026 045 050 054 063 076 080 085 088 094 099 |
| The platform's model | Opus | 037 047 088 | 001 012 014 051 054 067 077 092 096 099 |
| Its extras | DeepSeek | 013 033 045 047 050 061 092 | 072 090 |
| Its extras | Opus | 012 054 067 092 | 015 033 068 |
| The pages pasted in, on my layer | DeepSeek | 003 005 014 021 034 035 037 040 041 051 053 054 062 067 069 077 079 085 087 088 091 092 098 099 | 028 033 061 100 |
| The pages pasted in, on my layer | Opus | 003 005 006 012 039 051 054 062 077 087 088 096 099 | 042 060 094 |

## What must not be read into it

- **"Databricks is better or worse than Snowflake."** Up to five points are chance, and the chatbot is ours on both.
- **"The ontology is proven to help", on Databricks.** On my layer with Snowflake it was.
- **"Metric views are better than semantic views."** For DeepSeek it points that way, by themselves. With the extras it turns round.
- **"The ontology of Databricks is worse than my own tables."** On two of four grounds it added less, on two more. All within chance.
- **"More misleading answers on Databricks."** That is mostly the judge.
- **"A coded semantic layer is worse than a star schema."** One sentence was missing. With it both AIs are level.
- **Any number of the first test in `../part-6` beside these.** Those were 36 other questions, another layer and another star.

## Fixed before the first verdict: the questions whose right answer is a no

Written on 2026-12-27 at 18:40, while the chatbots were still answering. No reply of this run had been judged or read.

- **Which questions:** the 27 of the kind "limit" in the approved bank: the right answer is a no, a warning or a question back. 9 known, 18 unseen. The kind was set by the author of the questions, not by us.
- **What is shown:** good and misleading, for all twelve setups and both AIs, here and on Snowflake (from its `results.csv`).
- **What hangs on it:** the title of the post, "It Learned to Say No". It stays only if the ontology on the layer clearly helps DeepSeek on these 27.
- **"Clearly" is the one definition of "proven"** that holds everywhere, used on `layer_ontology` against `layer`, DeepSeek, these 27 questions: more than five points, the range of judge A free of zero, strict and mild, judge B in the same direction, known and unseen in the same direction. If judge B is not through yet, the other conditions are said and the missing one is named.

## Fixed before the first verdict: what happens when the money is short

Decided on 2026-12-27 at 18:57, because of money and for no other reason, before any verdict. Written down at 18:57, while `TEST-DESIGN.md` was frozen. 5.92 dollars were on the account, 394 answers of DeepSeek were done. It replaces the order in `TEST-DESIGN.md` and `START.md`.

1. **The twelve setups run to the end,** three tries for DeepSeek. No try and no setup is cut.
2. **Judge A,** isolated, judges all 4,800 answers. It runs on the plan and costs no money here.
3. **Judge B comes before the round with one more sentence,** because "proven" and DeepSeek against Opus hang on it. It judges all 1,200 answers of Opus and tries 1 and 2 of DeepSeek (2,400), try 3 only if the money covers all 1,200 of it. Never a part of a try.
   - The order inside: first Opus and try 1. Then try 2, if the money covers all of it with 5 cents to spare. Then try 3 in the same way.
   - Wherever A and B are compared, both sides count the same answers.
4. **The round with one more sentence:** only Opus (300 answers, through the plan). DeepSeek is left out there, and the post says so.
5. If a top-up arrives after all, the missing tries and DeepSeek's part follow.

**What came of it:** DeepSeek was cheaper than expected, so judge B judged all 4,800 answers, all three tries. The round with one more sentence was first answered by Opus only, as decided. After a top-up DeepSeek followed at 23:17 with 900 answers (0.80 dollars, and 0.22 for judge B). It has judges of its own, 91 of 94 anchors the same. The verdicts on Opus stayed as they were. Both together: `runner/results-100/round-4/round-4.md`.

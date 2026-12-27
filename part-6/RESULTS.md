# Part 6 pilot: the result

2026-12-27. 36 sealed real-life questions, six setups, 1,080 answers, blind judging. Design and guesses were frozen before (`TEST-DESIGN.md`, `runner/FROZEN.json`). All tables: `RESULT-TABLES.md`.

## Good answers (misleading answers in brackets)

| What the chatbot has | DeepSeek V4.1 Flash | Opus 5.6 |
|---|---|---|
| Raw tables | 51% (41%) | 76% (21%) |
| Star schema | 67% (27%) | 97% (3%) |
| Star schema with descriptions | 74% (23%) | 99% (1%) |
| Coded semantic layer | 75% (23%) | 99% (0%) |
| **Semantic layer with the ontology in Databricks** | **87% (12%)** | **100% (0%)** |
| Semantic layer with the same pages pasted as text | 89% (9%) | 100% (0%) |

## The main question: does the ontology help a coded semantic layer?

- **DeepSeek: yes.** +12.0 points good answers, and misleading answers cut in half (23% to 12%). Drawing the 36 questions again at random 10,000 times, the gain lies between 2 and 23 points: the direction holds, the size does not.
- **Opus: nothing left to improve.** 99% against 100% is a draw.
- **Where it helps:** questions whose honest answer is a limit: 39% to 78%. "need the combined ratio for 2023 by noon" (0 of 3 to 3 of 3): the page says there are no running costs. "hows texas doing this yr vs last" (0 to 3): the page says where the data ends. "how exposed are we in new orleans" (0 to 3): the page says that a limit is not added up over renewals.
- **Where it hurt:** 4 questions got worse, each by one answer of three.
- **Plain text did as well:** the same 40 pages pasted into the prompt gave 89%, a draw with 87%. The pages help, not the machinery that finds them. The ontology read about 15,000 tokens per answer, the pasted text 27,000, but the ontology took 15 seconds instead of 9.

## Guesses

- **My bet: the ontology helps most.** Per single step, for DeepSeek: raw to star +15.7, descriptions +7.4, layer +0.9, ontology +12.0. So second place on the cheap model. For misleading answers: star -13.9, ontology -11.1. On Opus nearly everything came from the star (+20.8).
- **Plan: the layer is the largest step.** Wrong. Over a described star, the layer added +0.9 for DeepSeek and nothing for Opus.
- Plan: text within five points of the ontology. Right. More for DeepSeek than for Opus. Right.

## What to be careful with

- One company, one tidy database, 36 questions, one ontology, one builder each. The steps depend on the order in which the floors were added.
- Setups with own SQL profit from a star that already carries two decisions as columns.
- AIs built, asked and judged. The second judge gave the same verdict on 147 of 150 answers. Three questions have a further fair reading that the question file did not list; the judges accepted it when the answer named it.

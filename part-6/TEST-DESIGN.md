# Part 6 pilot: does the ontology in Databricks help a chatbot that already has a coded semantic layer?

2026-12-27. Written before any question was written and before anything was run.

**The question:** how does an ontology in Databricks help a coded semantic layer, and how does the chatbot do on real-life questions? **My bet: the ontology helps most.** Models: DeepSeek V4.1 Flash and Claude Opus 5.6.

## The main question

The same chatbot, once with the coded semantic layer alone (`layer`), once with the layer and Unity Ontology (`layer_ontology`). Does the second one give better answers to questions as people type them?

## Six setups

| Setup | What the AI knows | What it can use |
|---|---|---|
| `raw` | names of the 22 raw tables and their columns | its own Databricks SQL on `acme_raw` |
| `star` | names of tables, columns and keys of the star | its own SQL on `acme_star` |
| `star_described` | the same, plus one or two sentences for every table and column | its own SQL on `acme_star` |
| `layer` | the list of numbers and details of the semantic layer, with their meanings | requests to the layer, with calculator. No own SQL |
| `layer_ontology` | the same as `layer` | the layer, plus a search in Unity Ontology (`ontology_search`, `ontology_get_asset_info`) |
| `layer_text` | the same as `layer`, plus the full text of the ontology pages in the prompt | the layer |

- `layer_text` is the fair check: if it does as well as `layer_ontology`, the sentences help and the machinery around them does not add to it.
- The ontology pages hold only knowledge that a colleague could have written down: words and synonyms, kinds of things, who is who, rules, what we do not have. Written from the decisions of Part 1 and the sentences of Part 4, by somebody who has not seen the questions. They may point to a number of the layer by name. They contain no results.
- **Same for all six:** today's date, up to eight steps, one more try after an error, one check after an empty result, the freedom to ask back, to answer in words, or to say "cannot".
- The ontology also learns by itself from the workspace. Before the first run we save what it has learned. No question of the test is asked in the workspace before that.

## 36 questions

- Written by a separate AI that plays six people at an insurer: claims handler, sales manager, finance, new colleague, boss in a hurry, auditor. Six questions each, typed as people type: short, vague, typos, words the data does not know, follow-ups with one sentence of history, two questions in one.
- Mix: 12 plain numbers (so the ontology can also do harm), 12 where a word must be understood, 6 about connections and double people, 6 where the honest answer is "none", "we do not have that" or a question back.
- For each: the fair readings, the right answer for each reading, checked with two independent SQL queries, and what would mislead.
- Sealed: the builders of the setups never see them. 8 more open questions for trying things out.

## Models and runs

- DeepSeek V4.1 Flash 1214 through OpenRouter: 3 runs, 648 answers.
- Claude Opus 5.6 through his Claude plan (`claude -p`): 2 runs, 432 answers. Estimate of use after the tryout, before the full run.
- No other model on his OpenRouter key.

## Judging

As in Part 4 (`../part-4/JUDGE-BRIEF.md`): judges do not know setup or model, see shuffled answers without queries, and give one of: good, fair but incomplete, useless, misleading. A second judge on 150. Agreement is reported.

## What counts as a result

- Main measure: share of good answers per setup and model, `layer_ontology` against `layer`, question by question.
- **Up to five points is a draw.** Misleading answers are reported next to it, always.
- Second: which kinds of questions win or lose, how often the AI looked into the ontology at all, whether it found the right page, how many steps it took.
- Everything is kept, failed runs included. Any change after the first sealed run is a new round and is named as such.

## Guesses, frozen

- **My bet:** the ontology helps most.
- **Plan:** the largest step comes with the layer. The ontology adds a clear gain on questions with foreign words, about nothing on plain numbers, more for DeepSeek than for Opus. `layer_text` comes within five points of `layer_ontology`.

## Publishing


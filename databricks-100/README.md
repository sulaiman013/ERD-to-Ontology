# Part 6, asked again: the same 100 questions in Databricks

**The question:** what does each piece of data work add to a chatbot, alone and mixed, for a cheap and an expensive AI?

The first test for Part 6 had 36 questions of its own and lies in [part-6](../part-6). This is the new one, with the same 100 questions as Snowflake in [part-7](../part-7). Twelve setups. DeepSeek V4.1 Flash answered each question three times, Opus 5.6 once: 4,800 answers. Good answers out of 100, Snowflake in brackets:

| What the chatbot has | DeepSeek | Opus |
|---|---|---|
| Raw data | 43 (44) | 81 (80) |
| Raw data and the ontology | 46 (44) | 90 (93) |
| Cleaned data | 53 (55) | 91 (88) |
| Star schema | 55 (53) | 87 (89) |
| Star schema with descriptions | 58 (59) | 93 (92) |
| Star schema with descriptions and the ontology | 62 (69) | 96 (97) |
| My semantic layer in code | 51 (53) | 84 (82) |
| My layer and the ontology | 56 (60) | 87 (87) |
| My layer and the same 40 pages as plain text | 67 (72) | 94 (95) |
| The platform's own model: metric views, or Snowflake's semantic view | 56 (50) | 86 (86) |
| The same with its extras | 59 (63) | 87 (93) |
| The same with its extras and the ontology | 62 (64) | 89 (93) |

Five points or less are a draw, and up to five points between the two platforms mean nothing. This does not say that one platform is better: the chatbot is mine on both, and no AI of Databricks or Snowflake was used. Which steps are proven and which can be chance: `RESULTS.md`. How it was asked, judged and counted, and what is weak about it: [METHODOLOGY.md](../METHODOLOGY.md). All questions with their answers: [question bank.md](../question%20bank.md).

The layer lost mostly because of one missing sentence: nobody had written into it where the data ends. With that sentence, asked afterwards, Opus went from 84 to 92 and DeepSeek from 51 to 56, which could be chance (`runner/results-100/round-4/`).

## Files

- `data/`: raw, cleaned and star schema in Databricks. `descriptions/`: a sentence or two for every table and column
- `layer/`: the semantic layer. `views/`: the metric views, made from the layer by a program
- `ontology/pages.json`: the 40 pages. `publish.py` puts them into the ontology of Databricks
- `runner/`: asks the questions and counts. `runner/results-100/`: every verdict of all three checks
- `judging/`: the isolated judge, the second judge and the program without AI
- `raw-answers.zip`: every answer with every step. Unpack it inside `databricks-100`
- `START.md`: how to run it yourself

The post: https://sulaimanahmed.dev/blog/databricks-ontology-chatbot

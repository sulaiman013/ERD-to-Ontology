# Part 7: the same question in Snowflake, with 100 questions

**The question:** what does each piece of data work add to a chatbot, alone and mixed, for a cheap and an expensive AI?

100 questions, twelve setups. DeepSeek V4.1 Flash answered each question three times, Opus 5.6 once: 4,800 answers. Good answers out of 100:

| What the chatbot has | DeepSeek | Opus |
|---|---|---|
| Raw data | 44 | 80 |
| Raw data and the ontology | 44 | 93 |
| Cleaned data | 55 | 88 |
| Star schema | 53 | 89 |
| Star schema with descriptions | 59 | 92 |
| Star schema with descriptions and the ontology | 69 | 97 |
| My semantic layer in code | 53 | 82 |
| My layer and the ontology | 60 | 87 |
| My layer and the same 40 pages as plain text | 72 | 95 |
| Snowflake's semantic view | 50 | 86 |
| The view with synonyms, instructions and example queries | 63 | 93 |
| The same view and the ontology | 64 | 93 |

Five points or less are a draw. Which steps are proven and which can be chance: `RESULTS.md`. How it was asked, judged and counted, and what is weak about it: [METHODOLOGY.md](../METHODOLOGY.md). All questions with their answers: [question bank.md](../question%20bank.md).

The layer lost mostly because of one missing sentence: nobody had written into it where the data ends. With that sentence, asked afterwards, Opus went from 82 to 94 and DeepSeek from 53 to 54 (`runner/results-100/round-4/`).

## Files

- `data/`: raw, cleaned and star schema in Snowflake. `descriptions/`: a sentence or two for every table and column
- `layer/`: the semantic layer. `views/`: the semantic views, made from the layer by a program
- `ontology/pages.json`: the 40 pages. `load.py` puts them into ordinary Snowflake tables
- `runner/`: asks the questions and counts. `runner/results-100/`: every verdict of all three checks
- `judging/`: the second judge and the program without AI
- `raw-answers.zip`: every answer with every step. Unpack it inside `part-7`, then the paths in METHODOLOGY.md fit
- `START.md`: how to run it yourself, with time and cost

The post: https://sulaimanahmed.dev/blog/snowflake-chatbot-data-model-semantic-layer-ontology

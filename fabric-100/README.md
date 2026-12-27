# Part 8: the same 100 questions in Microsoft Fabric

**The question:** what does each piece of data work add to a chatbot, alone and mixed, for a cheap and an expensive AI?

The same 100 questions as in [part-7](../part-7) (Snowflake) and [databricks-100](../databricks-100). Twelve setups. DeepSeek V4.1 Flash answered each question three times, Opus 5.6 once: 4,800 answers. Good answers out of 100:

| What the chatbot has | DeepSeek: Snowflake | Databricks | Fabric | Opus: Snowflake | Databricks | Fabric |
|---|---|---|---|---|---|---|
| Raw data | 44 | 43 | 40 | 80 | 81 | 82 |
| Raw data and the ontology | 44 | 46 | 49 | 93 | 90 | 92 |
| Cleaned data | 55 | 53 | 55 | 88 | 91 | 89 |
| Star schema | 53 | 55 | 52 | 89 | 87 | 84 |
| Star schema with descriptions | 59 | 58 | 55 | 92 | 93 | 95 |
| Star schema with descriptions and the ontology | 69 | 62 | 65 | 97 | 96 | 95 |
| My semantic layer in code | 53 | 51 | 52 | 82 | 84 | 85 |
| My layer and the ontology | 60 | 56 | 61 | 87 | 87 | 84 |
| My layer and the same 40 pages as plain text | 72 | 67 | 70 | 95 | 94 | 95 |
| The platform's own model: semantic view, metric views, Power BI semantic model | 50 | 56 | 58 | 86 | 86 | 88 |
| The same with its extras | 63 | 59 | 57 | 93 | 87 | 83 |
| The same with its extras and the ontology | 64 | 62 | 62 | 93 | 89 | 88 |

Five points or less are a draw, and up to five points between two platforms mean nothing. This does not say that one platform is better: the chatbot is mine on all three, and no AI of a vendor was used. Which steps are proven and which can be chance, and why the two AIs are not compared with each other on Fabric: `RESULTS.md`. How it was asked, judged and counted, and what is weak about it: [METHODOLOGY.md](../METHODOLOGY.md). All questions with their answers: [question bank.md](../question%20bank.md).

**The ontology is the one of Fabric itself** (preview, the new version): 10 things, 10 lines between them and 27 rules. All sentences of the 40 pages are in it word for word, plus short definitions that such an ontology needs. How it was designed, and why: `ontology-design/DESIGN.md`.

## Files

- `data/`: raw, cleaned and star schema in a lakehouse. `descriptions/`: a sentence or two for every table and column
- `layer/`: the semantic layer. `model/`: the Power BI semantic models, made from the layer by a program
- `ontology-design/`: the design, `model.yml` with the whole ontology in one file, the place of every sentence, and 75 checks against the data
- `ontology/`: turns `model.yml` into the files of Fabric, sends them, reads them back and compares. The search and the lines for the chatbot are here too, because Fabric has no tool for them
- `runner/`: asks the questions and counts. `runner/results-100/`: every verdict of all three checks
- `judging/`: the isolated judge, the second judge and the program without AI
- `raw-answers.zip`: every answer with every step. Unpack it inside `fabric-100`
- `START.md`: how to run it yourself. Set `FABRIC_WORKSPACE_ID` and sign in with the Azure CLI

The post: https://sulaimanahmed.dev/blog/microsoft-fabric-ontology-chatbot

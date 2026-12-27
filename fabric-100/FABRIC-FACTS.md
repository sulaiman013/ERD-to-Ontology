# Facts about Microsoft Fabric that this pilot stands on

Read on Microsoft Learn and tried in the workspace on 2026-12-27. "Read" is a sentence of a page, "tried" was done here. They change monthly: read again before printing.

## What we use

"Finished" means: I saw no mark such as preview on the page.

| Piece | Status | Source | Here |
|---|---|---|---|
| Lakehouse with schemas, built by one Spark notebook | finished | [lakehouse schemas](https://learn.microsoft.com/fabric/data-engineering/lakehouse-schemas) | works, Spark 4.1 runs `2_clean.sql` and `3_star.sql` of Part 7 |
| Comments on tables and columns | finished | | word for word in the log of Delta, read back without a query |
| SQL analytics endpoint, T-SQL, reads only | finished | [T-SQL surface](https://learn.microsoft.com/fabric/data-warehouse/tsql-surface-area) | works |
| Keys, `NOT ENFORCED` | finished | [table constraints](https://learn.microsoft.com/fabric/data-warehouse/table-constraints) | 10 primary, 22 foreign |
| T-SQL from outside, the tool `execute_query` | **preview** | [Data Warehouse MCP server](https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server) | works. No AI in it, it runs the statement |
| Semantic model of Power BI, Direct Lake on OneLake | finished | [Direct Lake](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview) | three models, made by program |
| DAX over REST, `executeQueries` | finished | [Execute Queries](https://learn.microsoft.com/rest/api/power-bi/datasets/execute-queries) | works |
| Ontology of Fabric IQ, new format | **preview** | [ontology](https://learn.microsoft.com/fabric/iq/ontology/overview) | works, made by program |

## Signing in from our own program

- The sign-in of the Fabric CLI gives a token silently. It opens Fabric, OneLake, Power BI, the T-SQL service and the server of the ontology.
- It does **not** open the direct database line (ODBC): `AADSTS65002`, the CLI may not ask for tokens of the database service. Signing in again does not help.
- The T-SQL service has two habits. Its answers are CSV, so numbers, dates and empty cells come as text: an empty text and a missing value look the same. And it stops at **10,000 rows without a word**. Our program knows both.
- A query takes 1.3 s, most of it the way there and back.

## T-SQL, for a chatbot that knows Snowflake and Databricks

Every query with its answer: `model/weak-points.md`.

1. **Capitals count in names,** of tables, of columns and of names given in WITH. That is the usual setting (`Latin1_General_100_BIN2_UTF8`). The names in the prompt are the names that work.
2. **There is no "use schema".** On the other platforms `FROM claim` works. Here our guard writes the schema in front when it is missing (`runner/guard.py`).
3. `7 / 2` is 3. `LIMIT` is unknown, it is `TOP`. True and false are 1 and 0. No subquery inside `SUM`. No recursive WITH (read).
4. `GROUP BY ALL` works, `QUALIFY` works, both in one SELECT do not.

## The semantic model

- **Extras that our own chatbot can read:** the synonyms (the linguistic schema of the model) and formats. Both come back in the definition.
- **Left out:** AI instructions, verified answers and the AI data schema. Learn calls "Prep data for AI" a preview, and it is made for Copilot. The same rule as on Databricks: finished, and not the vendor's AI.
- **No calculated columns in the usual way.** Direct Lake has them as a preview only. So the three tables that `metrics.yml` builds with its own SQL lie ready in the schema `acme_parts`.
- **One empty row too many.** `VALUES(policy[policy_number])` gave 3,001 rows for 3,000 policies, although no key is missing. With the setting `relyOnReferentialIntegrity` it is 3,000. We use it on 11 of the 12 links. The day a claim was closed is really empty for 182 open claims.
- **An empty value is smaller than every other one in DAX.** "Born up to 1960" also finds the agent whose birth date is missing. SQL leaves that agent out.
- An answer over 100,000 rows, a million values or 15 MB is cut, with a note beside the rows.

## The weak points, asked with plain queries

| | Fabric | The others |
|---|---|---|
| The customer with three policies, one without a claim | The usual form (`SUMMARIZECOLUMNS` with a number of claims) shows **two of three**, and 1,129 of 3,000 policies in all. With a number that every policy has, all three stand there | Snowflake two, Databricks three |
| Loss ratio by catastrophe | **Answered without a warning, and wrong:** each line divides by the premium of the whole company (Fire 0.09, Tornado 0.004) | Databricks cannot be asked |
| Cover limit on 30 June 2022 | **663,600,000, right.** DAX can say the rule of `metrics.yml` as it stands | both 322,200,000 |
| Totals against splits | loss and premium add up to the total by every split. Policies by year add up to 8,103, and nothing stops it | the same |

## The ontology of Fabric

**My decision, 2026-12-27: Fabric's own ontology, no substitute.** Design: `ontology-design/DESIGN.md`. Made by `ontology/live.py` from `ontology-design/model.yml`.

- There are two formats. The old one (JSON) retires on 31 January 2027. Ours is the new one: TMDL, `database.tmdl` with level 1000000, generation 2. (read, and tried)
- **It stands in Fabric:** 10 things, 39 properties, 10 relationships, 27 rules, bound to eight small tables beside the star (`acme_things`) and to two of the star. Sent by REST in 47 s.
- **It came back letter for letter,** on both ways: `getDefinition` (3 s) and the two listing tools of its own server (5 s). Paragraphs, lists, quotes, synonyms with spaces, notes. All 421 sentences of the 40 pages are in it.
- **Two relationships between the same two things work.** A policy has a policy holder and an agent, both are the thing Person.
- **Its server** (`.../mcp/dataPlane/workspaces/{}/items/{}/ontologyEndpoint`) has three tools: `list_ontology_entities`, `list_ontology_rules`, and `ask_ontology`, which answers questions and was never called: that is Microsoft's AI. **There is no search over the words of the ontology.** A name has to be exact.
- **Relationships do not come back through the two listing tools,** only through `getDefinition`. The listing tool also names columns that only serve a join. Our program puts the first in and leaves the second out.
- **Creating an ontology also creates an Eventhouse, a KQL database and a graph model.** Learn mentions only the graph ([glossary](https://learn.microsoft.com/fabric/iq/ontology/resources-glossary)) and says nothing about living without the rest. **Tried: the Eventhouse can be deleted, and the ontology goes on working.** So nothing is billed for it. The empty graph stays, it was never filled. Deleting an ontology takes everything with it that is still there.
- Price of reading: 1,000 CU-seconds for each read of the definition, marked as not billable in the preview ([billing](https://learn.microsoft.com/fabric/iq/ontology/resources-capacity-usage)). The run reads nothing: it uses the words saved in `ontology/live.json`.
- `checks.sql`, 75 checks and the SQL of 24 practice questions: all right on Fabric. One habit of the engine: its catalog and our tables cannot stand in one query.

## What it costs

- **T-SQL is billed by nodes that are awake, not by query.** "Consumption = Active vNodes x Active Time", at least a minute at a time ([read](https://learn.microsoft.com/fabric/data-warehouse/usage-reporting)). A node is 4 cores at 0.538 CU. **Measured** in `queryinsights.sql_pool_insights`: 1 node of 24, never under pressure. So an hour of steady questions is about 2.2 CU-hours. Many queries in a short time cost less than few over a long time.
- Spark: 267 seconds for the build and 78 for the tables of the ontology, together about 1 CU-hour by our estimate.
- DAX: 1.07 s for a question, 0.96 s for an empty one. So the engine works a tenth of a second or so.
- Throttling: no sign of it on this day, no refusal and no delay. What the capacity carries forward shows only in the Capacity Metrics app, and we did not look there.

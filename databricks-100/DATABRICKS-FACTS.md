# Facts about Databricks that this pilot stands on

Read in the documentation (pages dated 23 December 2026) and tried on the workspace on 2026-12-27 (SQL warehouse version 2026.49). They change monthly: read again before printing.

## What we use

"Finished" means: the page carries no mark such as Beta or Public Preview.

| Piece | Status | Source | On this workspace |
|---|---|---|---|
| Metric views, `CREATE VIEW ... WITH METRICS`, `MEASURE(...)` | finished | [overview](https://docs.databricks.com/aws/en/uc-semantics/metric-views/), [query](https://docs.databricks.com/aws/en/uc-semantics/metric-views/query) | works |
| Joins many to one and one to many | finished, runtime 18.1 | [joins](https://docs.databricks.com/aws/en/uc-semantics/metric-views/joins) | works |
| `window` with `semiadditive: last` (the cover limit) | finished | [advanced techniques](https://docs.databricks.com/aws/en/uc-semantics/metric-views/advanced-techniques) | works |
| `partition` with `include` (the average size of a policy) | finished, runtime 19 | [level of detail](https://docs.databricks.com/aws/en/uc-semantics/metric-views/level-of-detail) | works |
| Comments, display names, synonyms, formats | finished, runtime 17.3 | [agent metadata](https://docs.databricks.com/aws/en/uc-semantics/agent-metadata). "Each field or measure can have up to 10 synonyms" | come back in the definition |
| Comments on tables and columns | finished | | word for word there |
| Keys | shown, not checked | `data/test_star.py` checks them | 10 primary, 22 foreign |
| Unity Ontology and its pages | finished | [Unity Ontology](https://docs.databricks.com/aws/en/unity-ontology/), [pages](https://docs.databricks.com/aws/en/uc-semantics/pages) | 40 pages |
| Asking it from outside, `ontology_search` and `ontology_get_asset_info` | finished | [MCP tools](https://docs.databricks.com/aws/en/agents/mcp-tools/unity-ontology) | works |

All versions: [feature availability](https://docs.databricks.com/aws/en/uc-semantics/metric-views/feature-availability).

**Left out because they are Beta:** relationships between metric views, query-time joins, wikis.
**Left out because they are Databricks' AI:** Genie Agents. Instructions and example queries belong there and have no place in a metric view, and neither have sample values. So the setup with the extras has fewer of them here than on Snowflake.
**Finished and not used:** parameters (see 3 below) and materialization.

## What we found with plain queries, no AI

Every query with its full answer: `views/weak-points.md`, made by `views/weak_points.py`.

1. **A policy without a claim stays.** `SELECT policy_number, agent, MEASURE(claim_count) ... FROM insurance WHERE policy_holder = 'Oscar Norris' GROUP BY ALL` gives his three policies, the third with 0 claims. All 3,000 policies are there, 1,871 of them with 0. Snowflake's view gave two of the three. The view that starts at the claim gives two here as well, and 1,129 in all: it depends on where a view starts.
2. **The loss ratio by catastrophe is not answered.** Not because Databricks knows that it makes no sense, but because no view can hold both: `UNRESOLVED_COLUMN` in both views. A field from a one-to-many join is refused when the view is made: `MULTI_SOURCE_METRIC_VIEW_INVALID_DIMENSION_REFERENCE`.
   **It can be built wrongly all the same.** With the premium joined many to one into the view of the claims, Databricks accepts the definition and says 1.25 to 1.57 for each kind and 1.47 in total, where 0.43 is right. There the premium of a year with two claims counts twice: 43.8 million, while the years that have a claim bring 32.3 million and all years 148.5 million. On Snowflake each year counted once, and the total was right.
3. **The cover limit in the middle of a year is wrong, by the same amount as on Snowflake.** 322,200,000 for 30 June 2022, right is 663,600,000. Split by policy and added up, the view gives the truth. The same rule by the start date gives 3.6 million for New Orleans instead of 46.2, without a rule 388.4: the same three numbers as on Snowflake.
   **A way out that is finished here:** a metric view with the day as a [parameter](https://docs.databricks.com/aws/en/uc-semantics/metric-views/use-parameters) gives 663,600,000. We do not use it, because the views of both platforms are to say the same.
4. **Totals equal the sum of the splits** where they should: loss by catastrophe, state and type, premium by year, state and agent. All three views give the same totals. Numbers that must not be added up can be added up in the query around the view: 8,103 policies over the years instead of 3,000. Snowflake does not stop that either.
5. **What the views stop:** a number without `MEASURE`, `SUM` around a number, `SELECT *`, the name of a join in front of a detail.
6. **What they do not allow:** a view with one-to-many joins cannot be joined to anything directly (`METRIC_VIEW_UNSUPPORTED_USAGE`), only after its query stands in WITH or a subquery. The message is a long internal plan, of which the chatbot reads the first 700 characters.
7. **A join cannot carry a comment** (`Unrecognized field "comment"`). What one wants to say about a joined table has to stand at one of its details.
8. **A trap when building:** a field called `agent` hides a join called `agent`. The joins are therefore called like the tables.

## Why three metric views and not one

A metric view has one source, and "Fields can't reference a one-to-many join". So premium by state and claims by catastrophe cannot stand in one view. We make one view for each fact table: `insurance` (coverage years, with all 20 numbers that can be split by policy, people, place and year), `claims` and `claim_amounts`. That was decided from the documentation, before the queries above were asked.

The price: the chatbot has to choose a view, and the definitions are 35,000 characters long, against 16,000 on Snowflake, because the shared details stand in each of the three.

## The search in Unity Ontology

Tried on 2026-12-27 with reads only.

- **It gives three pages at most.** Five searches with a maximum of 4, 10 and 20 gave three pages each time. Our own search on Snowflake shows up to ten.
- **Sometimes it gives none.** Of 74 fixed phrases 53 brought three pages, 7 two, 9 one and 5 none. "Kansas" and "gender" bring nothing, every time.
- **The same words can bring other pages, while the pages stay the same.** 74 fixed phrases, seven passes on 2026-12-27. The three between 15:44 and 15:47 agreed on 73 or 74. The four between 16:24 and 16:27, one minute apart, agreed on only 54 to 62. The right page was among the results for 34 to 39 of the 49 everyday phrases, and first for 28 to 32. We do not know why. Our own search on Snowflake is plain word matching and gives the same every time. `ontology/search_drift.py` asks them again, all passes are in `ontology/searches/`. Within the run a search that was asked once is kept, as on every platform, so the first answer counts for everybody who asks in the same words. What it could have cost: `ontology/search_cost.py`. A tryout, not for print: for 49 searches with open questions, asked again five times between 16:31 and 16:34: the same list every time for 15, the opened page missing at least once for 4 of 30.
- **It cannot be limited to a domain.** The tool takes `user_question`, `search_query` and `max_results`. An argument `domain`, `domains`, `domain_name` or `filter` is refused as `invalidArguments`, and the domain of a page comes back empty in the results.
- So two sets of nearly the same 40 pages in one workspace would share the three places, also when each set has a domain of its own.
- Drafts are no way out: Part 6 saw that their owner finds them too.
- The documentation says that a search returns "only what the user can access". Two sets could therefore be kept apart by two accounts with different rights. Not tried.

## Learned by itself

- The ontology learns from metric views and from queries. On 2026-12-27, after the views were made, 25 searches brought 0 learned snippets. See `ontology/learned/`.

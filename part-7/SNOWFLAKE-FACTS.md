# Facts about Snowflake that this pilot stands on

Read in the documentation and tried on the account on 2026-12-27 (AWS ap-southeast-7, version 10.44, trial without a credit card). They change monthly: read again before printing.

## What we use

| Piece | Status | Source | On this account |
|---|---|---|---|
| Semantic views, `CREATE SEMANTIC VIEW`, `SEMANTIC_VIEW(...)` | general | [create](https://docs.snowflake.com/en/sql-reference/sql/create-semantic-view), [query](https://docs.snowflake.com/en/user-guide/views-semantic/querying) | works without a card |
| `NON ADDITIVE BY` | general, no preview mark | [semi-additive metrics](https://docs.snowflake.com/en/user-guide/views-semantic/sql#label-semantic-views-metrics-semi-additive) | works |
| Synonyms, comments | general | the same page. "Synonyms are used for informational purposes only" | come back in `GET_DDL` |
| `SAMPLE_VALUES`, `IS_ENUM` | no preview mark. Explained on [this page](https://docs.snowflake.com/en/user-guide/views-semantic/sql#label-semantic-views-sample-values), missing in the syntax block of the command | | see `views/ddl/extras.sql` |
| `AI_SQL_GENERATION`, `AI_QUESTION_CATEGORIZATION` | general | [custom instructions](https://docs.snowflake.com/en/user-guide/views-semantic/custom-instructions) | stored, only an AI reads them |
| `AI_VERIFIED_QUERIES` | general | [verified queries](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) | stored, only an AI reads them |
| One table under several names (calendars) | general | [role-playing tables](https://docs.snowflake.com/en/user-guide/views-semantic/sql#label-semantic-views-role-playing) | works |
| Keys | shown, not checked | `data/test_star.py` checks them | 10 primary, 22 foreign |

**Left out because they are previews:** `USING` for several join paths, many-to-many relationships, level of detail, imports, range joins, `EXECUTE AS`.

## What we do not use

- **Snowflake's AI** (Cortex Agents, Analyst, Search, Autopilot): my decision. It also needs a credit card ([trial accounts](https://docs.snowflake.com/en/user-guide/admin-trial-account)).
- **Business Ontology:** preview, ["rolling out in phases"](https://docs.snowflake.com/en/user-guide/snowflake-horizon/business-ontology). Not switched on here: `CREATE ONTOLOGY DOMAIN` is a syntax error, `SYSTEM$GET_GLOSSARY_TERM_LIST` and `SYSTEM$CREATE_GLOSSARY_DOMAIN` answer "Unsupported feature". Snowflake's own [guide](https://github.com/Snowflake-Labs/sfquickstarts/tree/master/site/sfguides/src/build-a-business-ontology-for-a-bank) shows how entries are written with SQL: `SYSTEM$DRAFT_GLOSSARY_TERM`, `SYSTEM$APPROVE_GLOSSARY_TERM`, `SYSTEM$CREATE_GLOSSARY_RELATIONSHIP`. The reference documentation does not list these writing functions.
- **Cortex Sense:** "most customers spent fewer than 1,000 credits on an initial build", with no cap ([costs](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-sense/costs-and-controls)).

## Worth telling the reader

1. **Snowflake's own assistant does not go through the view.** "Currently, Cortex Agents reads the information captured in the semantic view definition and generates the SQL against the physical tables directly" ([overview](https://docs.snowflake.com/en/user-guide/views-semantic/overview)). There a rule is advice. In our test the chatbot has to go through the view, so there it is enforced.
2. **One rule, three answers.** Cover limit of New Orleans in the same view: 388.4 million without `NON ADDITIVE BY`, 46.2 with it on the coverage year, 3.6 with it on the start date. Only the middle one is right.
3. **An enforced rule can be wrong every time.** `SELECT * FROM SEMANTIC_VIEW(acme_view.insurance METRICS total_coverage_limit WHERE coverage_year.coverage_start_date <= '2022-06-30' AND coverage_year.coverage_end_date >= '2022-06-30')` gives 322,200,000. The truth is 663,600,000. Split by `policy_number` and added up, the view gives the truth too.
4. **A view answers splits that make no sense.** `SELECT * FROM SEMANTIC_VIEW(acme_view.insurance DIMENSIONS catastrophe.catastrophe METRICS claim_amount.total_loss, coverage_year.total_premium, loss_ratio)` gives a loss ratio of 1.27 to 1.65 for each kind of catastrophe. The company has 0.43. All rows: `views/what-a-view-does-not-stop.md`.

   **To be fair to Snowflake:**
   - The documentation says that such a split is refused: "the base table for the dimension must have an equal or lower level of granularity than the base table for the metric", with error 010234 ([choosing dimensions](https://docs.snowflake.com/en/user-guide/views-semantic/querying#label-semantic-views-query-dimensions-metrics)). On this account it is not refused, not even in a view of two small tables that we made to be sure.
   - What it does is described elsewhere, for many-to-many relationships, a preview: "each row of the metric's table is counted once for each distinct dimension value it's associated with" ([many-to-many](https://docs.snowflake.com/en/user-guide/views-semantic/querying#label-semantic-views-querying-many-to-many-metrics)). So nothing is counted twice, and for `policy_count` this is what one wants. It is wrong only for premium, because the years without a fire are missing.
   - We found no finished feature that forbids a split. Our view says "Not by claim details" in the comment. A number with `NON ADDITIVE BY` does refuse it ("Semi-additive metrics are not supported with many-to-many relationships"), but to use that as a lock on premium would be a trick.

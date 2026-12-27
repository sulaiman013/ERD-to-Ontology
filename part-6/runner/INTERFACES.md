# What the runner expects from the other parts

Paths are seen from `part-6/`. `python runner/runner.py --check` says for every part: ok, stand-in, or not yet.

## 1. The layer: `layer/calculator.py` and `layer/describe.py`

```python
# layer/calculator.py
class Refused(Exception): ...          # with .reason and .instead (text or None), as in part-3/layer/engine.py
def answer(request, run_sql): ...      # returns {"columns": [...], "rows": [[...]], "note": text or None, "sql": text}

# layer/describe.py
def describe() -> str: ...             # the page the AI reads: how to ask, "then", metrics, details, meanings
```

- `request` is the JSON of Part 3 with `then`: metrics, group_by, filters, order, limit, then.
- The layer never connects by itself. It calls `run_sql(statement)` and gets `{"columns": [...], "rows": [[...]]}`. Whole numbers are int, decimals float, dates text such as `2024-12-31`, empty is None. That way the guard, the kept results and the count of warehouse time hold for the layer too.
- One statement per call, SELECT or WITH, only tables of `acme_star`. At most 10,000 rows come back.
- `answer` is called from several threads at once.
- `Refused` for "no, and this is why". Every other exception counts as a fault of the layer. Do not catch `BaseException`: that is how a used-up daily limit stops the run.
- The page must not mention that there is an ontology. It is word for word the same in `layer`, `layer_ontology` and `layer_text`.
- Its examples must be JSON requests without an "action". The runner's own text explains the wrapper: `{"action": "ask_layer", "request": {...}}`.

## 2. Descriptions: `descriptions/descriptions.json`

```json
{"dim_policy": {"description": "One or two sentences.", "columns": {"policy_key": "One or two sentences."}}}
```

- Every `dim_` and `fact_` table of `acme_star` and every column of it, no other names. The check compares it with the catalog.
- Only `star_described` reads this file. Comments in Unity Catalog are allowed, the AI cannot see them: `information_schema` is closed for it.
  Careful: the ontology may learn from such comments. If they are written, then before the freeze.

## 3. Ontology pages: `ontology/pages.json`, one source for `layer_ontology` and `layer_text`

```json
[{"title": "Cat claim", "description": "One or two sentences.", "synonyms": ["storm claim"], "content": "Markdown."}]
```

- `layer_text` gets exactly these words in its prompt. The pages in Databricks are made from the same file.
- `ontology/published.json` maps every title to its name there: `{"Cat claim": "pages/123"}`.
- The check reads every page back from Databricks and compares title, description, synonyms and content.
- No results, no hint at a test.

## 4. Questions: `questions-open/*.json`, `questions-SEALED/*.json`

A list, or `{"questions": [...]}`. The runner keeps only the first three fields and drops the rest unread:

```json
{"id": "c1", "question": "...", "history": "one sentence, or null", "person": "claims handler", "kind": "number"}
```

- `person` and `kind` (number, word, connection, honest_no) are read by `tally.py` only, after judging.
- `id`: letters, digits, underscore, hyphen.

## 5. Data

Schemas `workspace.acme_raw` (22 tables) and `workspace.acme_star` (`dim_*`, `fact_*`, with primary and foreign keys declared). `python runner/build_context.py` reads names and keys from the catalog and writes `runner/context/schema.json`. No warehouse is needed for that. Run it again after a rebuild.

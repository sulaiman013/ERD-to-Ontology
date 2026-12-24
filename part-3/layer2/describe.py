"""Writes ../context/layer2.md: the page of the layer, plus a short part on "then".

    python describe.py
"""
import importlib.util

from calculator import MOST_ROWS, layer

PAGE = layer.HERE.parent / "context" / "layer2.md"

THEN = f"""## Your own arithmetic: `then`

A request can have one more part, `then`: one SELECT, in the SQL of DuckDB. It runs on the rows that the layer returns for this request. Those rows are in a table called `result`, with the names under `group_by` and `metrics` as its columns. It cannot read anything else.

Use it for what the layer has no metric for: a share of the total, the change between two years, the number of rows that pass a test. Leave it out if the layer already gives the answer.

The share of each city in the coverage years:

```json
{{
  "metrics": ["coverage_year_count"],
  "group_by": ["city"],
  "then": "SELECT city, coverage_year_count / SUM(coverage_year_count) OVER () AS share FROM result ORDER BY share DESC"
}}
```

The number of cities with an average policy size above 50,000:

```json
{{
  "metrics": ["average_policy_size"],
  "group_by": ["city"],
  "then": "SELECT COUNT(*) AS cities FROM result WHERE average_policy_size > 50000"
}}
```

- Ask the layer for every row and every metric that the arithmetic needs. For a share of everything, or to count rows, put the test, the order and the limit in `then`, not in the request.
- Never add up or average a ratio or an average. For several rows together, ask for the two metrics it is made of, add up each one, and then divide.
- A policy can count in more than one year, so do not add up policy counts over years. Ask the layer for the total.
- With a filter on claim details, groups without such a claim are not in `result`. They do not count as zero.
- Use only numbers that are in `result`. Do not type in numbers from somewhere else.
- The answer can come with a `note` about rows that cannot be added up. Read it before you use the numbers.
- A refusal can also be about `then`. Correct the SELECT and send the whole request again. An answer has at most {MOST_ROWS:,} rows.

"""


def write_page():
    # The page of the layer, read from its own describe.py. Both files have the same name.
    about = importlib.util.spec_from_file_location("layer_page", layer.HERE / "describe.py")
    first = importlib.util.module_from_spec(about)
    about.loader.exec_module(first)
    page = first.write_page()
    start, end = "You do not write SQL. ", "## Metrics\n"
    assert page.count(start) == page.count(end) == 1
    page = page.replace(start, "You do not write SQL on the data. ")
    return page.replace(end, THEN + end)


if __name__ == "__main__":
    PAGE.write_text(write_page(), encoding="utf-8", newline="\n")
    print(f"Wrote {PAGE}")

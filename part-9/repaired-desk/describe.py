"""Writes the page an AI model reads: what every number means and how to ask for it.

    python describe.py     shows the page

Everything under Metrics and Dimensions comes from metrics.yml. The page holds no SQL on the data.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculator import MOST_ROWS
from engine import DATES, DIMENSIONS, EXACT, METRICS, OPERATORS, SPLITS

HOW_TO_ASK = """# The semantic layer

You do not write SQL on the data. You send one request, and the layer writes the SQL and returns rows.
Use only the names on this page.

## How to ask

A request is one JSON object:

```json
{
  "metrics": ["total_loss", "loss_ratio"],
  "group_by": ["agent"],
  "filters": [
    {"field": "state", "operator": "in", "value": ["Texas", "Kansas"]},
    {"field": "year", "operator": ">=", "value": 2019},
    {"field": "loss_ratio", "operator": ">", "value": 0.5}
  ],
  "order": [{"field": "loss_ratio", "direction": "desc"}],
  "limit": 5
}
```

- `metrics`: the numbers you want. Leave it empty to get only a list of names or dates.
- `group_by`: what one row of the answer is. Leave it out for one grand total.
- `filters`: all of them have to be true. Operators: OPERATOR_LIST. `in` and `not in` take a list.
- `order`: `asc` is smallest first, `desc` is largest first. Without it, rows are sorted by `group_by`.
- `limit`: how many rows. It needs an `order`.

Good to know:

- A filter on a dimension is applied before adding up. A filter on a metric is applied to the finished rows, so that metric has to be under `metrics` too.
- Text has to be spelled as in the data, with the same capitals. Dates are written as 2019-06-30.
- Text can only be compared with EXACT_LIST. Numbers, dates, `quarter` and `year_month` can also be compared with the other operators.
- Without a filter on claim details, a list also shows the rows with nothing in them. Their counts and sums are 0, and their averages are empty.

If a request has no agreed meaning, or a name or a value does not exist, you get no numbers. You get a reason, and often what to ask instead."""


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


def describe():
    """The page as text."""
    lines = [HOW_TO_ASK.replace("OPERATOR_LIST", listed(OPERATORS)).replace("EXACT_LIST", listed(EXACT))]

    lines += ["", THEN + "## Metrics", ""]
    for name, metric in METRICS.items():
        notes = [metric["means"]]
        if "formula" in metric:
            notes.append(f"It is {metric['formula']}.")
        if "because" in metric:
            notes.append("Not by claim details.")
        if not metric.get("adds_up", True):
            notes.append("Do not add up its rows.")
        lines.append(f"- `{name}`: {' '.join(notes)}")

    allowed = SPLITS["everything except claim details"]
    details = [group for group in SPLITS["everything"] if group not in allowed]
    lines += ["", "## Dimensions", "",
              "Every metric can be split and filtered by every dimension. The exception: metrics with "
              f"\"Not by claim details\" cannot use the dimensions under {' and '.join(details).capitalize()}."]
    group = None
    for name, dimension in DIMENSIONS.items():
        if dimension["group"] != group:
            group = dimension["group"]
            lines += ["", f"### {group.capitalize()}", ""]
            if group == "calendar":
                lines += calendar_note() + [""]
        kind = f" ({dimension['type']})" if "type" in dimension else ""
        lines.append(f"- `{name}`{kind}: {dimension['means']}")
    return "\n".join(lines) + "\n"


def listed(names):
    return ", ".join(f"`{name}`" for name in names)


def calendar_note():
    """Which day puts a metric on the calendar."""
    usual = DATES["coverage start"]["means"]
    own = [f"`{name}` goes by {DATES[metric['date']]['means']}"
           for name, metric in METRICS.items() if "date" in metric]
    return [f"The calendar goes by {usual}, except for these: {', '.join(own)}."]


if __name__ == "__main__":
    print(describe(), end="")

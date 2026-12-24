"""Writes ../context/layer.md from metrics.yml: the page an AI model gets to read.

    python describe.py

The page says what every number means and how to ask for it. It holds no SQL.
"""
from engine import DATES, DIMENSIONS, EXACT, HERE, METRICS, OPERATORS, SPLITS

PAGE = HERE.parent / "context" / "layer.md"

HOW_TO_ASK = """# The semantic layer

You do not write SQL. You send one request, and the layer writes the SQL and returns rows.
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


def write_page():
    lines = [HOW_TO_ASK.replace("OPERATOR_LIST", listed(OPERATORS)).replace("EXACT_LIST", listed(EXACT))]

    lines += ["", "## Metrics", ""]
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
    PAGE.write_text(write_page(), encoding="utf-8", newline="\n")
    print(f"Wrote {PAGE}")

"""Writes the page an AI model reads: what every number means and how to ask for it.

    python describe.py     shows the page

A copy of part-7/layer/describe.py for the marketplace. Only the examples and the sentences that are about the company are other ones.
Everything under Metrics and Dimensions comes from metrics.yml. The page holds no SQL on the data.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "layer"))
from calculator import MOST_ROWS
from engine import DATES, DIMENSIONS, EXACT, METRICS, OPERATORS, SPLITS, USUAL

HOW_TO_ASK = """# The semantic layer

You do not write SQL on the data. You send one request, and the layer writes the SQL and returns rows.
Use only the names on this page.

## How to ask

A request is one JSON object:

```json
{
  "metrics": ["sales", "freight_share_of_sales"],
  "group_by": ["seller"],
  "filters": [
    {"field": "state", "operator": "in", "value": ["Sao Paulo", "Parana"]},
    {"field": "year", "operator": ">=", "value": 2018},
    {"field": "freight_share_of_sales", "operator": ">", "value": 0.5}
  ],
  "order": [{"field": "freight_share_of_sales", "direction": "desc"}],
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
- Text has to be spelled as in the data, with the same capitals. Dates are written as 2018-06-30.
- Text can only be compared with EXACT_LIST. Numbers, dates, IN_ORDER_LIST can also be compared with the other operators.
- Without a filter on order, seller, product or payment details, a list also shows the rows with nothing in them. Their counts and sums are 0, and their averages are empty.

If a request has no agreed meaning, or a name or a value does not exist, you get no numbers. You get a reason, and often what to ask instead."""


THEN = f"""## Your own arithmetic: `then`

A request can have one more part, `then`: one SELECT, in the SQL of DuckDB. It runs on the rows that the layer returns for this request. Those rows are in a table called `result`, with the names under `group_by` and `metrics` as its columns. It cannot read anything else.

Use it for what the layer has no metric for: a share of the total, the change between two years, the number of rows that pass a test. Leave it out if the layer already gives the answer.

The share of each city in the orders:

```json
{{
  "metrics": ["order_count"],
  "group_by": ["city"],
  "then": "SELECT city, order_count / SUM(order_count) OVER () AS share FROM result ORDER BY share DESC"
}}
```

The number of cities with an average order value above 500:

```json
{{
  "metrics": ["average_order_value"],
  "group_by": ["city"],
  "then": "SELECT COUNT(*) AS cities FROM result WHERE average_order_value > 500"
}}
```

- Ask the layer for every row and every metric that the arithmetic needs. For a share of everything, or to count rows, put the test, the order and the limit in `then`, not in the request.
- Never add up or average a ratio or an average. For several rows together, ask for the two metrics it is made of, add up each one, and then divide.
- A customer can count in more than one year, so do not add up customer counts over years. Ask the layer for the total.
- With a filter on order, seller, product or payment details, groups without such an order are not in `result`. They do not count as zero.
- Use only numbers that are in `result`. Do not type in numbers from somewhere else.
- The answer can come with a `note` about rows that cannot be added up. Read it before you use the numbers.
- A refusal can also be about `then`. Correct the SELECT and send the whole request again. An answer has at most {MOST_ROWS:,} rows.

"""


def describe():
    """The page as text."""
    lines = [HOW_TO_ASK.replace("OPERATOR_LIST", listed(OPERATORS)).replace("EXACT_LIST", listed(EXACT)).replace("IN_ORDER_LIST", in_order())]

    lines += ["", THEN + "## Metrics", ""]
    for name, metric in METRICS.items():
        notes = [metric["means"]]
        if "formula" in metric:
            notes.append(f"It is {metric['formula']}.")
        if "because" in metric:
            notes.append(f"Not by {left_out(metric['split_by'])}.")
        if not adds_up(metric):
            notes.append("Do not add up its rows.")
        lines.append(f"- `{name}`: {' '.join(notes)}")

    under = {left_out(split): " and ".join(group for group in SPLITS["everything"] if group not in allowed).capitalize()
             for split, allowed in SPLITS.items() if split != "everything"}
    exceptions = ", and ".join(f"metrics with \"Not by {what}\" cannot use the dimensions under {groups}" for what, groups in under.items())
    lines += ["", "## Dimensions", "",
              f"Every metric can be split and filtered by every dimension. The exceptions: {exceptions}. "
              "One request cannot use the dimensions under Payment together with those under Seller and product."]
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


def left_out(split):
    """What a metric cannot be split by: "payment" or "product and seller"."""
    return split.removeprefix("everything except ")


def in_order():
    """The texts that can be compared. At the insurer these were `quarter` and `year_month`; quarter is a number here."""
    names = [f"`{name}`" for name, dimension in DIMENSIONS.items() if dimension.get("in_order")]
    return f"{', '.join(names[:-1])} and {names[-1]}"


def adds_up(metric):
    """The insurer's file said "adds_up: no" at every average and every ratio too. The shop's file says it only at the counts of
    different things, so the averages and ratios are recognised here. The sentence on the page is the same."""
    return metric.get("adds_up", True) and not metric.get("value", "").startswith(("AVG(", "MEDIAN(")) and "/" not in metric.get("formula", "")


def own_date(metric):
    """The day of a metric, if it is not the usual one. The insurer had no ratio of two numbers with a day of their own. The shop has two."""
    if "date" in metric:
        return metric["date"]
    days = {METRICS[part].get("date") for part in re.findall(r"\w+", metric.get("formula", "")) if part in METRICS}
    return days.pop() if len(days) == 1 else None


def calendar_note():
    """Which day puts a metric on the calendar."""
    usual = DATES[USUAL]["means"]
    own = [f"`{name}` goes by {DATES[own_date(metric)]['means']}"
           for name, metric in METRICS.items() if own_date(metric)]
    return [f"The calendar goes by {usual}, except for these: {', '.join(own)}."]


if __name__ == "__main__":
    print(describe(), end="")

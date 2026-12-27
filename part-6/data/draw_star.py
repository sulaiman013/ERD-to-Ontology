"""Draws star.svg and star.png from the tables as they stand in Databricks: names, columns, keys and row counts.

    python draw_star.py
"""
import re
import sys
from html import escape
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dbx

CREAM, CARD, INK, SOFT = "#F5F8EA", "#FCFDF7", "#1E2A1B", "#5C6B56"
LEAF, DEEP, PALE, LINE = "#4DB52E", "#2F7F1A", "#DDF2D0", "#C3D1B8"
SHARED = ["dim_policy", "dim_policy_holder", "dim_agent", "dim_location", "dim_date"]
FACTS = ["fact_coverage_year", "fact_claim", "fact_claim_amount"]
SAYS = {"fact_coverage_year": "one year of cover", "fact_claim": "one claim",
        "fact_claim_amount": "one amount of a claim"}
ROW, HEAD = 19, 40

columns, keys = {}, {}
for row in dbx.sql("""SELECT table_name, column_name FROM information_schema.columns
                      WHERE table_schema = 'acme_star' ORDER BY table_name, ordinal_position"""):
    columns.setdefault(row["table_name"], []).append(row["column_name"])
for row in dbx.sql("""SELECT table_name, column_name, constraint_name FROM information_schema.key_column_usage
                      WHERE table_schema = 'acme_star'"""):
    keys.setdefault(row["table_name"], {}).setdefault(row["column_name"], set()).add(row["constraint_name"][:2])
counts = {row["t"]: int(row["n"]) for row in dbx.sql(
    " UNION ALL ".join(f"SELECT '{t}' AS t, COUNT(*) AS n FROM acme_star.{t}" for t in columns))}

out = []


def text(x, y, words, size=13, color=INK, weight=400, font="mono", anchor="start"):
    family = {"mono": "'JetBrains Mono', Consolas, monospace", "sans": "'Plus Jakarta Sans', 'Segoe UI', sans-serif",
              "serif": "Newsreader, Georgia, serif"}[font]
    out.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
               f'fill="{color}" text-anchor="{anchor}">{escape(words)}</text>')


def line(points, color=LEAF, width=2, dash=""):
    out.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in points)}" fill="none" stroke="{color}" '
               f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def dot(x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{LEAF}"/>')


def column(x, y, table, name):
    marks = keys.get(table, {}).get(name, set())
    label = "PK" if "pk" in marks else "FK" if "fk" in marks else ""
    if label:
        text(x, y, label, 10.5, DEEP, 700)
    text(x + 24, y, name, 13, INK, 700 if label == "PK" else 400)


def dimension(table, x, y, width):
    height = HEAD + len(columns[table]) * ROW + 8
    out.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="9" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>')
    text(x + 14, y + 25, table, 14.5, DEEP, 700)
    text(x + width - 14, y + 25, f"{counts[table]:,}", 13, SOFT, 400, "sans", "end")
    for number, name in enumerate(columns[table]):
        column(x + 14, y + HEAD + 12 + number * ROW, table, name)
    return height


def fact(table, x, y, width):
    marks = keys[table]
    left = [c for c in columns[table] if c in marks]
    right = [c for c in columns[table] if c not in marks]
    height = 46 + max(len(left), len(right)) * ROW + 12
    out.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="{PALE}" stroke="{DEEP}" stroke-width="2"/>')
    out.append(f'<path d="M{x},{y + 36} V{y + 10} a10,10 0 0 1 10,-10 H{x + width - 10} a10,10 0 0 1 10,10 V{y + 36} Z" fill="{DEEP}"/>')
    text(x + 16, y + 24, table, 15.5, CREAM, 700)
    text(x + width - 16, y + 24, f"{counts[table]:,} rows: {SAYS[table]}", 13, CREAM, 400, "sans", "end")
    for number, name in enumerate(left):
        column(x + 16, y + 58 + number * ROW, table, name)
    for number, name in enumerate(right):
        text(x + 254, y + 58 + number * ROW, name, 13, INK)
    return height


# Heights first, so that the lines can be drawn below the boxes.
TOP, GAP = 118, 14
dims, y = {}, TOP
for table in SHARED:
    height = HEAD + len(columns[table]) * ROW + 8
    dims[table] = (y, height)
    y += height + GAP
bottom = y - GAP
sizes = [46 + max(sum(c in keys[t] for c in columns[t]), sum(c not in keys[t] for c in columns[t])) * ROW + 12 for t in FACTS]
space = (bottom - TOP - sum(sizes)) / 2
facts, y = {}, TOP
for table, size in zip(FACTS, sizes):
    facts[table] = (y, size)
    y += size + space
HEIGHT = int(bottom + 62)
LEFT, RAIL, MID, RIGHT = 40, 344, 392, 968

out.append(f'<rect width="1280" height="{HEIGHT}" fill="{CREAM}"/>')
text(40, 54, "The star schema of ACME Insurance", 30, INK, 700, "serif")
text(40, 84, "Three fact tables meet in the same five dimensions, so premium, claims and losses can be compared by any of them.", 14.5, SOFT, 400, "sans")

middle = lambda box: box[0] + box[1] / 2
line([(RAIL, middle(dims[SHARED[0]])), (RAIL, middle(dims[SHARED[-1]]))], LEAF, 5)
for table in SHARED:
    line([(LEFT + 264, middle(dims[table])), (RAIL, middle(dims[table]))])
    dot(RAIL, middle(dims[table]))
for table in FACTS:
    line([(RAIL, middle(facts[table])), (MID, middle(facts[table]))], LEAF, 5)

claim, amount = facts["fact_claim"], facts["fact_claim_amount"]
edge = MID + 516
date_y, cat_y, type_y = claim[0] + 20, claim[0] + claim[1] - 10, amount[0] + amount[1] - 130
cat_h = HEAD + len(columns["dim_catastrophe"]) * ROW + 8
line([(edge, date_y + 45), (RIGHT, date_y + 45)], LEAF, 2, "5 5")
line([(edge, claim[0] + claim[1] - 26), (936, claim[0] + claim[1] - 26), (936, cat_y + cat_h / 2), (RIGHT, cat_y + cat_h / 2)])
line([(edge, amount[0] + 34), (936, amount[0] + 34), (936, cat_y + cat_h / 2)])
line([(edge, type_y + 62), (RIGHT, type_y + 62)])
line([(MID + 80, claim[0] + claim[1]), (MID + 80, amount[0])], DEEP, 2, "5 5")
text(MID + 94, (claim[0] + claim[1] + amount[0]) / 2 + 5, "claim_key: every amount belongs to one claim", 13, SOFT, 400, "sans")

for table in SHARED:
    dimension(table, LEFT, dims[table][0], 264)
for table in FACTS:
    fact(table, MID, facts[table][0], 516)
out.append(f'<rect x="{RIGHT}" y="{date_y}" width="272" height="90" rx="9" fill="{CARD}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="6 5"/>')
text(RIGHT + 14, date_y + 25, "dim_date, used again", 14.5, DEEP, 700)
text(RIGHT + 14, date_y + 50, "the day a claim happened,", 13, SOFT, 400, "sans")
text(RIGHT + 14, date_y + 69, "was opened and was closed", 13, SOFT, 400, "sans")
dimension("dim_catastrophe", RIGHT, cat_y, 272)
dimension("dim_amount_type", RIGHT, type_y, 272)
text(RIGHT, TOP + 22, "PK  names one row", 13, SOFT)
text(RIGHT, TOP + 44, "FK  points to another table", 13, SOFT)
text(RIGHT, TOP + 66, "Numbers next to a name: rows", 13, SOFT, 400, "sans")
text(40, HEIGHT - 22, "Drawn from the tables in Databricks, schema acme_star. dim_date on the left is the first day of the coverage year.", 13, SOFT, 400, "sans")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 {HEIGHT}" width="1280" height="{HEIGHT}" role="img" '
       f'aria-label="Star schema with three fact tables and seven dimensions">\n' + "\n".join(out) + "\n</svg>\n")
(HERE / "star.svg").write_text(svg, encoding="utf-8", newline="\n")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": HEIGHT}, device_scale_factor=2)
    page.set_content(f'<body style="margin:0">{svg}</body>')
    page.evaluate("document.fonts.ready")
    page.screenshot(path=str(HERE / "star.png"))
    browser.close()
print(f"star.svg and star.png, 1280 x {HEIGHT}, {len(columns)} tables")

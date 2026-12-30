"""Repeats from the files of this folder alone what the paper says about them.   python check_material.py        needs numpy
1. Table 5 (test 3 by what the key of a message needs)   2. the causes of the 272 failed answers of Study 1   3. test 4 and the earlier test   4. prices   5. how complete the files are
Same way of counting as ../../ebook/stats3.py: every answer counts once, the 95 percent intervals come from 5,000 draws of whole questions or conversations."""
import csv
import json
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE, bad = Path(__file__).resolve().parent, []
csv.field_size_limit(10**8)


def table(name):
    with open(HERE / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def keys(name):
    return {(x["question"], str(x["message"])): x for x in json.loads((HERE / name).read_text(encoding="utf-8"))}


def check(what, got, paper):
    if got != paper:
        bad.append(what)
    print(f"  {'ok ' if got == paper else 'NOT THE SAME'} {what}: {got}" + ("" if got == paper else f"   paper: {paper}"))


def gain(one, other, column, word="good"):
    """other minus one, in points, with the middle 95 percent"""
    d = defaultdict(lambda: ([], []))
    for side, some in enumerate((other, one)):
        for x in some:
            d[x["question"]][side].append(x[column] == word)
    s = np.array([[sum(a), len(a), sum(b), len(b)] for _, (a, b) in sorted(d.items()) if a and b], float)
    w = s[np.random.default_rng(2).integers(0, len(s), (5000, len(s)))].sum(1)
    g = np.sort(100 * (w[:, 0] / w[:, 1] - w[:, 2] / w[:, 3]))
    t = s.sum(0)
    return "{:+.1f} ({:+.1f} to {:+.1f})".format(*(round(float(v), 1) + 0.0 for v in (100 * (t[0] / t[1] - t[2] / t[3]), g[125], g[4875])))


share = lambda some, column, word="good": 100 * sum(x[column] == word for x in some) / len(some)
A, B = "verdict of judge A", "verdict of judge B"

print("1. Table 5: test 3, loop agent, original against repaired definitions")
KEY = {k: x for k, x in keys("test-3-full-keys/questions.json").items() if not x["left out"]}


def needs(x):
    """The group once more, from the readings and not from the field `needs`."""
    some = [r for r in x["key"]["readings"] if r["found in"] != "added by the arbiter"]
    if any(r["found in"] == "no number" for r in some):
        return "a refusal, a question back or an explanation"
    if all(r["found in"] == "own calculation from the tables" for r in some):
        return "no ready number"
    return "a repaired metric" if all(r["added by the repair"] for r in some) else "the original metrics suffice"


check("messages whose group follows from their readings", sum(needs(x) == x["needs"] for x in KEY.values()), 295)
said = table("study-2-judge-b/test-3.csv")
PAPER = {"the original metrics suffice": (101, "90 to 90, +0.0 (-2.8 to +3.0)", "86 to 86, +0.0 (-5.8 to +5.3)"), "a repaired metric": (115, "76 to 88, +12.2 (+1.6 to +23.0)", "70 to 87, +16.5 (+5.6 to +27.9)"),
         "a refusal, a question back or an explanation": (53, "75 to 89, +13.2 (+1.9 to +24.5)", "66 to 81, +15.1 (+3.8 to +26.4)"), "no ready number": (26, "73 to 85, +11.5 (-3.8 to +26.9)", "62 to 73, +11.5 (-3.8 to +26.9)"), "all messages": (295, "80 to 88, +8.1 (+3.0 to +13.4)", "74 to 84, +10.2 (+4.5 to +16.0)")}
for g, (n, *paper) in PAPER.items():
    some = [x for x in said if g == "all messages" or KEY[x["question"], x["message"]]["needs"] == g]
    old, new = ([x for x in some if x["desk"] == d] for d in ("old desk", "repaired desk"))
    check(f"{g}, messages", len(old), n)
    for judge, column, p in (("judge A", A, paper[0]), ("judge B", B, paper[1])):
        check(f"{g}, {judge}", f"{share(old, column):.0f} to {share(new, column):.0f}, {gain(old, new, column)}", p)

print("2. The 272 failed answers of Study 1 by cause")
rows = table("study-1-causes/causes-of-272-failed-answers.csv")
count = Counter(x["cause"] for x in rows)
check("answers", len(rows), 272)
check("different answers", len({(x["question"], x["platform"], x["try"]) for x in rows}), 272)
for cause, n in (("fact missing, unclear or wrong", 108), ("note by a program missing", 81), ("verdict too strict", 28), ("error a program could catch", 20), ("question misread", 17), ("metric missing", 9), ("needless question back", 9)):
    check(cause, count[cause], n)
check("reader uncertain", sum(x["reader uncertain"] == "yes" for x in rows), 107)

print("3. Test 4 and the earlier test with 209 messages")
for name, n, paper in (("test-4-second-company", 200, ("90.0", "90.5", None, None)), ("earlier-test-209-messages", 209, ("79.4", "85.6", "79", "78"))):
    r = [x for x in table(name + "/replies.csv") if x["AI"].startswith("DeepSeek")]
    form, loop = ([x for x in r if x["agent"].startswith(a)] for a in ("form agent", "loop agent"))
    fa, la = ([x for x in some if x[A]] for some in (form, loop))
    check(name + ", messages that count", sum(not x["left out"] for x in keys(name + "/questions.json").values()), n)
    check(name + ", verdicts of judge A for each agent", (len(fa), len(la)), (n, n))
    check(name + ", form agent, judge A", f"{share(fa, A):.1f}", paper[0])
    check(name + ", loop agent, judge A", f"{share(la, A):.1f}", paper[1])
    if paper[2]:
        check(name + ", form agent, judge B", f"{share(form, B):.0f}", paper[2])
        check(name + ", loop agent, judge B", f"{share(loop, B):.0f}", paper[3])
        check(name + ", form minus loop, judge A", gain(la, fa, A), "-6.2 (-13.4 to +0.5)")
    else:
        print(f"      not in the paper: form minus loop, judge A {gain(la, fa, A)}; judge B {share(form, B):.1f} and {share(loop, B):.1f}, {gain(loop, form, B)}")

print("4. Cents for 100 answers of the economy model")
price = table("study-2-requests-price-time/price-and-time.csv")
cents = lambda **who: "{:.1f}".format(1e4 * float(np.mean([float(x["US dollars"]) for x in price if x["US dollars"] and all(x[k] == v for k, v in who.items())])))
check("test 3, repaired definitions, loop agent", cents(test="3", desk="repaired desk"), "9.6")
check("test 3, repaired definitions, form agent", cents(test="3", desk="repaired desk, order slip"), "6.6")
got = [cents(test="1", platform=p, agent="form agent") for p in ("snowflake", "databricks", "fabric")]
check("test 1, form agent (paper: 7 to 8 cents)", got, ["7.5", "7.9", "7.4"])

print("5. Are the files complete?")
for n, rows_b in ((1, 2417), (2, 600), (3, 885), (5, 444), (6, 1918)):
    r = table(f"study-2-judge-b/test-{n}.csv")
    check(f"test {n}, verdicts of judge B, and how many without a reason", (len(r), sum(not x["reason of judge B"].strip() for x in r)), (rows_b, 0))
for n in (1, 2, 3, 5):
    loop = [x for x in price if x["test"] == str(n) and x["agent"] == "loop agent"]
    with zipfile.ZipFile(HERE / f"study-2-requests-price-time/test-{n}.zip") as z:
        found = [json.loads(z.read(f)) for f in z.namelist()]
    check(f"test {n}, replies of the loop agent in the zip and in the price list", sum(len(x) if isinstance(x, list) else 1 for x in found), len(loop))
print("\nEverything is the same as in the paper." if not bad else f"\n{len(bad)} NOT THE SAME: {bad}")
sys.exit(bool(bad))

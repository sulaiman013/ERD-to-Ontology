"""Counts the verdicts. Writes results/summary.md and results/results.csv.

    python tally.py --checklist 1       for a judge: is every code there, is every verdict spelled right? Tells nothing else
    python tally.py                     the count, after all judges are done
"""
import argparse
import csv
import sys
from collections import Counter

from common import DEEPSEEK, OPUS, PLACES, SETUPS, load, question_file, save

VERDICTS = ("good", "fair", "useless", "misleading")
KINDS = ("number", "word", "connection", "limit")
MODELS = {DEEPSEEK: "DeepSeek V4.1 Flash", OPUS: "Opus 5.6"}
DRAW = 5        # points, from TEST-DESIGN.md


def verdicts(label):
    """What one judge gave, and a list of what is wrong with it."""
    home = PLACES["home"]
    wanted = [x["code"] for q in load(home / f"judge/packet-{label}.json") for x in q["answers"]]
    path = home / f"judge/verdicts-{label}.json"
    if not path.exists():
        return {}, [f"{path.name} is missing"]
    given = load(path)
    count = Counter(v.get("code") for v in given)
    wrong = [f"{c}: no verdict" for c in wanted if not count[c]] + [f"{c}: {n} verdicts" for c, n in count.items() if n > 1] + [f"{c}: not in this packet" for c in count if c not in set(wanted)]
    wrong += [f"{v.get('code')}: '{v.get('verdict')}' is not one of {', '.join(VERDICTS)}" for v in given if v.get("verdict") not in VERDICTS]
    wrong += [f"{v.get('code')}: no 'why'" for v in given if not str(v.get("why") or "").strip()]
    return {v.get("code"): v for v in given}, wrong


def rows_of(name):
    home = PLACES["home"]
    about = {str(q["id"]): q for q in question_file(PLACES[name])[1]}
    out = []
    for m in sorted((home / "judge-map").glob("*.json")):
        given, wrong = verdicts(m.stem)
        if wrong:
            raise SystemExit(f"verdicts-{m.stem}.json is not ready: " + "; ".join(wrong[:10]))
        for code, path in load(m).items():
            a, v = load(home / path), given[code]
            q, steps = about[a["question_id"]], a["steps"]
            did = lambda what: [s for s in steps if s.get("action") == what and not s.get("bad") and not s.get("not_run")]
            pages = lambda what: list(dict.fromkeys(str(p["title"]) for s in did(what) for p in s.get("pages") or []))
            out.append({"judge": m.stem, "code": code, "path": path, "model": a["model"], "setup": a["setup"], "kind": q.get("kind", "?"), "person": q.get("person", "?"), "question_id": a["question_id"], "run": a["run"],
                        "verdict": v["verdict"], "why": v["why"], "end": a["action"], "steps": len(steps), "failed": sum(bool(s.get("bad")) for s in steps), "empty_checks": sum(bool(s.get("empty_check")) for s in steps),
                        "searches": len(did("search_ontology")), "opened": len(did("open_page")), "pages_found": "; ".join(pages("search_ontology")), "pages_opened": "; ".join(pages("open_page")),
                        "tokens_in": a["tokens_in"], "tokens_out": a["tokens_out"], "cost_usd": a["cost_usd"], "seconds": a["seconds"], "question": a["question"], "message": a["message"] or ""})
    return out


def table(head, rows):
    return "\n".join("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in [head, ["---"] * len(head), *rows]) + "\n"


def percent(rows, verdict="good"):
    return 100 * sum(r["verdict"] == verdict for r in rows) / len(rows) if rows else 0.0


def kappa(pairs):
    """Agreement beyond chance (Cohen)."""
    n = len(pairs)
    same, a, b = sum(x == y for x, y in pairs) / n, Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    chance = sum(a[v] * b[v] for v in VERDICTS) / n ** 2
    return 1.0 if chance == 1 else (same - chance) / (1 - chance)


def against(R, one, other):
    """One setup against another, question by question, over all runs of a model."""
    out, lines = [f"## {one} against {other}, question by question", ""], []
    share = lambda rows: percent(rows)
    for m in [m for m in MODELS if any(r["model"] == m for r in R)]:
        A, B = ([r for r in R if r["model"] == m and r["setup"] == s] for s in (one, other))
        ids = sorted({r["question_id"] for r in A} & {r["question_id"] for r in B})
        if not ids:
            continue
        won = lost = 0
        for q in ids:
            a, b = [r for r in A if r["question_id"] == q], [r for r in B if r["question_id"] == q]
            won, lost = won + (share(a) > share(b)), lost + (share(a) < share(b))
            good = lambda rows: f"{sum(r['verdict'] == 'good' for r in rows)} of {len(rows)}"
            bad = lambda rows: sum(r["verdict"] == "misleading" for r in rows)
            mark = "" if share(a) == share(b) else one if share(a) > share(b) else other
            lines.append([MODELS[m], q, a[0]["kind"], a[0]["question"], good(a), good(b), f"{bad(a)} / {bad(b)}", mark])
        gap = share(A) - share(B)
        out.append(f"- **{MODELS[m]}:** good {share(A):.0f}% against {share(B):.0f}%, {gap:+.1f} points: {'a draw' if abs(gap) <= DRAW else one + ' is better' if gap > 0 else other + ' is better'}. "
                   f"Misleading {percent(A, 'misleading'):.0f}% against {percent(B, 'misleading'):.0f}%. Questions better {won}, worse {lost}, the same {len(ids) - won - lost}.")
    return out + ["", table(["Model", "Question", "Kind", "Text", one, other, "misleading", "better"], lines)] if lines else []


def summary(all_rows):
    second = {r["path"]: r for r in all_rows if r["judge"] == "second"}
    R = [r for r in all_rows if r["judge"] != "second"]
    pick = lambda **w: [r for r in R if all(r[k] == v for k, v in w.items())]
    setups, models = [s for s in SETUPS if pick(setup=s)], [m for m in MODELS if pick(model=m)]
    count = lambda rows: [len(rows), *(sum(r["verdict"] == v for r in rows) for v in VERDICTS), f"{percent(rows):.0f}%", f"{percent(rows, 'misleading'):.0f}%"]
    mean = lambda rows, k: sum(r[k] for r in rows) / max(1, len(rows))
    out = ["# Part 6: the count", "", f"Written by `tally.py` from {len(R)} judged answers. Up to {DRAW} points is a draw.", "", "## By setup and model", "",
           table(["Model", "Setup", "answers", *VERDICTS, "good %", "misleading %"], [[MODELS[m], s, *count(pick(model=m, setup=s))] for m in models for s in setups if pick(model=m, setup=s)])]
    for field, values in (("kind", KINDS), ("person", None)):
        values = [v for v in (values or ()) if pick(**{field: v})] + sorted({r[field] for r in R} - set(values or ()))
        out += [f"## Good, and misleading, by {field}", "", table(["Model", "Setup", *values], [[MODELS[m], s, *(f"{percent(x):.0f}% ({percent(x, 'misleading'):.0f}%)" if (x := pick(model=m, setup=s, **{field: v})) else "" for v in values)] for m in models for s in setups])]
    out += against(R, "layer_ontology", "layer") + against(R, "layer_text", "layer_ontology")
    O = pick(setup="layer_ontology")
    if O:
        out += ["## How the ontology was used", "", table(["Model", "answers", "looked into it", "searches per answer", "pages opened per answer", "good when it looked", "good when it did not"],
                [[MODELS[m], len(x), f"{100 * sum(r['searches'] > 0 for r in x) / len(x):.0f}%", f"{mean(x, 'searches'):.1f}", f"{mean(x, 'opened'):.1f}", *(f"{percent(y):.0f}% of {len(y)}" for y in ([r for r in x if r["searches"]], [r for r in x if not r["searches"]]))] for m in models if (x := [r for r in O if r["model"] == m])])]
        ids = list(dict.fromkeys(r["question_id"] for r in sorted(O, key=lambda r: r["question_id"])))
        often = lambda rows, k: ", ".join(f"{t} ({n})" for t, n in Counter(t for r in rows for t in r[k].split("; ") if t).most_common(4)) or "none"
        out += ["Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.", "",
                table(["Question", "Text", "looked", "found", "opened"], [[q, x[0]["question"], f"{sum(r['searches'] > 0 for r in x)} of {len(x)}", often(x, "pages_found"), often(x, "pages_opened")] for q in ids for x in [[r for r in O if r["question_id"] == q]]])]
    out += ["## The way there", "", table(["Model", "Setup", "steps", "failed steps", "checks after nothing", "asked back", "said cannot", "no ending", "tokens read", "tokens written", "seconds"],
            [[MODELS[m], s, f"{mean(x, 'steps'):.1f}", f"{mean(x, 'failed'):.2f}", f"{mean(x, 'empty_checks'):.2f}", *(sum(r["end"] == e for r in x) for e in ("ask", "cannot", "none")), f"{mean(x, 'tokens_in'):,.0f}", f"{mean(x, 'tokens_out'):,.0f}", f"{mean(x, 'seconds'):.0f}"] for m in models for s in setups if (x := pick(model=m, setup=s))])]
    both = [(r, second[r["path"]]) for r in R if r["path"] in second]
    if both:
        pairs = [(a["verdict"], b["verdict"]) for a, b in both]
        out += ["## Two judges on the same answer", "", f"{sum(a == b for a, b in pairs)} of {len(pairs)} the same verdict ({100 * sum(a == b for a, b in pairs) / len(pairs):.0f}%), kappa {kappa(pairs):.2f}. "
                f"Good or not good: {sum((a == 'good') == (b == 'good') for a, b in pairs)} of {len(pairs)} the same.", ""]
        out += [f"- `{a['path']}`: {a['verdict']} / {b['verdict']}. {a['why']} / {b['why']}" for a, b in both if a["verdict"] != b["verdict"]] + [""]
    out += ["## Every misleading answer", ""] + [f"- `{r['path']}` {r['question']!r}: {r['why']}" for r in R if r["verdict"] == "misleading"] + [""]
    return "\n".join(out)


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--checklist")
    a.add_argument("--set", default="sealed")
    a = a.parse_args(argv)
    if a.checklist:
        _, wrong = verdicts(a.checklist)
        return print("Complete." if not wrong else "\n".join(wrong))
    rows, home = rows_of(a.set), PLACES["home"]
    text = summary(rows)
    save(home / "results/summary.md", text)
    with open(home / "results/results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(text.split("## Two judges")[0])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

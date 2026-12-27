"""Counts the verdicts. Writes results/summary.md and results/results.csv.

    python tally.py --checklist 1       for a judge: is every code there, is every verdict spelled right? Tells nothing else
    python tally.py                     the count of both rounds, after all judges are done
    python tally.py --set hundred       round 3: the 100 questions that every platform gets. Writes results-100/, and the anchors to ../../anchors/
"""
import argparse
import csv
import sys
from collections import Counter

import random

from common import DEEPSEEK, HERE, OPUS, PLACES, ROUND_2, SETUPS, TWELVE, load, question_file, save

VERDICTS = ("good", "fair", "useless", "misleading")
KINDS = ("number", "word", "connection", "limit")
MODELS = {DEEPSEEK: "DeepSeek V4.1 Flash", OPUS: "Opus 5.6"}
DRAW = 5        # points, from TEST-DESIGN.md
DRAWS = 10_000        # how often the questions are drawn again
STEPS = (("star", "raw"), ("star_described", "star"), ("layer", "star_described"), ("layer_ontology", "layer"), ("view", "star_described"), ("view_extras", "view"), ("view_ontology", "view_extras"))        # ranked for the bets
BESIDE = (("layer_text", "layer"), ("layer_ontology", "layer_text"), ("view", "layer"), ("view_ontology", "layer_ontology"))        # reported, not ranked
NEW = {"view": "view_from", "view_extras": "view_from_extras", "view_ontology": "view_from_ontology"}
STEPS_2, BESIDE_2 = (tuple(tuple(NEW.get(s, s) for s in pair) for pair in pairs) for pairs in (STEPS, BESIDE))        # the same steps with the view as it was asked in round 2
BETWEEN = tuple((new, old) for old, new in NEW.items())        # what the other form alone changes
PLACE_OF = {1: ("judge", "judge-map"), 2: ("judge-round-2", "judge-map-round-2"), 3: ("judge-100", "judge-map-100")}
# Round 3 follows the list of pieces in ../../../OBJECTIVE.md. The ontology stands on four grounds, every other piece on one.
ON_FOUR = (("raw_ontology", "raw"), ("star_ontology", "star_described"), ("layer_ontology", "layer"), ("view_from_ontology", "view_from_extras"))
OTHERS = (("clean", "raw"), ("star", "clean"), ("star_described", "star"), ("layer", "star_described"), ("view_from", "star_described"), ("view_from_extras", "view_from"))
STEPS_3 = OTHERS + ON_FOUR        # ranked for the bets in round 3
BESIDE_3 = (("layer_text", "layer"), ("layer_ontology", "layer_text"), ("star", "raw"), ("star_described", "clean"), ("layer", "star"), ("star_ontology", "layer"), ("layer_ontology", "star_ontology"), ("raw_ontology", "star_described"), ("view_from", "layer"), ("view_from_ontology", "layer_ontology"))
PIECES = {"raw": (), "clean": ("cleaning",), "star": ("cleaning", "star"), "star_described": ("cleaning", "star", "descriptions"), "layer": ("cleaning", "star", "list of numbers"), "raw_ontology": ("ontology",),
          "star_ontology": ("cleaning", "star", "descriptions", "ontology"), "layer_ontology": ("cleaning", "star", "list of numbers", "ontology"), "layer_text": ("cleaning", "star", "list of numbers", "pages as text"),
          "view_from": ("cleaning", "star", "list of numbers", "view"), "view_from_extras": ("cleaning", "star", "list of numbers", "view", "extras"), "view_from_ontology": ("cleaning", "star", "list of numbers", "view", "extras", "ontology")}        # what somebody has to make before the first question


SECONDS = ("second", "again", "100-second", "100-third", "100-rubric")        # judges whose verdicts are compared and not counted


def places(name):
    return {3: ("judge-100", "judge-map-100")} if name == "hundred" else {1: PLACE_OF[1], 2: PLACE_OF[2]}


def verdicts(label, rnd=1):
    """What one judge gave, and a list of what is wrong with it."""
    home = PLACES["home"]
    wanted = [x["code"] for q in load(home / f"{PLACE_OF[rnd][0]}/packet-{label}.json") for x in q["answers"]]
    path = home / f"{PLACE_OF[rnd][0]}/verdicts-{label}.json"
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
    origin = origins(about) if name == "hundred" else {}
    out = []
    for rnd, m in [(rnd, m) for rnd, (_, back) in places(name).items() for m in sorted((home / back).glob("*.json"))]:
        given, wrong = verdicts(m.stem, rnd)
        if wrong:
            raise SystemExit(f"verdicts-{m.stem}.json is not ready: " + "; ".join(wrong[:10]))
        for code, path in load(m).items():
            a, v = load(home / path), given[code]
            q, steps = about[a["question_id"]], a["steps"]
            did = lambda what: [s for s in steps if s.get("action") == what and not s.get("bad") and not s.get("not_run")]
            pages = lambda what: list(dict.fromkeys(str(p["title"]) for s in did(what) for p in s.get("pages") or []))
            hits, place, shown = [], [], None        # Databricks shows three entries at most, our search up to ten. So: how many came back, and was the opened one among the first three?
            for s in steps:
                if s in did("search_ontology"):
                    shown = [str(p["title"]) for p in s.get("pages") or []]
                    hits.append(len(shown))
                elif s in did("open_entry") and s.get("pages"):
                    title = str(s["pages"][0]["title"])
                    place.append("not searched" if shown is None else str(shown.index(title) + 1) if title in shown else "neighbour or other")
            out.append({"round": rnd, "judge": m.stem if rnd == 1 else "100-rubric" if rnd == 3 and m.stem.startswith("rubric") else f"100-{m.stem}" if rnd == 3 else "again" if a["setup"] not in ROUND_2 else f"round-2-{m.stem}", "code": code, "path": path, "model": a["model"], "setup": a["setup"], "kind": q.get("kind", "?"), "origin": origin.get(a["question_id"], "Part 7"), "seen": "unseen" if origin.get(a["question_id"], "") in UNSEEN else "known", "type": q.get("type", "?"), "traits": "; ".join(q.get("traits") or []), "person": q.get("person", "?"), "question_id": a["question_id"], "run": a["run"],
                        "verdict": v["verdict"], "why": v["why"], "end": a["action"], "steps": len(steps), "failed": sum(bool(s.get("bad")) for s in steps), "empty_checks": sum(bool(s.get("empty_check")) for s in steps),
                        "searches": len(did("search_ontology")), "opened": len(did("open_entry")), "pages_found": "; ".join(pages("search_ontology")), "pages_opened": "; ".join(pages("open_entry")), "entries_a_search_gave": "; ".join(map(str, hits)), "place_of_the_opened": "; ".join(place),
                        "tokens_in": a["tokens_in"], "tokens_out": a["tokens_out"], "cost_usd": a["cost_usd"], "seconds": a["seconds"], "question": a["question"], "message": a["message"] or ""})
    return out


UNSEEN = ("new", "Part 8")        # written after every setup was built, and seen by nobody who built one


def origins(about):
    """Where a question comes from, from its own field."""
    short = lambda o: "new" if o == "new" else "reworded" if o.startswith("reworded") else o.removeprefix("unchanged from ")
    return {i: short(q["origin"]) for i, q in about.items()}


def settle(rows):
    """Questions with a rubric in words have two judges for every answer. Where they differ, the third one decides."""
    other, last = ({r["path"]: r for r in rows if r["judge"] == j} for j in ("100-rubric", "100-third"))
    differ = 0
    for r in rows:
        if r["judge"] in SECONDS or r["path"] not in other:
            continue
        b = other[r["path"]]
        if r["verdict"] != b["verdict"]:
            differ += 1
            if r["path"] not in last:
                raise SystemExit("Two judges differ and there is no third one yet: python packets.py --set hundred --third")
            c = last[r["path"]]
            r.update(why=f"{c['why']} (Two judges differed: {r['verdict']} and {b['verdict']}, a third decided.)", verdict=c["verdict"])
    return len(other), differ


def in_other_words(R):
    """Five times two questions ask the same in other words. How often does a chatbot do equally well on both?"""
    names = sorted({t for r in R for t in r["traits"].split("; ") if t.startswith("pair:")})
    lines = []
    for m in MODELS:
        for s in TWELVE:
            both = one = none = 0
            for name in names:
                x = [r for r in R if r["model"] == m and r["setup"] == s and name in r["traits"].split("; ")]
                for n in {r["run"] for r in x}:
                    good = [r["verdict"] == "good" for r in x if r["run"] == n]
                    both, one, none = both + (sum(good) == 2), one + (sum(good) == 1), none + (sum(good) == 0)
            if both + one + none:
                lines.append([MODELS[m], s, both + one + none, both, one, none, f"{100 * (both + none) / (both + one + none):.0f}%"])
    return ["## The same question in other words", "", f"{len(names)} pairs. For each run: were both answers good, one, or none?", "", table(["Model", "Setup", "times", "both good", "only one", "none", "equally well"], lines)] if lines else []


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


def gap(R, model, one, other, verdict="good"):
    """The difference in points, and the range that holds 95 percent of it when the questions are drawn again. None when a setup is missing."""
    shares = {}
    for s in (one, other):
        for r in R:
            if r["model"] == model and r["setup"] == s:
                shares.setdefault(r["question_id"], {}).setdefault(s, []).append(r["verdict"] == verdict)
    each = [100 * (sum(q[one]) / len(q[one]) - sum(q[other]) / len(q[other])) for q in shares.values() if one in q and other in q]
    if not each:
        return None
    dice = random.Random(7)
    drawn = sorted(sum(dice.choices(each, k=len(each))) / len(each) for _ in range(DRAWS))
    return sum(each) / len(each), drawn[int(DRAWS * .025)], drawn[int(DRAWS * .975) - 1]


def word(points, low, high):
    return "a draw" if abs(points) <= DRAW else ("better" if points > 0 else "worse") if low > 0 or high < 0 else "points that way, not proven"


def mild(R):
    """The milder way of counting: what is right but not complete counts as good."""
    return [{**r, "verdict": "good" if r["verdict"] == "fair" else r["verdict"]} for r in R]


def steps(R, how="", ranked=STEPS, beside=BESIDE):
    """Every single step, best first. This is what the bets are counted by."""
    out = []
    for m in [m for m in MODELS if any(r["model"] == m for r in R)]:
        for title, pairs in ((f"the single steps, best first{how}", ranked), (f"beside them, not ranked{how}", beside)):
            lines = [(one, other, g, gap(R, m, one, other, "misleading")) for one, other in pairs if (g := gap(R, m, one, other))]
            if pairs is ranked:
                lines.sort(key=lambda x: -x[2][0])
            if lines:
                out += [f"## {MODELS[m]}: {title}", "", table(["Step", "good, points", "95 percent range", "says", "misleading, points", "95 percent range"],
                    [[f"{one} against {other}", f"{g[0]:+.1f}", f"{g[1]:+.0f} to {g[2]:+.0f}", word(*g), f"{b[0]:+.1f}", f"{b[1]:+.0f} to {b[2]:+.0f}"] for one, other, g, b in lines])]
    return out


def average(R, model, pairs, verdict="good"):
    """The mean gain of a piece over several grounds, and its range. The questions are drawn again, each with all its grounds."""
    each = {}
    for one, other in pairs:
        share = {}
        for r in R:
            if r["model"] == model and r["setup"] in (one, other):
                share.setdefault(r["question_id"], {}).setdefault(r["setup"], []).append(r["verdict"] == verdict)
        for q, s in share.items():
            if one in s and other in s:
                each.setdefault(q, []).append(100 * (sum(s[one]) / len(s[one]) - sum(s[other]) / len(s[other])))
    each = [sum(v) / len(v) for v in each.values() if len(v) == len(pairs)]
    if not each:
        return None
    dice = random.Random(7)
    drawn = sorted(sum(dice.choices(each, k=len(each))) / len(each) for _ in range(DRAWS))
    return sum(each) / len(each), drawn[int(DRAWS * .025)], drawn[int(DRAWS * .975) - 1]


def the_bet(R, how):
    """The ontology with its best and its average gain, next to every other piece. It has four chances to be the best, so the average counts for more."""
    out = [f"## The bet, {how}: the ontology on four grounds against every other piece", ""]
    for m in [m for m in MODELS if any(r["model"] == m for r in R)]:
        four = [(p, g) for p in ON_FOUR if (g := gap(R, m, *p))]
        rest = [(p, g) for p in OTHERS if (g := gap(R, m, *p))]
        if len(four) < len(ON_FOUR) or not rest:
            continue
        mean, bad = average(R, m, ON_FOUR), average(R, m, ON_FOUR, "misleading")
        best = max(four, key=lambda x: x[1][0])
        place = lambda v: 1 + sum(g[0] > v for _, g in rest)
        lines = [[f"**ontology, average of {len(four)}**", f"{mean[0]:+.1f}", f"{mean[1]:+.0f} to {mean[2]:+.0f}", word(*mean), f"{bad[0]:+.1f}", f"place {place(mean[0])} of {len(rest) + 1}"],
                 [f"**ontology, its best** ({best[0][0]} against {best[0][1]})", f"{best[1][0]:+.1f}", f"{best[1][1]:+.0f} to {best[1][2]:+.0f}", word(*best[1]), f"{gap(R, m, *best[0], 'misleading')[0]:+.1f}", f"place {place(best[1][0])} of {len(rest) + 1}"]]
        lines += [[f"{a} against {b}", f"{g[0]:+.1f}", f"{g[1]:+.0f} to {g[2]:+.0f}", word(*g), f"{gap(R, m, a, b, 'misleading')[0]:+.1f}", ""] for (a, b), g in sorted(rest, key=lambda x: -x[1][0])]
        out += [f"**{MODELS[m]}**", "", table(["Piece", "good, points", "95 percent range", "says", "misleading, points", "place among the pieces"], lines)]
    return out


def mixes(R, how):
    """Which mix is enough? Everything within the draw limit of the best one, fewest pieces first, then the lowest cost."""
    out = [f"## Which mix is enough, {how}", "", f"Within {DRAW} points of the best one, fewest pieces first. The pieces are what somebody has to make before the first question. For Opus the cost is the list price.", ""]
    for m in [m for m in MODELS if any(r["model"] == m for r in R)]:
        by = {s: x for s in TWELVE if (x := [r for r in R if r["model"] == m and r["setup"] == s])}
        top = max(percent(x) for x in by.values())
        cost = lambda s: 1000 * sum(r["cost_usd"] for r in by[s]) / len(by[s])
        near = sorted([s for s in by if top - percent(by[s]) <= DRAW + 1e-9], key=lambda s: (len(PIECES[s]), cost(s)))
        out += [f"**{MODELS[m]}**, best {top:.1f}%", "", table(["Setup", "good %", "misleading %", "pieces", "which", "dollars per 1,000 answers"],
                [[s, f"{percent(by[s]):.1f}%", f"{percent(by[s], 'misleading'):.1f}%", len(PIECES[s]), ", ".join(PIECES[s]) or "none", f"{cost(s):.2f}"] for s in near])]
    return out


def two_ais(R, how):
    """How far does each piece close the distance between the cheap and the expensive AI?"""
    a, b = MODELS
    lines = []
    for s in TWELVE:
        x, y = ([r for r in R if r["model"] == m and r["setup"] == s] for m in (a, b))
        if x and y:
            lines.append([s, f"{percent(x):.1f}%", f"{percent(y):.1f}%", f"{percent(y) - percent(x):+.1f}", f"{percent(x, 'misleading'):.1f}%", f"{percent(y, 'misleading'):.1f}%"])
    return [f"## The cheap AI and the expensive one, {how}", "", table(["Setup", f"{MODELS[a]} good", f"{MODELS[b]} good", "distance, points", f"{MODELS[a]} misleading", f"{MODELS[b]} misleading"], lines)] if lines else []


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
    second, again = ({r["path"]: r for r in all_rows if r["judge"] in j} for j in (("second", "100-second"), ("again",)))
    R = [r for r in all_rows if r["judge"] not in SECONDS]
    hundred = any(r["round"] == 3 for r in R)
    pick = lambda **w: [r for r in R if all(r[k] == v for k, v in w.items())]
    setups, models = [s for s in (TWELVE if hundred else SETUPS) if pick(setup=s)], [m for m in MODELS if pick(model=m)]
    count = lambda rows: [len(rows), *(sum(r["verdict"] == v for r in rows) for v in VERDICTS), f"{percent(rows):.0f}%", f"{percent(rows, 'misleading'):.0f}%"]
    mean = lambda rows, k: sum(r[k] for r in rows) / max(1, len(rows))
    out = ["# Part 7: the count", "", f"Written by `tally.py` from {len(R)} judged answers. Up to {DRAW} points is a draw." + (" Judge A alone. Whether a step is proven stands in three-checks.md, which also asks judge B." if hundred else ""), "", "## By setup and model", "",
           table(["Model", "Setup", "answers", *VERDICTS, "good %", "misleading %"], [[MODELS[m], s, *count(pick(model=m, setup=s))] for m in models for s in setups if pick(model=m, setup=s)])]
    for field, values in (("kind", KINDS), ("person", None), *((("seen", ("known", "unseen")), ("origin", None), ("type", None)) if hundred else ())):
        values = [v for v in (values or ()) if pick(**{field: v})] + sorted({r[field] for r in R} - set(values or ()))
        out += [f"## Good, and misleading, by {field}", "", table(["Model", "Setup", *values], [[MODELS[m], s, *(f"{percent(x):.0f}% ({percent(x, 'misleading'):.0f}%)" if (x := pick(model=m, setup=s, **{field: v})) else "" for v in values)] for m in models for s in setups])]
    if hundred:
        for how, X in (("strict", R), ("mild, fair counted as good", mild(R))):
            out += the_bet(X, how) + steps(X, f", {how}", STEPS_3, BESIDE_3) + mixes(X, how) + two_ais(X, how)
        for part in ("known", "unseen"):
            for how, X in (("strict", R), ("mild", mild(R))):
                out += steps([r for r in X if r["seen"] == part], f", {how}, only {part} questions", STEPS_3, BESIDE_3) + the_bet([r for r in X if r["seen"] == part], f"{how}, only {part} questions")
        traits = sorted({x for r in R for x in r["traits"].split("; ") if x and not x.startswith("pair:")})
        out += ["## Good, and misleading, by trait", "", table(["Model", "Setup", *traits], [[MODELS[m], s, *(f"{percent(x):.0f}% ({percent(x, 'misleading'):.0f}%)" for v in traits for x in [[r for r in pick(model=m, setup=s) if v in r["traits"].split("; ")]])] for m in models for s in setups])]
        out += in_other_words(R)
    else:
        out += steps(R, ", round 1")
    if not hundred and any(r["setup"] in ROUND_2 for r in R):
        out += steps(R, ", with the view as asked in round 2", STEPS_2, BESIDE_2) + steps(R, ", round 2 against round 1", BETWEEN, ())
    if not hundred:
        out += steps(mild(R), ", round 1, fair counted as good")
    if not hundred and any(r["setup"] in ROUND_2 for r in R):
        out += steps(mild(R), ", with the view as asked in round 2, fair counted as good", STEPS_2, BESIDE_2) + steps(mild(R), ", round 2 against round 1, fair counted as good", BETWEEN, ())
    for pair in (("clean", "raw"), ("star", "clean"), *ON_FOUR[:2], ("layer_ontology", "layer"), ("view_ontology", "view_extras"), ("layer_text", "layer_ontology"), ("view", "layer"), ("view_extras", "view"), ("view_from", "star_described"), ("view_from", "view"), ("view_from_ontology", "view_from_extras")):
        out += against(R, *pair)
    for with_it in ("raw_ontology", "star_ontology", "layer_ontology", "view_ontology", "view_from_ontology"):
        O = pick(setup=with_it)
        if not O:
            continue
        out += [f"## How the ontology was used in {with_it}", "", table(["Model", "answers", "looked into it", "searches per answer", "pages opened per answer", "good when it looked", "good when it did not"],
                [[MODELS[m], len(x), f"{100 * sum(r['searches'] > 0 for r in x) / len(x):.0f}%", f"{mean(x, 'searches'):.1f}", f"{mean(x, 'opened'):.1f}", *(f"{percent(y):.0f}% of {len(y)}" for y in ([r for r in x if r["searches"]], [r for r in x if not r["searches"]]))] for m in models if (x := [r for r in O if r["model"] == m])])]
        lines = []
        for m in models:
            x = [r for r in O if r["model"] == m]
            hits, place = ([v for r in x for v in r[k].split("; ") if v] for k in ("entries_a_search_gave", "place_of_the_opened"))
            if hits:
                lines.append([MODELS[m], len(hits), f"{sum(map(int, hits)) / len(hits):.1f}", sum(int(h) <= 3 for h in hits), len(place), sum(p in ("1", "2", "3") for p in place), sum(p.isdigit() and int(p) > 3 for p in place), sum(not p.isdigit() for p in place)])
        out += [table(["Model", "searches", "entries a search gave", "of them three or fewer", "pages opened", "from the first three", "from place 4 to 10", "a neighbour or another way"], lines)] if lines else []
        ids = list(dict.fromkeys(r["question_id"] for r in sorted(O, key=lambda r: r["question_id"])))
        often = lambda rows, k: ", ".join(f"{t} ({n})" for t, n in Counter(t for r in rows for t in r[k].split("; ") if t).most_common(4)) or "none"
        out += ["Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.", "",
                table(["Question", "Text", "looked", "found", "opened"], [[q, x[0]["question"], f"{sum(r['searches'] > 0 for r in x)} of {len(x)}", often(x, "pages_found"), often(x, "pages_opened")] for q in ids for x in [[r for r in O if r["question_id"] == q]]])]
    out += ["## The way there", "", table(["Model", "Setup", "steps", "failed steps", "checks after nothing", "asked back", "said cannot", "no ending", "tokens read", "tokens written", "seconds"],
            [[MODELS[m], s, f"{mean(x, 'steps'):.1f}", f"{mean(x, 'failed'):.2f}", f"{mean(x, 'empty_checks'):.2f}", *(sum(r["end"] == e for r in x) for e in ("ask", "cannot", "none")), f"{mean(x, 'tokens_in'):,.0f}", f"{mean(x, 'tokens_out'):,.0f}", f"{mean(x, 'seconds'):.0f}"] for m in models for s in setups if (x := pick(model=m, setup=s))])]
    for others, title in ((second, "Two judges on the same answer"), (again, "Were the judges of round 2 equally strict? Answers of round 1, judged again without anybody being told")):
        both = [(r, others[r["path"]]) for r in R if r["path"] in others]
        if not both:
            continue
        pairs = [(a["verdict"], b["verdict"]) for a, b in both]
        out += [f"## {title}", "", f"{sum(a == b for a, b in pairs)} of {len(pairs)} the same verdict ({100 * sum(a == b for a, b in pairs) / len(pairs):.0f}%), kappa {kappa(pairs):.2f}. "
                f"Good or not good: {sum((a == 'good') == (b == 'good') for a, b in pairs)} of {len(pairs)} the same.", "",
                f"Good: {sum(a == 'good' for a, _ in pairs)} the first time, {sum(b == 'good' for _, b in pairs)} the second time. Misleading: {sum(a == 'misleading' for a, _ in pairs)} and {sum(b == 'misleading' for _, b in pairs)}.", ""]
        out += [f"- `{a['path']}`: {a['verdict']} / {b['verdict']}. {a['why']} / {b['why']}" for a, b in both if a["verdict"] != b["verdict"]] + [""]
    out += ["## Every misleading answer", ""] + [f"- `{r['path']}` {r['question']!r}: {r['why']}" for r in R if r["verdict"] == "misleading"] + [""]
    return "\n".join(out)


def anchor_file(home):
    """Snowflake came first: its anchors lie in pilot/anchors/ and go to every other platform. Another platform keeps its own beside its runner and never writes there."""
    return home.parent.parent / "anchors/anchors.json" if home == HERE and home.parent.name == "part-7" else home / "anchors.json"


def anchors(rows):
    """100 judged answers, one for each question, on which two judges agreed. They go into the packets of the other platforms without a word,
    so that one can see whether the judges there are as strict. The verdicts are taken as evenly as the agreement allows."""
    first, second = {r["path"]: r for r in rows if r["judge"] not in SECONDS}, [r for r in rows if r["judge"] in ("100-second", "100-rubric")]
    by, count, out = {}, Counter(), []
    for r in second:
        if first[r["path"]]["verdict"] == r["verdict"]:
            by.setdefault(r["question_id"], []).append(first[r["path"]])
    for q in sorted(by, key=lambda q: (len({r["verdict"] for r in by[q]}), q)):
        r = min(by[q], key=lambda r: (count[r["verdict"]], r["path"]))
        count[r["verdict"]] += 1
        out.append({k: r[k] for k in ("question_id", "path", "model", "setup", "end", "message", "verdict", "why")})
    return out


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--checklist")
    a.add_argument("--set", default="sealed")
    a.add_argument("--round", type=int, default=1)
    a = a.parse_args(argv)
    if a.checklist:
        _, wrong = verdicts(a.checklist, a.round)
        return print("Complete." if not wrong else "\n".join(wrong))
    rows, home = rows_of(a.set), PLACES["home"]
    twice, differ = settle(rows)
    if twice:
        print(f"Rubric questions: {twice} answers with two judges, {differ} times they differed and a third decided.")
    text, to = summary(rows), "results-100" if a.set == "hundred" else "results"
    if a.set == "hundred":
        chosen = anchors(rows)
        save(anchor_file(home), chosen)
        print(f"{len(chosen)} anchors:", dict(Counter(r["verdict"] for r in chosen)))
    save(home / f"{to}/summary.md", text)
    files = {"results.csv": rows} if a.set != "hundred" else {"results.csv": [r for r in rows if r["judge"] not in SECONDS], "second-judges.csv": [r for r in rows if r["judge"] in SECONDS]}        # round 3: one line for every answer
    for name, lines in files.items():
        with open(home / f"{to}/{name}", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(lines)
    print(text.split("## Two judges")[0])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

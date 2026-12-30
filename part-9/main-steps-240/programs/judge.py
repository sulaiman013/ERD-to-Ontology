"""Judges and counts the steps of Study 1 on the independent questions.   python judge.py pack | main | second --budget X | third | count"""
import json, random, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
P, OLD = HERE.parent, HERE.parent / "table-only"
sys.path.insert(0, str(P / "final-three"))
import judge as j
J = HERE / "judge"
j.PACK, j.MAIN, j.SECOND, j.WHERE = J / "packets.json", J / "main", J / "second", J / "where.json"
END = {"answer": "answers", "ask": "asks back", "cannot": "says it cannot"}
# short name -> (folder, runs). The two old ones were answered in ../table-only
DESKS = {"S1": (HERE / "runs/deepseek_raw", 2), "S2": (HERE / "runs/deepseek_clean", 2), "S4": (HERE / "runs/deepseek_star_described", 2), "S5": (HERE / "runs/deepseek_layer", 2),
         "S9": (OLD / "runs/pages-original_metrics-original", 2), "S9 repaired": (OLD / "runs/pages-repaired_metrics-repaired", 2), "frontier S1": (HERE / "runs/opus_raw", 1), "frontier S9": (HERE / "runs/opus_layer_text", 1)}
exam = lambda: j.load(OLD / "exam.json")


def answers():
    for x in exam():
        for desk, (folder, runs) in DESKS.items():
            for r in range(1, runs + 1): yield x, desk, r, j.load(folder / f"{x['id']}-{r}.json")


def pack():
    if j.PACK.exists(): raise SystemExit("The packets are there.")
    _, _, bare = j.series()
    dice, used, where, by = random.SystemRandom(), set(), {}, defaultdict(list)
    for x, desk, r, d in answers():
        while (c := "".join(dice.choices("abcdefghjkmnpqrstuvwxyz23456789", k=5))) in used: pass
        used.add(c); where[c] = {"q": x["id"], "desk": desk, "run": r}
        by[x["id"]].append({"code": c, "kind": END.get(d.get("action"), "gave no answer"), "reply": bare(d["reply"])})
    packs = []
    for x in exam():
        dice.shuffle(by[x["id"]]); k = x["key"]
        packs.append({"name": x["id"], "key": {"id": x["id"], "text": x["text"], "wants": x["wish"], "readings": [{"reading": r["reading"], "right_answer": r["answer"]} for r in k["readings"]], **{f: k.get(f) for f in ("must_say", "ask_ok", "refuse_ok", "incomplete", "would_mislead")}},
                      "question": {"question_id": x["id"], "question": x["text"], "history": None}, "answers": by[x["id"]]})
    J.mkdir(exist_ok=True); j.PACK.write_text(json.dumps(packs, ensure_ascii=False, indent=1), encoding="utf-8"); j.WHERE.write_text(json.dumps(where), encoding="utf-8")
    print(len(packs), "packets,", len(where), "replies", dict(Counter(w["desk"] for w in where.values())), "| after ten minutes:", dict(Counter(desk for _, desk, _, d in answers() if d.get("missing"))))
    # judge B read the two old setups already, each reply alone: its verdicts are carried over to the new codes
    old_where, back = j.load(OLD / "judge/where.json"), {(w["q"], w["desk"], w["run"]): c for c, w in where.items()}; j.SECOND.mkdir(exist_ok=True); n = 0
    names = {"pages-original_metrics-original": "S9", "pages-repaired_metrics-repaired": "S9 repaired"}
    for f in (OLD / "judge/second").glob("*.json"):
        w = old_where[f.stem]
        if w["desk"] in names: code = back[w["q"], names[w["desk"]], w["run"]]; (j.SECOND / f"{code}.json").write_text(json.dumps({**j.load(f), "code": code}, ensure_ascii=False), encoding="utf-8"); n += 1
    print("verdicts of judge B carried over:", n)


def third():
    """Without AI: do the numbers of one right reading stand in the reply? Only readings with one to eight numbers that are not zero."""
    j.series(); import program_c as c
    can, said = {}, {}
    for x in exam():
        sets = [s for s in ([n for n in r.get("numbers") or [] if n] for r in x["key"]["readings"]) if 1 <= len(s) <= 8]
        if sets: can[x["id"]] = sets
    for x, desk, r, d in answers():
        if x["id"] in can: t = c.Text(d["reply"]); said[x["id"], desk, r] = any(all(bool(c.places_of_number(v, t)) for v in s) for s in can[x["id"]])
    (J / "third.json").write_text(json.dumps([[*k, v] for k, v in said.items()]), encoding="utf-8"); print(len(can), "questions can be checked")


def draws(cells, weight, times=5000):
    import numpy as np
    qs = sorted(cells); m = np.array([[sum(cells[q][d]) / len(cells[q][d]) for d in weight] for q in qs], float); w = np.array(list(weight.values()))
    v = 100 * m @ w; g = np.sort(v[np.random.default_rng(2).integers(0, len(v), (times, len(v)))].mean(1))
    return [float(v.mean()), float(g[int(.025 * times)]), float(g[int(.975 * times)])]


STEPS = {"preparing the tables S1-S2": ("S2", "S1"), "definitions in the prompt S5-S9": ("S9", "S5"), "star and descriptions S2-S4": ("S4", "S2"), "coded layer, not the star S4-S5": ("S5", "S4"), "all of it S1-S9": ("S9", "S1"),
         "repair S9": ("S9 repaired", "S9"), "frontier, all of it S1-S9": ("frontier S9", "frontier S1"), "frontier minus economy, both S9": ("frontier S9", "S9"), "frontier S9 minus economy repaired": ("frontier S9", "S9 repaired"),
         "economy S9 minus frontier S1": ("S9", "frontier S1"), "economy repaired minus frontier S1": ("S9 repaired", "frontier S1"), "frontier minus economy, both S1": ("frontier S1", "S1")}


def count():
    w, group, date = j.load(j.WHERE), {x["id"]: x["group"] for x in exam()}, set(j.load(HERE / "date-questions.json"))
    A = {c["code"]: c["verdict"] for p in j.MAIN.glob("*.json") for c in j.load(p)}; B = {p.stem: j.load(p)["verdict"] for p in j.SECOND.glob("*.json")}
    C = {(q, d, r): v for q, d, r, v in j.load(J / "third.json")}
    votes = {n: {(w[c]["q"], w[c]["desk"], w[c]["run"]): v for c, v in V.items()} for n, V in (("A", A), ("B", B))}
    out = {"questions": len(group), "date questions": len(date), "verdicts": {"A": len(A), "B": len(B), "of": len(w)}, "level": {}, "gain": {}}; print(out)
    def table(name, words, test):
        for g, keep in (("all", lambda q: True), ("without date questions", lambda q: q not in date), ("date questions", lambda q: q in date), ("original", lambda q: group[q] == "original")):
            cells = defaultdict(lambda: defaultdict(list))
            for (q, d, r), v in words.items():
                if keep(q): cells[q][d].append(int(test(v)))
            cells = {q: c for q, c in cells.items() if len(c) == len(DESKS)}
            if not cells: continue
            lev = out["level"][f"{name} | {g}"] = {"n": len(cells), **{d: 100 * sum(sum(c[d]) / len(c[d]) for c in cells.values()) / len(cells) for d in DESKS}}
            gain = out["gain"][f"{name} | {g}"] = {s: draws(cells, {a: 1, b: -1}) for s, (a, b) in STEPS.items()}
            print(f"\n{name}, {g}, {len(cells)} questions: " + ", ".join(f"{k} {v:.1f}" for k, v in lev.items() if k != "n"))
            for s in STEPS if g == "all" else list(STEPS)[:5]: print("    {:38} {:+.1f} ({:+.1f} to {:+.1f})".format(s, *gain[s]))
    for n, v in votes.items():
        for kind, test in (("good", lambda z: z == "good"), ("lenient", lambda z: z in ("good", "fair")), ("misleading", lambda z: z == "misleading")): table(f"{kind} {n}", v, test)
    table("numbers C", C, bool)
    both = [k for k in votes["A"] if k in votes["B"]]; s = [(votes["A"][k] == "good", votes["B"][k] == "good") for k in both]; n = len(s); same = sum(a == b for a, b in s) / n; x, y = sum(a for a, _ in s) / n, sum(b for _, b in s) / n
    e = x * y + (1 - x) * (1 - y); out["agree"] = [100 * same, (same - e) / (1 - e)]; print("\nA and B agree on good or not good: {:.1f} %, kappa {:.2f}".format(*out["agree"]))
    money = defaultdict(list)
    for _, desk, _, d in answers():
        if d.get("usd"): money[desk].append(d["usd"])
    out["cents for 100"] = {d: 1e4 * sum(v) / len(v) for d, v in money.items()}; print(out["cents for 100"])
    (HERE / "result.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {"pack": pack, "main": lambda: j.main_judge(3000, 14), "second": lambda: j.second_judge(float(sys.argv[sys.argv.index("--budget") + 1])), "third": third, "count": count}[sys.argv[1]]()

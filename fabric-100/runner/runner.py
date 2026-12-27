"""Asks every question in all twelve setups with two models and saves every step. The runner of Part 7 with a connection to Microsoft Fabric.
The loop (parse, Bench, how an answer is made) is the same code, and --check compares its fingerprint with ../../four-platforms-version.json.

    python runner.py --check                                              is every part there? No AI is called
    python runner.py --set open --models deepseek --questions O1,O2       a tryout
    python runner.py --freeze                                             once, before the run that counts
    python runner.py --set hundred --models deepseek,opus                 the run that counts (3 runs and 1 run)
    python runner.py --set hundred --models deepseek,opus --patient 30    the same over hours or days: when the capacity says no, it asks again every 30 minutes
    python runner.py --reuse                                              brings over answers of a stopped run (runs-hundred-stopped-*) when question, history and prompt are the same

    options: --setups layer,view_from  --runs 1  --seconds 540  --budget-openrouter 3  --budget-claude 60

An answer that is saved is kept, so the same command finishes a run that was stopped. When Fabric, the key or the plan does not go on,
the run ends with a word about it (exit code 3, or 4 when a budget is used). Such a question is not counted as a wrong answer: it is asked again next time.
"""
import argparse
import collections
import concurrent.futures as cf
import datetime
import json
import random
import re
import sys
import threading
import time

import door
import guard
import models
import prompts
from common import CLEAN, DEEPSEEK, MODELS, OPUS, OURS, PILOT, PLACES, RAW, ROUND_4, RUNS, SETUPS, STAR, VIEWS, Stop, digest, load, question_file, questions, read, save

SAVED_ROWS = 200
EMPTY = ("It came back empty, or with an empty column. That can be the right answer. It can also mean that the data does not reach that far, or that something was missed. First and last date in the data:\n{dates}\n"
         "Check once: ask again, or the same way if you are sure, or go to an ending.")
ONE_MORE = "It failed: {why}\nYou have one more try."
NO_MORE = "It failed again: {why}\nThere are no more tries. Go to an ending."


def plain(v):
    return v if v is None or isinstance(v, (bool, int, float, str)) else str(v)


def blank(rows):
    """No rows at all, or a column without a single value."""
    return not rows or any(all(c is None for c in column) for column in zip(*rows))


def parse(text):
    """The first JSON object in the reply. What a model writes after it is made up, because nothing has come back yet.
    Plain words without JSON count as an answer: a person would read them."""
    if "{" not in text:
        if text.strip():
            return {"action": "answer", "message": text.strip(), "plain_words": True}
        raise ValueError("the reply was empty")
    reader, at = json.JSONDecoder(strict=False), text.find("{")
    while at >= 0:
        try:
            d, _ = reader.raw_decode(text, at)
        except ValueError:
            at = text.find("{", at + 1)
            continue
        if isinstance(d, dict) and "action" in d:
            return d
        at = text.find("{", at + 1)
    raise ValueError("the reply was not the JSON object that was asked for")


class Bench:
    """Everything a setup can use."""

    def __init__(self, sql, ontology):
        self.sql, self.ontology, self.lock, self.known = sql, ontology, threading.Lock(), {}

    def dates(self, setup):
        """First and last day of the dates. For the layer and the view without the names of the tables behind them."""
        schema = prompts.PLACE.get(setup) if prompts.PLACE.get(setup) in (RAW, CLEAN) else STAR
        with self.lock:
            if schema not in self.known:
                columns = [(t, c) for t, about in prompts.context()["tables"][schema].items() if t != "dim_date" for c in about["dates"]]
                self.known[schema] = [r for r in self.sql.dates(schema, columns) if r[1] is not None]
        rows = self.known[schema]
        if schema == STAR and not setup.startswith("star"):
            wide = {}
            for name, low, high in rows:
                name = name.split(".")[1].replace("_", " ")
                a, b = wide.get(name, (low, high))
                wide[name] = (min(a, low), max(b, high))
            rows = [(n, a, b) for n, (a, b) in wide.items()]
        return "\n".join(f"- {n}: {str(a)[:10]} to {str(b)[:10]}" for n, a, b in rows)

    def act(self, setup, d, question):
        """Does what the AI asked for. Gives back what to save, with 'back' as the text for the AI and 'bad' when it failed."""
        action, who, start = d["action"], setup, time.time()
        got = {"sent": None, "columns": None, "rows": None, "row_count": None, "note": None, "bad": None, "refused": False, "kept": None, "statements": [], "pages": None}
        try:
            if action == "sql":
                got["sent"] = d.get("sql")
                a = self.sql.run(got["sent"], prompts.PLACE[setup], who)
                got.update(kept=a["kept"], statements=[{"ms": a["ms"], "kept": a["kept"]}])
            elif action == "ask_layer":
                got["sent"] = d.get("request")
                a = self.layer(got, who)
            elif action == "search_ontology":
                got["sent"] = d.get("query")
                if not isinstance(got["sent"], str) or not got["sent"].strip():
                    raise door.Failed("The search holds no words.")
                found, got["kept"] = self.ontology.search(got["sent"], who)
                got["pages"] = [{"title": e["name"]} for e in found]
                return {**got, "back": prompts.search_text(found), "seconds": round(time.time() - start, 2)}
            else:
                got["sent"] = d.get("entry")
                if not isinstance(got["sent"], str) or not got["sent"].strip():
                    raise door.Failed("The name of an entry is missing. A search shows the names.")
                found, got["kept"] = self.ontology.open(got["sent"].strip(), who)
                got["pages"] = [{"title": found["name"]}]
                return {**got, "back": prompts.entry_text(found), "seconds": round(time.time() - start, 2)}
        except (door.Failed, guard.NotAllowed) as e:
            return {**got, "bad": str(e), "seconds": round(time.time() - start, 2)}
        except Exception as e:
            if type(e).__name__ != "Refused":
                return {**got, "bad": f"{type(e).__name__}: {e}"[:600], "fault": True, "seconds": round(time.time() - start, 2)}
            why = " ".join(str(x) for x in (getattr(e, "reason", None) or e, getattr(e, "instead", None)) if x)
            return {**got, "bad": f"The layer says no. {why}", "refused": True, "seconds": round(time.time() - start, 2)}
        rows = [[plain(v) for v in row] for row in a["rows"]]
        shown = {"columns": a["columns"], "rows": rows, "note": a.get("note"), "more": a.get("more")}
        return {**got, "columns": a["columns"], "rows": rows[:SAVED_ROWS], "row_count": len(rows), "note": a.get("note"), "empty": blank(rows), "back": prompts.result_text(shown), "seconds": round(time.time() - start, 2)}

    def layer(self, got, who):
        def run_sql(statement):
            a = self.sql.run(statement, STAR, who)
            got["statements"].append({"ms": a["ms"], "kept": a["kept"], "sql": statement})
            if a["more"]:
                raise door.Failed(f"The answer has more than {door.ROW_LIMIT:,} rows.")
            return {"columns": a["columns"], "rows": a["rows"]}
        return prompts.layer_module("calculator").answer(got["sent"], run_sql)


class Purse:
    """Stops before the budget is used. For Claude these are list prices, a measure of use: the plan pays."""

    def __init__(self, budget, home):
        self.budget, self.used, self.lock = budget, {m: 0.0 for m in budget}, threading.Lock()
        for path in [*home.glob("runs-*/*/*/*.json"), *home.glob("unfinished/*.json")]:
            d = load(path)
            if d.get("model") in self.used and not d.get("reused_from"):
                self.used[d["model"]] += d.get("cost_usd") or 0

    def check(self, model):
        if self.used[model] >= self.budget[model]:
            raise Stop(f"the budget for {model} is used: ${self.used[model]:.2f} of ${self.budget[model]:.2f}")

    def add(self, model, cost):
        with self.lock:
            self.used[model] += cost


class Runner:
    def __init__(self, asked, out, bench, setups, budget, call=None, pause=time.sleep):
        self.asked, self.out, self.bench, self.call, self.pause = asked, out, bench, call or models.CALL, pause
        self.system = {s: prompts.system_prompt(s) for s in setups}
        self.sha = {s: digest(t) for s, t in self.system.items()}
        for s, t in self.system.items():
            save(PLACES["home"] / f"prompts/{self.sha[s][:16]}.txt", t)
        self.purse, self.halted, self.until = Purse(budget, PLACES["home"]), {}, None

    def ask(self, model, setup, prompt):
        for wait in (5, 20, 60, None):
            if model in self.halted:
                raise Stop(self.halted[model])
            self.purse.check(model)
            try:
                got = self.call[model](self.system[setup], prompt)
                self.purse.add(model, got["cost_usd"])
                return got
            except Exception:
                if wait is None:
                    raise
                self.pause(wait)

    def answer(self, model, setup, qid, n, rec):
        """The loop: at most eight steps, one more try after a failure, one check after an empty result."""
        q = self.asked[qid]
        rec.update(model=model, setup=setup, question_id=qid, question=q["question"], history=q["history"], run=n, system=self.sha[setup], started=datetime.datetime.now().isoformat(timespec="seconds"),
                   action=None, message=None, steps=[], tokens_in=0, tokens_out=0, tokens_cached=0, cost_usd=0.0, model_seconds=0.0)
        failed_before = checked = closed = False
        while len(rec["steps"]) < prompts.STEPS:
            prompt = prompts.step_prompt(q["question"], q["history"], rec["steps"])
            said = self.ask(model, setup, prompt)
            for k in ("tokens_in", "tokens_out", "tokens_cached", "cost_usd"):
                rec[k] += said[k]
            rec["model_seconds"] = round(rec["model_seconds"] + said["seconds"], 2)
            step = {"prompt": prompt, "raw": said["text"], "said": said["text"], "ai": {k: v for k, v in said.items() if k != "text"}}
            rec["steps"].append(step)
            last = len(rec["steps"]) == prompts.STEPS
            try:
                d = parse(said["text"])
                action = d.get("action")
                step.update(action=action, said=said["text"] if d.get("plain_words") else json.dumps(d, ensure_ascii=False))
                if action in prompts.ENDINGS:
                    if not isinstance(d.get("message"), str) or not d["message"].strip():
                        raise ValueError("the ending has no message")
                    rec.update(action=action, message=d["message"].strip())
                    return rec
                if action not in prompts.ACTIONS[setup]:
                    raise ValueError(f"there is no action {action!r} here")
            except ValueError as e:
                got = {"bad": f"{str(e)[0].upper()}{str(e)[1:]}. Reply with one JSON object from the list."}
            else:
                if closed or last:
                    step.update(back="Nothing was run. Only an ending is possible now.", closed=True, not_run=True)
                    continue
                got = self.bench.act(setup, d, q["question"])
            step.update(got)
            if got["bad"]:
                closed = closed or failed_before
                step["back"] = (NO_MORE if failed_before else ONE_MORE).format(why=got["bad"])
                failed_before = True
            else:
                failed_before = False
                if got.get("empty") and not checked:
                    checked = step["empty_check"] = True
                    step["back"] += "\n" + EMPTY.format(dates=self.bench.dates(setup))
            step["closed"] = closed
        rec.update(action="none", message=None)        # eight steps and no ending
        return rec

    def one(self, job):
        model, setup, qid, n = job
        name = f"{model.split('/')[-1]}/{setup}/{qid}-{n}.json"
        path = self.out / name
        if path.exists():
            return "kept"
        if model in self.halted or self.until and time.time() > self.until:
            return "later"
        rec, start = {}, time.time()
        try:
            self.answer(model, setup, qid, n, rec)
        except (Stop, Exception) as e:        # what was done so far is kept, but not as an answer
            save(PLACES["home"] / "unfinished" / f"{self.out.name}-{name.replace('/', '-')[:-5]}-{int(start)}.json", {**rec, "stopped": str(e)[:500]})
            if isinstance(e, Stop):
                everybody = self.bench.sql.stopped        # Fabric is gone for both models
                for m in (self.call if everybody else [model]):
                    self.halted.setdefault(m, str(e))
                return "stopped"
            return f"failed {name}: {str(e)[:250]}"
        save(path, {**rec, "seconds": round(time.time() - start, 2)})
        return "done"

    def run(self, jobs, workers=None):
        """One queue for each model, side by side."""
        count, rows = {}, []
        pools = {m: cf.ThreadPoolExecutor((workers or models.AT_ONCE)[m]) for m in {j[0] for j in jobs}}
        for f in cf.as_completed([pools[j[0]].submit(self.one, j) for j in jobs]):
            word = f.result()
            count[word.split()[0]] = count.get(word.split()[0], 0) + 1
            if word.startswith("failed"):
                rows.append(word)
        for p in pools.values():
            p.shutdown()
        return count, rows


def order(jobs):
    """Mixed, so that a bad hour does not hit one setup alone."""
    random.Random(7).shuffle(jobs)
    return jobs


# ------------------------------------------------------------------ freezing
def frozen_files():
    """Everything that decides a prompt or a result. The questions are hashed, not shown."""
    skip = {"cache", "prompts", "unfinished", "learned", "searches", "judge-100", "judge-map-100", "judge-100-a", "judge-map-100-a", "judge-100-a-clean", "judge-map-anchors", "results-100", "verdicts-b", "clean-judge-100-a", "judge-4", "judge-map-4", "judge-4-clean", "clean-judge-4", "verdicts-b-judge-4", "__pycache__"}
    files = [p for p in OURS.rglob("*") if p.is_file() and p.suffix in (".py", ".md", ".json", ".yml", ".sql") and not skip & set(p.relative_to(OURS).parts)
             and not any(x.startswith("runs-") for x in p.relative_to(OURS).parts) and not p.name.startswith("FROZEN") and p.name not in ("RESULTS.md", "START.md", "TRYOUT.md", "numbers-for-the-post.md", "anchors.json")]
    more = {"the 100 questions": digest(question_file(PLACES["hundred"])[0].read_bytes())} if PLACES["hundred"].exists() else {}
    return {**more, **{p.relative_to(OURS).as_posix(): digest(p.read_bytes()) for p in sorted(files)}}


def ready():
    """The twelve, and the three of the round after them. Nothing on Fabric learns from queries, so their model is there from the start and everything is frozen once."""
    return SETUPS + ROUND_4


def freeze_state(bench):
    return {"fabric": {**bench.sql.stamp, "ontology": bench.ontology.stamp}, "files": frozen_files(), "prompts": {s: digest(prompts.system_prompt(s)) for s in ready()}, "models": MODELS, "runs": {m.split("/")[-1]: n for m, n in RUNS.items()}, "effort": models.EFFORT}


def loop_mark(text=None):
    """A fingerprint of the parts of this file that decide what a chatbot sees and may do: the texts, parse, Bench, and how an answer is made."""
    import ast
    text = text or read(__file__)
    keep = []
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign) and node.targets[0].id in ("SAVED_ROWS", "EMPTY", "ONE_MORE", "NO_MORE") or isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in ("plain", "blank", "parse", "Bench"):
            keep.append(ast.dump(node))
        if isinstance(node, ast.ClassDef) and node.name == "Runner":
            keep += [ast.dump(f) for f in node.body if f.name in ("ask", "answer")]
    return digest("\n".join(keep))


def same_question(q):
    return " ".join(q["question"].split()), " ".join((q["history"] or "").split())


def reuse():
    """Brings over every answer that the 100 questions already have from runs that were stopped.
    An answer fits only if question, history and the whole prompt of its setup are the same, letter for letter. Ids play no part. Nothing is shown."""
    home, count, have = PLACES["home"], collections.Counter(), {}
    now = {s: digest(prompts.system_prompt(s)) for s in SETUPS}
    for folder in sorted(home.glob("runs-hundred-stopped-*")):
        for path in sorted(folder.glob("*/*/*.json")):
            a = load(path)
            if not a.get("reused_from") and now.get(a["setup"]) == a["system"]:
                have.setdefault((a["model"], a["setup"], *same_question(a)), []).append((path, a))
    for new, q in questions("hundred").items():
        found = 0
        for model, runs in RUNS.items():
            for setup in SETUPS:
                for n, (path, a) in enumerate(have.get((model, setup, *same_question(q)), [])[:runs], 1):
                    to = home / f"runs-hundred/{model.split('/')[-1]}/{setup}/{new}-{n}.json"
                    if not to.exists():
                        save(to, {**a, "question_id": new, "run": n, "reused_from": path.relative_to(home).as_posix()})
                    found += 1
        full = len(SETUPS) * sum(RUNS.values())
        count["questions with all answers" if found == full else "questions with some answers" if found else "questions with none"] += 1
        count["answers brought over"] += found
        count["answers to ask"] += full - found
    return dict(count)


def wrong_text(name):
    """Saved answers whose question is another one than the file has now under this id. They must never count."""
    asked = questions(name)
    return [p.relative_to(PLACES["home"]).as_posix() for p in (PLACES["home"] / f"runs-{name}").glob("*/*/*.json") if (a := load(p)) and (a["question_id"] not in asked or same_question(a) != same_question(asked[a["question_id"]]))]


def approved():
    """The 100 questions are the ones that were approved, byte for byte."""
    path = question_file(PLACES["hundred"])[0]
    note = path.parent / "APPROVED.json"
    if not note.exists() or load(note)["sha256"].get(path.name) != digest(path.read_bytes()):
        raise SystemExit("The 100 questions are not the approved ones.")
    return f"approved on {load(note)['when']}, unchanged"


# ------------------------------------------------------------------ is everything there?
def check(bench):
    wrong = 0

    def say(name, test):
        nonlocal wrong
        try:
            print(f"  ok       {name}: {test()}")
        except (Exception, SystemExit, Stop) as e:
            wrong += 1
            print(f"  NOT YET  {name}: {str(e)[:300]}")

    def need(true, text):
        if not true:
            raise ValueError(text)

    def shared():
        """What has to be the same on every platform is the same here, letter for letter."""
        v = load(PILOT / "four-platforms-version.json")
        files = {**v["files"], **v["judging, the same files on every platform"]}
        other = [name for name, mark in files.items() if digest((OURS / name).read_bytes()) != mark]
        need(not other, f"other files: {other}")
        now = {s: prompts.system_prompt(s) for s in SETUPS}
        same, dialect = v["prompts that are the same on every platform"], v["prompts that differ only in the name of the SQL dialect"]
        other = [s for s, mark in same.items() if digest(now[s]) != mark] + [s for s, mark in dialect.items() if digest(now[s].replace("<one T-SQL statement", "<one Snowflake SQL statement")) != mark]
        need(not other, f"other prompts: {other}")
        need(set(same) | set(dialect) == set(SETUPS[:9]) and list(SETUPS) == v["setups"], "the setups are others")
        need(loop_mark() == v["loop"], "the loop is another one")
        need({"acme_raw", "acme_clean", "acme_star", "acme_parts", *VIEWS} <= set(bench.sql.stamp), f"a fingerprint is missing, there are only {sorted(bench.sql.stamp)}")
        need((v["today"], v["steps"], v["models"], v["effort"]) == (prompts.TODAY, prompts.STEPS, MODELS, models.EFFORT), "day, steps, models or effort are others")
        return f"{len(files)} files, {len(same) + len(dialect)} prompts, the loop, the names of the setups, day, steps, models and effort are those of Snowflake"

    def on_fabric():
        sys.path[:0] = [str(OURS), str(OURS / "descriptions")]
        import apply
        need(apply.read_back() == apply.WANTED == prompts.context()["comments"], "the comments in the lakehouse are not word for word ours")
        m = door.make_model()
        for kind, model in m.MODELS.items():
            need(prompts.context()["views"][model] == m.read_back(kind), f"{model} is not the one in context.json. Run build_context.py")
        return "comments are word for word in the lakehouse, the semantic models are those of the prompts"

    def layer():
        calculator, run_sql = prompts.layer_module("calculator"), lambda s: bench.sql.run(s, STAR, "layer")
        need(calculator.answer({"metrics": ["claim_count"]}, run_sql)["rows"] == [[2397]], "claim_count is not 2,397")
        city = {"metrics": ["total_coverage_limit"], "filters": [{"field": "city", "operator": "=", "value": "New Orleans"}]}
        need(calculator.answer(city, run_sql)["rows"][0][0] == 46_200_000, "the cover limit of New Orleans is not 46.2 million")
        try:
            calculator.answer({"metrics": ["no_such_number"]}, run_sql)
        except calculator.Refused:
            return "answers, refuses, and gives 46.2 million for New Orleans"
        raise ValueError("it does not refuse a number that does not exist")

    def views():
        for s in ("view_from", "view_from_extras", "view_note"):
            place = prompts.PLACE[s]
            got = bench.sql.run('EVALUATE SUMMARIZECOLUMNS(place[city], TREATAS({"New Orleans"}, place[city]), "n", [claim_count], "cover", [total_coverage_limit])', place, "check")
            need(got["rows"] == [["New Orleans", 179, 46_200_000]], f"{place}: {got['rows']}")
        return "all give 179 claims, and 46.2 million for New Orleans"

    def clean():
        got = bench.sql.run("SELECT COUNT(*) FROM claim AS c JOIN coverage_year AS y ON y.coverage_year_id = c.coverage_year_id", CLEAN, "check")
        need(got["rows"] == [[2397]], f"{got['rows']}")
        shows = {s: ("(primary key" in t, "points to" in t) for s in ("raw", "clean", "raw_ontology", "star", "star_described", "star_ontology") for t in [prompts.system_prompt(s)]}
        need(all(v == (s.startswith("star"),) * 2 for s, v in shows.items()), f"keys and connections stand in the wrong prompts: {shows}")
        return "2,397 claims find their coverage year, and only the star shows keys and connections"

    def put_together():
        """The three prompts of round 3b hold the parts of the other setups, letter for letter."""
        t = {s: prompts.system_prompt(s) for s in ("raw", "clean", "star_described", "layer_ontology", "raw_ontology", "star_ontology")}
        tables = lambda s: t[s][t[s].index("# The tables in"):]
        need(tables("raw_ontology") == tables("raw") and tables("star_ontology") == tables("star_described"), "the tables stand there in other words")
        about = lambda s: t[s][t[s].index("The company also keeps an ontology"):].split("numbers come from the")[0]
        need(about("raw_ontology") == about("star_ontology") == about("layer_ontology"), "the ontology is told in other words")
        need(t["clean"][:t["clean"].index("# The tables in")] == t["raw"][:t["raw"].index("# The tables in")], "clean starts in other words than raw")
        return "yes"

    def ontology():
        """Every entry as it is read in the four setups: the words of model.yml, the 40 pages word for word, and no name that must not get through."""
        import re
        need(bench.ontology.ready(), "the words of Fabric's ontology are not there, see ../ontology/live.py")
        sys.path[:0] = [str(OURS / "ontology")]
        import tmdl
        words = load(PLACES["live"])["words"]
        other = tmdl.differences(tmdl.words_only(), words)
        need(not other, f"other words than in model.yml: {other[:2]}")
        whole = "\n".join(t for part in ("types", "relationships", "rules") for x in words[part] for t in [x["text"], *(p["text"] for p in x.get("properties", []))])
        lines = [line for p in load(PLACES["pages"]) for line in door._plain.END.sub("\n", f"{p['description']}\n{p['content']}").split("\n") if line]
        need(not (lost := [x for x in lines if x.removeprefix("- ") not in whole]), f"{len(lost)} sentences of the pages are missing: {lost[:2]}")
        fields, names = door._plain.NAMES, bench.ontology.book.entries
        snake, layer_words = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)+\b"), re.compile(r"`|semantic layer|\bthe layer\b", re.I)
        for title in names:
            told = {who: prompts.entry_text(bench.ontology.open(title, who)[0]) for who in prompts.ONTOLOGY_IN}
            need(told["layer_ontology"] == told["view_from_ontology"] and told["raw_ontology"] == told["star_ontology"], f"'{title}' reads differently on grounds that are alike")
            strange = [w for w in snake.findall(told["layer_ontology"]) if w not in fields] + re.findall(r"acme\w*", told["layer_ontology"].replace("ACME", ""))
            need(not strange, f"'{title}': names of tables or columns get through: {strange[:3]}")
            found = snake.findall(told["raw_ontology"]) + layer_words.findall(told["raw_ontology"])
            need(not found, f"'{title}' without a layer: gets through: {found[:3]}")
            shown = prompts.search_text(bench.ontology.search(title, "raw_ontology")[0])
            need(bench.ontology.search(title, "raw_ontology")[0] == bench.ontology.search(title, "layer_ontology")[0] and not snake.findall(shown), f"the search for '{title}' is not the same for everybody or shows a field name")
            for near in bench.ontology.open(title, "layer_ontology")[0]["neighbours"]:
                need(near["name"] in names, f"'{title}' is connected with {near['name']}, and that cannot be opened")
        return f"{len(names)} entries, {len(lines)} sentences of the 40 pages word for word, no name of a table or a column gets through, all search the same entries, hash {bench.ontology.stamp[:12]}"

    def isolated():
        import isolation
        seen = isolation.look(isolation.capture())
        need(not seen["bait"] and not seen["unexpected"] and not seen["tools"], f"something gets into the prompt: {seen['unexpected']}, tools {seen['tools']}")
        return "no tools, no project files, no memory"

    def only_two_fields():
        """Nothing of a question file but text and history may reach a chatbot. Says yes or no, shows nothing."""
        for name in ("open", "hundred") if PLACES["hundred"].exists() else ("open",):
            _, given = question_file(PLACES[name])
            for q, kept in zip(given, questions(name).values()):
                need(set(kept) == {"question", "history"} and kept["question"] == q["text"], f"{name}: a question is not passed on as it is")
                sent = prompts.step_prompt(kept["question"], kept["history"], [])
                rest = [v for k, v in q.items() if k not in ("text", "history", "id") and isinstance(v, str) and len(v) > 25]
                need(not any(v in sent for v in rest), f"{name}: another field reaches the chatbot")
        return "yes, in every file"

    for name, test in (("the shared parts", shared), ("Fabric", on_fabric), ("layer", layer), ("semantic models", views), ("clean tables", clean), ("the new prompts are made of the old parts", put_together), ("ontology", ontology), ("claude -p", isolated), ("only text and history reach the chatbot", only_two_fields), ("the 100 questions", approved), ("questions", lambda: ", ".join(f"{len(questions(n))} {n}" for n in ("open", "hundred") if PLACES[n].exists()))):
        say(name, test)
    for s in ready():
        say(f"prompt {s}", lambda: f"{len(prompts.system_prompt(s)):,} characters, actions {', '.join(prompts.ACTIONS[s])}")
    print("Ready." if not wrong else f"{wrong} parts are not ready.")
    return wrong


def patient(a, argv):
    """The same command again and again, until every answer is there. A throttled capacity comes back by itself, on the next day at the latest.
    Every start compares all fingerprints again, so nothing can have changed in between. Stop it at any time: what is saved is kept."""
    import subprocess
    given, command = list(sys.argv[1:] if argv is None else argv), [sys.executable, __file__]
    at = given.index("--patient")
    del given[at:at + 2]
    while True:
        code = subprocess.call([*command, *given])
        if code != 3:
            sys.exit(code)
        print(f"{datetime.datetime.now():%H:%M} waiting {a.patient} minutes", flush=True)
        time.sleep(a.patient * 60)


def main(argv=None):
    a = argparse.ArgumentParser()
    for flag in ("check", "freeze", "reuse"):
        a.add_argument("--" + flag, action="store_true")
    a.add_argument("--set", choices=("open", "hundred"), default="open")
    for name, kind, default in (("models", str, ""), ("setups", str, ""), ("questions", str, ""), ("runs", int, 0), ("seconds", int, 0), ("patient", int, 0), ("budget-openrouter", float, 3.0), ("budget-claude", float, 60.0)):
        a.add_argument("--" + name, type=kind, default=default)
    a = a.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    lines = PLACES["home"] / "FROZEN.json"
    if a.reuse:
        return print(reuse())
    if a.patient:
        return patient(a, argv)
    try:
        sql = door.Sql()
        bench = Bench(sql, door.Ontology(sql))
        if a.check:
            return sys.exit(1 if check(bench) else 0)
        if a.freeze:
            if lines.exists():
                raise SystemExit("FROZEN.json is already there.")
            if check(bench):
                raise SystemExit("Nothing was frozen.")
            save(lines, {**freeze_state(bench), "at": datetime.datetime.now().isoformat(timespec="seconds")})
            return print(f"Frozen. {len(load(lines)['files'])} files, {len(ready())} prompts.")
        wanted = [MODELS[m] for m in a.models.split(",") if m]
        if not wanted:
            raise SystemExit("Say which models: --models deepseek,opus")
        if a.set == "hundred":
            approved()
        if a.set != "open":
            now = freeze_state(bench)
            old = load(lines) if lines.exists() else {}
            if not old or any(old[k] != v for k, v in now.items()):
                changed = [n for k in ("files", "prompts", "fabric") for n in {**old.get(k, {}), **now[k]} if old.get(k, {}).get(n) != now[k].get(n)]
                raise SystemExit("Not frozen yet." if not old else f"Changed since the freeze: {changed or 'the models, the runs or the effort'}")
        if a.set != "open" and (lost := wrong_text(a.set)):
            raise SystemExit(f"{len(lost)} saved answers belong to another question than their id has now. Move runs-{a.set} away and run --reuse again.")
        setups = a.setups.split(",") if a.setups else list(SETUPS)
        if unknown := set(setups) - set(ready()):
            raise SystemExit(f"Unknown setups: {unknown}")
        asked = questions(a.set)
        chosen = a.questions.split(",") if a.questions else list(asked)
        if missing := [q for q in chosen if q not in asked]:
            raise SystemExit(f"No such question: {missing}")
        runner = Runner(asked, PLACES["home"] / f"runs-{a.set}", bench, setups, {DEEPSEEK: a.budget_openrouter, OPUS: a.budget_claude})
        jobs = order([(m, s, q, n) for m in wanted for s in setups for q in chosen for n in range(1, (a.runs or (RUNS[m] if a.set != "open" else 1)) + 1)])
        start = time.time()
        runner.until = start + a.seconds if a.seconds else None
        count, rows = runner.run(jobs)
    except Stop as e:
        print(f"STOPPED: {e}")
        sys.exit(3)
    for line in rows:
        print(line)
    print(count, f"OpenRouter ${runner.purse.used[DEEPSEEK]:.3f}, Claude at list price ${runner.purse.used[OPUS]:.2f}, {time.time() - start:.0f} s")
    for m, why in runner.halted.items():
        print(f"STOPPED {m}: {why}\nNothing of this counts as an answer. The same command goes on from here.")
    if any("the budget" in why for why in runner.halted.values()):
        sys.exit(4)        # waiting does not help, a person has to decide
    sys.exit(3 if runner.halted or count.get("failed") or count.get("later") else 0)


if __name__ == "__main__":
    main()

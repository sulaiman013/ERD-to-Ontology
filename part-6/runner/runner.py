"""Asks every question in six setups with two models and saves every step.

    python runner.py --check                                              is every part there? No AI is called
    python runner.py --set open --models deepseek --questions O1,O2       a tryout
    python runner.py --freeze                                             once, before the first sealed run
    python runner.py --set sealed --models deepseek,opus                  the real run (3 runs and 2 runs)
    python runner.py --learned                                            saves what the ontology knows by itself right now

    options: --setups layer,layer_ontology  --runs 1  --seconds 540  --standins (open set only)  --budget-openrouter 1.5  --budget-claude 5

An answer that is saved is kept, so the same command finishes a run that was stopped. A limit of the workspace, of the key or of the
plan ends the run with a word about it (exit code 3). Such a question is not counted as a wrong answer: it is asked again next time.
Answers with layer_ontology come first, because the ontology may learn from the queries that the other setups send.
"""
import argparse
import concurrent.futures as cf
import datetime
import json
import random
import re
import sys
import threading
import time

import databricks
import guard
import models
import prompts
from common import CATALOG, DEEPSEEK, HERE, MODELS, OPUS, PART6, PLACES, RAW, SETUPS, STANDINS, STAR, Stop, digest, load, module, question_file, questions, read, save

RUNS = {DEEPSEEK: 3, OPUS: 2}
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
        self.sql, self.ontology, self.lock, self.known, self.titles = sql, ontology, threading.Lock(), {}, {}

    def dates(self, setup):
        """First and last day of the dates. For the layer without the names of the tables, which it does not know."""
        schema = prompts.SCHEMA.get(setup, STAR)
        with self.lock:
            if schema not in self.known:
                columns = [(t, c) for t, about in load(PLACES["schema"])[schema].items() if t != "dim_date" for c in about["dates"]]
                self.known[schema] = [r for r in self.sql.dates(schema, columns) if r[1] is not None]
        rows = self.known[schema]
        if setup not in prompts.SCHEMA:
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
                a = self.sql.run(got["sent"], prompts.SCHEMA[setup], who)
                got.update(kept=a["kept"], statements=[{"ms": a["ms"], "kept": a["kept"]}])
            elif action == "ask_layer":
                got["sent"] = d.get("request")
                a = self.layer(got, who)
            elif action == "search_ontology":
                got["sent"] = d.get("query")
                if not isinstance(got["sent"], str) or not got["sent"].strip():
                    raise databricks.Failed("The search holds no words.")
                found, got["kept"] = self.ontology.search(question, got["sent"], who)
                got["pages"] = [{"name": p.get("name"), "title": p.get("display_name")} for p in found.get("pages") or []]
                self.titles.update({p["name"]: p["title"] for p in got["pages"]})
                got["snippets"] = len(found.get("snippets") or [])
                return {**got, "back": prompts.search_text(found), "seconds": round(time.time() - start, 2)}
            else:
                got["sent"] = d.get("page")
                if not re.fullmatch(r"pages/[\w-]+", str(got["sent"])):
                    raise databricks.Failed("That is not the name of a page. A search shows the names, such as pages/123.")
                found, got["kept"] = self.ontology.page(got["sent"], who)
                got["pages"] = [{"name": got["sent"], "title": self.titles.get(got["sent"], got["sent"])}]
                return {**got, "back": prompts.opened_text(found), "seconds": round(time.time() - start, 2)}
        except (databricks.Failed, guard.NotAllowed) as e:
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
                raise databricks.Failed(f"The answer has more than {databricks.ROW_LIMIT:,} rows.")
            return {"columns": a["columns"], "rows": a["rows"]}
        return prompts.layer_module("calculator").answer(got["sent"], run_sql)


class Purse:
    """Stops before the budget is used. For Claude these are list prices, a measure of use: the plan pays."""

    def __init__(self, budget, home):
        self.budget, self.used, self.lock = budget, {m: 0.0 for m in budget}, threading.Lock()
        for path in [*home.glob("runs-*/*/*/*.json"), *home.glob("unfinished/*.json")]:
            d = load(path)
            if d.get("model") in self.used:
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
                everybody = self.bench.sql.stopped or self.bench.ontology.stopped        # Databricks is gone for both models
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
    """layer_ontology first, the rest mixed, so that a bad hour does not hit one setup alone."""
    random.Random(7).shuffle(jobs)
    return sorted(jobs, key=lambda j: j[1] != "layer_ontology")


# ------------------------------------------------------------------ what the ontology has learned by itself
PROBES = ("premium", "loss ratio", "total loss", "claim", "open claim", "policy", "policy holder", "agent", "catastrophe", "coverage limit", "coverage year", "reserve", "payment", "expense", "city", "state", "renewal", "person",
          "how tables are joined", "acme_star", "acme_raw", "fact_claim", "fact_coverage_year", "dim_policy", "data quality")


def learned(ontology):
    """Searches with fixed words and saves everything that comes back. There is no list of it all, so this is a sample."""
    ontology.stamp = f"learned {time.time()}"        # never from the kept results
    pages, notes = {}, {}
    for word in PROBES:
        found, _ = ontology.search(word, word, "learned")
        pages.update({p["name"]: p for p in found.get("pages") or []})
        notes.update({s["id"]: s for s in found.get("snippets") or []})
    body = {"pages": [pages[k] for k in sorted(pages)], "notes": [notes[k] for k in sorted(notes)]}
    sha = digest(json.dumps([sorted((p["name"], p.get("display_name"), p.get("description")) for p in body["pages"]), sorted(n["text"] for n in body["notes"])], ensure_ascii=False))
    path = PLACES["home"] / f"learned/{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    save(path, {"sha": sha, "probes": PROBES, **body})
    return sha, path, len(pages), len(notes)


# ------------------------------------------------------------------ freezing
def frozen_files():
    """Everything that decides a prompt or a result. The sealed questions are hashed, not shown."""
    skip = {"cache", "prompts", "learned", "unfinished", "judge", "judge-map", "results", "standins", "__pycache__"}
    files = [PART6 / n for n in ("TEST-DESIGN.md", "dbx.py", "mcp_probe.py")]
    for folder in (HERE, PLACES["layer"], PART6 / "data", PLACES["descriptions"].parent, PLACES["pages"].parent):
        files += [p for p in folder.rglob("*") if p.is_file() and p.suffix in (".py", ".md", ".json", ".yml", ".yaml", ".sql") and not skip & set(p.relative_to(folder).parts)
                  and not p.relative_to(folder).parts[0].startswith("runs-") and p.name != "FROZEN.json"]
    out = {p.relative_to(PART6).as_posix(): digest(p.read_bytes()) for p in sorted(set(files))}
    path, _ = question_file(PLACES["sealed"])
    return {**out, "sealed questions": digest(path.read_bytes())}


def freeze_state(bench):
    return {"data": bench.sql.stamp, "files": frozen_files(), "prompts": {s: digest(prompts.system_prompt(s)) for s in SETUPS}, "models": MODELS, "effort": models.EFFORT}


# ------------------------------------------------------------------ is everything there?
def check(bench, standins):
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

    def tables():
        s = load(PLACES["schema"])
        for schema in (RAW, STAR):
            live = {t["name"]: [c["name"] for c in sorted(t["columns"], key=lambda c: c["position"])] for t in bench.sql.call("GET", f"/api/2.1/unity-catalog/tables?catalog_name={CATALOG}&schema_name={schema}&max_results=50").get("tables", [])}
            need(all(live.get(t) == about["columns"] for t, about in s[schema].items()), f"{schema} is not the same as in schema.json. Run build_context.py")
            first = next(iter(s[schema]))
            bench.sql.run(f"SELECT COUNT(*) AS n FROM {schema}.{first}", schema, "check")
        return f"{len(s[RAW])} raw tables, {len(s[STAR])} in the star, both schemas can be read"

    def described():
        s, d = load(PLACES["schema"])[STAR], load(PLACES["descriptions"])
        need(set(s) == set(d), f"tables differ: {sorted(set(s) ^ set(d))}")
        for t, about in s.items():
            need(set(about["columns"]) == set(d[t]["columns"]), f"{t}: columns differ: {sorted(set(about['columns']) ^ set(d[t]['columns']))}")
            need(all(str(x).strip() for x in [d[t]["description"], *d[t]["columns"].values()]), f"{t}: an empty description")
        return f"{len(d)} tables, every column described"

    def layer():
        page = prompts.layer_module("describe").describe()
        need(not re.search(r"ontolog", page, re.I), "the page of the layer mentions the ontology")
        calculator, run_sql = prompts.layer_module("calculator"), lambda s: bench.sql.run(s, STAR, "check")
        a = calculator.answer({"metrics": ["claim_count"]}, run_sql)
        need(a["columns"] == ["claim_count"] and a["rows"][0][0] > 0, f"claim_count came back as {a['columns']} {a['rows'][:1]}")
        b = calculator.answer({"metrics": ["claim_count"], "group_by": ["year"], "then": "SELECT COUNT(*) AS n FROM result"}, run_sql)
        need(b["rows"][0][0] > 1, "then does not work")
        try:
            calculator.answer({"metrics": ["no_such_number"]}, run_sql)
        except calculator.Refused as e:
            need(e.reason, "a refusal without a reason")
            return f"answers, calculates and refuses. {a['rows'][0][0]:,} claims, page of {len(page):,} characters"
        raise ValueError("it does not refuse a number that does not exist")

    def pages():
        given = load(PLACES["pages"])
        need(given and all(p.get("title") and p.get("content") for p in given), "a page without a title or without content")
        need(len({p["title"] for p in given}) == len(given), "a title is there twice")
        return f"{len(given)} pages, {sum(len(prompts.page_text(p)) for p in given):,} characters"

    def published():
        given, names = load(PLACES["pages"]), load(PLACES["published"])
        tidy = lambda t: re.sub(r"\s+", " ", t or "").strip()
        fresh = databricks.Ontology(post=bench.ontology.post, stamp=f"check {time.time()}", pause=bench.ontology.pause)        # the search may lag behind, so never from the kept results
        lost = []
        for p in given:
            need(p["title"] in names, f"'{p['title']}' has no page in Databricks")
            need(tidy(prompts.opened(bench.ontology.page(names[p["title"]], "check")[0])) == tidy(p["content"]), f"'{p['title']}': the text is not the same in Databricks")
            found = {f.get("name"): f for f in fresh.search(p["title"], p["title"], "check")[0].get("pages") or []}
            there = found.get(names[p["title"]])
            if not there:
                lost.append(p["title"])
                continue
            need(there["display_name"] == p["title"] and tidy(there["description"]) == tidy(p.get("description")), f"'{p['title']}': title or description is not the same in Databricks")
            need(sorted(there["synonyms"]) == sorted(p.get("synonyms") or []), f"'{p['title']}': synonyms are not the same in Databricks")
        need(not lost, f"the search does not find {len(lost)} of {len(given)} pages by their own title: {lost[:5]}")
        return f"{len(given)} pages are word for word the same in Databricks, and the search finds each one by its title"

    def isolated():
        import isolation
        seen = isolation.look(isolation.capture())
        need(not seen["bait"] and not seen["unexpected"] and not seen["tools"], f"something gets into the prompt: {seen['unexpected']}, tools {seen['tools']}")
        return "no tools, no project files, no memory. the claude command line adds its folder, the Windows version, the date, and with the plan the e-mail address of the account"

    for name, test in (("tables", tables), ("descriptions", described), ("layer", layer), ("pages", pages), ("pages in Databricks", published), ("claude -p", isolated), ("open questions", lambda: f"{len(questions('open'))}")):
        say(name, test)
    for s in SETUPS:
        say(f"prompt {s}", lambda: f"{len(prompts.system_prompt(s)):,} characters, actions {', '.join(prompts.ACTIONS[s])}")
    if standins:
        print("  stand-ins in use:", ", ".join(standins))
    print("Ready." if not wrong else f"{wrong} parts are not ready.")
    return wrong


def use_standins():
    used = []
    for name, path in STANDINS.items():
        if not PLACES[name].exists() and path.exists():
            PLACES[name] = path
            used.append(name)
    return used


def main(argv=None):
    a = argparse.ArgumentParser()
    for flag in ("check", "freeze", "learned", "standins"):
        a.add_argument("--" + flag, action="store_true")
    a.add_argument("--set", choices=("open", "sealed"), default="open")
    for name, kind, default in (("models", str, ""), ("setups", str, ",".join(SETUPS)), ("questions", str, ""), ("runs", int, 0), ("seconds", int, 0), ("budget-openrouter", float, 1.5), ("budget-claude", float, 5.0)):
        a.add_argument("--" + name, type=kind, default=default)
    a = a.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    lines = PLACES["home"] / "FROZEN.json"
    try:
        standins = use_standins() if a.standins else []
        pages = PLACES["pages"], PLACES["published"]
        bench = Bench(databricks.Sql(), databricks.Ontology(stamp=digest("".join(read(p) for p in pages if p.exists()))[:16]))
        if a.check:
            return sys.exit(1 if check(bench, standins) else 0)
        if a.learned:
            sha, path, n_pages, n_notes = learned(databricks.Ontology())
            return print(f"{n_pages} pages and {n_notes} learned notes, {sha[:16]}, saved in {path.name}")
        if a.freeze:
            if lines.exists():
                raise SystemExit("FROZEN.json is already there.")
            if check(bench, []):
                raise SystemExit("Nothing was frozen.")
            sha, path, n_pages, n_notes = learned(databricks.Ontology())
            save(lines, {**freeze_state(bench), "ontology": {"sha": sha, "file": path.name, "pages": n_pages, "notes": n_notes}, "at": datetime.datetime.now().isoformat(timespec="seconds")})
            return print(f"Frozen. {len(load(lines)['files'])} files, {len(SETUPS)} prompts, {n_pages} pages and {n_notes} learned notes.")
        wanted = [MODELS[m] for m in a.models.split(",") if m]
        if not wanted:
            raise SystemExit("Say which models: --models deepseek,opus")
        if a.set == "sealed":
            if standins:
                raise SystemExit("No stand-ins in the sealed run.")
            now = freeze_state(bench)
            if not lines.exists() or any(load(lines)[k] != v for k, v in now.items()):
                old = load(lines) if lines.exists() else {}
                changed = [n for k in ("files", "prompts") for n in {**old.get(k, {}), **now[k]} if old.get(k, {}).get(n) != now[k].get(n)]
                raise SystemExit("Not frozen yet." if not old else f"Changed since the freeze: {changed or 'the tables in Databricks, the models or the effort'}")
        setups = a.setups.split(",")
        if unknown := set(setups) - set(SETUPS):
            raise SystemExit(f"Unknown setups: {unknown}")
        asked = questions(a.set)
        chosen = a.questions.split(",") if a.questions else list(asked)
        if missing := [q for q in chosen if q not in asked]:
            raise SystemExit(f"No such question: {missing}")
        runner = Runner(asked, PLACES["home"] / f"runs-{a.set}", bench, setups, {DEEPSEEK: a.budget_openrouter, OPUS: a.budget_claude})
        jobs = order([(m, s, q, n) for m in wanted for s in setups for q in chosen for n in range(1, (a.runs or (RUNS[m] if a.set == "sealed" else 1)) + 1)])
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
    sys.exit(3 if runner.halted else 0)


if __name__ == "__main__":
    main()

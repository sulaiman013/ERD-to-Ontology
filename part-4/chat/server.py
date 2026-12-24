"""The chat window of Part 3, with the four setups of Part 4. It asks through the same code as the test: Runner.answer() in ../runner.py.

    ../.venv/Scripts/python server.py --model deepseek      live. DeepSeek needs OPENROUTER_KEY_FILE, a file that holds the key
    ../.venv/Scripts/python server.py --model haiku         live, on the Claude plan. No key
    ../.venv/Scripts/python server.py --model haiku --saved ../runs-1 ../runs-2
                                                            only for building the page: plays saved replies, and says so on screen
    options: [--port 8440] [--budget 0.08]

Then open http://127.0.0.1:8440. Only this PC can reach it. The key stays in this program: the page never gets it, and it is never saved.
A live window does not start when a frozen file is different. Every live answer is kept in answers/, with the time, the cost and all its rows.
Power BI needs "Insurance Part 4" open in Power BI Desktop.

With --saved the engines are the real ones: the saved reply of the AI goes through the runner once more, and every query in it runs again.
If something else comes back than in the test, the page says so instead of showing an answer.
"""
import argparse
import datetime
import http.server
import importlib.util
import json
import pathlib
import re
import sys
import threading

sys.dont_write_bytecode = True        # leave the folder of the test as it is
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from layout import lines, ontology_names  # noqa: E402

spec = importlib.util.spec_from_file_location("part4_runner", HERE.parent / "runner.py")
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

ANSWERS = HERE / "answers"
NAMES = {"deepseek": ("DeepSeek V4.1 Flash", "DeepSeek"), "haiku": ("Claude Haiku 5.5", "Claude Haiku"), "opus": ("Claude Opus 5.6", "Claude Opus")}
SHOWN, FIRST = 8, 5        # up to 8 rows are all on screen. Of a longer result, the first 5
# After an empty result the AI gets a list of dates. These are on screen, the others are counted
DATES = ("Policy_Coverage_Detail.Effective_Date", "Occurrence.Occurrence_Begin_Date", "'Coverage Year'[Coverage Year]", "'Claim'[Event Date]", ":coverageFirstDay", ":eventDate", ":policyCoverageEffectiveDate", ":occurrenceDate")
measures = k.r.part2.load_model(HERE.parent / "model/model.json")["measures"]
names = ontology_names(HERE.parent / "ontology")
one_at_a_time = threading.Lock()


def name(model):
    """The name on screen comes from the call: from the model that the saved answer says was asked."""
    full, short = NAMES[k.r.short(model)]
    return {"name": full, "who": short, "claude": model.startswith("claude")}


class Asking(k.Runner):
    """The runner of the test. It only keeps what was sent to the AI, because the test does not save the text of a second try."""
    prompts = ()

    def ask(self, model, setup, prompt):
        self.prompts = [*self.prompts, prompt]
        return super().ask(model, setup, prompt)


class Playing(Asking):
    """Hands out the saved replies instead of asking an AI. It has no way to ask one."""
    tape = ()

    def ask(self, model, setup, prompt):
        self.prompts = [*self.prompts, prompt]
        if not self.tape:
            raise k.Stop("The saved answer has no further reply. The engine gave another result than in the test.")
        self.tape, reply = self.tape[1:], self.tape[0]
        return reply


class Window:
    mode, kind = "live", Asking

    def __init__(self, model, budget):
        self.model, self.budget, self.runners = k.r.MODELS[model], budget, {}
        # what earlier windows cost counts as well
        self.spent = sum(json.loads(p.read_text(encoding="utf-8"))["answer"].get("cost_usd") or 0 for p in ANSWERS.glob("*.json"))

    def runner(self, setup):
        if setup not in self.runners or self.runners[setup].halted:
            self.runners[setup] = self.kind({}, ANSWERS, {"claude": 9.0, "openrouter": 0.9}, (setup,))        # for the whole of Part 4, as in the test
        return self.runners[setup]

    def key(self):
        if k.r.purse(self.model) == "openrouter":
            k.r.openrouter._key()

    def state(self, setup):
        out = {"mode": self.mode, "engine": False, "key": True, "model": name(self.model)}
        try:
            self.key()
        except Exception:
            out["key"] = False
        try:
            self.runner(setup).engine[setup].ready()
            out["engine"] = True
        except Exception:
            pass
        return out

    def ask(self, question, setup):
        if self.spent >= self.budget:
            raise RuntimeError(f"The budget of ${self.budget:.2f} for this window is used.")
        r, now = self.runner(setup), datetime.datetime.now()
        key = now.strftime("%Y%m%d-%H%M%S")
        r.questions[key], r.prompts = question, []        # the question as typed. Everything after this line is the code of the test
        answer = r.answer(self.model, setup, key, 1)
        self.spent += answer["cost_usd"]
        saved = {"asked_at": now.isoformat(timespec="seconds"), "question": question, "prompts": r.prompts, "answer": answer}
        (ANSWERS / f"{key}.json").write_text(json.dumps(saved, ensure_ascii=False), encoding="utf-8")
        return answer, r.prompts


class Saved(Window):
    """Saved answers of the test, for building the page. Never used for a recording."""
    mode, kind = "saved", Playing
    SAME = ("action", "message", "sent", "columns", "row_count", "error")

    def __init__(self, model, folders):
        self.model, self.runners, self.asked = k.r.MODELS[model], {}, {}
        files = [p for f in folders for p in sorted(pathlib.Path(f).rglob("*.json"))]
        self.all = [a for a in (json.loads(p.read_text(encoding="utf-8")) for p in files) if a.get("model") == self.model]

    def key(self):
        pass

    def ask(self, question, setup):
        found = [a for a in self.all if a["setup"] == setup and a["question"].casefold() == question.casefold()]
        if not found:
            raise RuntimeError("There is no saved answer to this question. Start the window without --saved to ask it.")
        n = self.asked[question, setup] = self.asked.get((question, setup), -1) + 1        # asked again: the next saved answer
        old = found[n % len(found)]
        r = self.runner(setup)
        r.questions["saved"], r.prompts = old["question"], []
        r.tape = [(text, old["cost_usd"] if i == 0 else 0, old["ms"] if i == 0 else 0, {}) for i, text in enumerate(old["raw"])]
        answer = r.answer(self.model, setup, "saved", old["run"])
        rows = lambda x: sorted(map(repr, x["rows"])) if x.get("rows") and len(x["rows"]) == x["row_count"] else None        # without ORDER BY the order may change
        if different := [f for f in self.SAME if answer.get(f) != old.get(f)] + ["rows"] * (rows(answer) != rows(old)):
            raise RuntimeError("Not the same as in the test: " + ", ".join(different))
        return answer, r.prompts


def sent_back(prompt):
    """What the program wrote to the AI after an empty result, word for word, with a few of the dates."""
    if (at := prompt.find("It came back empty")) < 0:
        return None
    head, *dates = prompt[at:].split("\n\n")[0].split("\n")
    shown = [d[2:] for d in dates if d[2:].startswith(DATES)]
    return {"head": head, "dates": shown, "more": len(dates) - len(shown)}


def had_read(question, setup):
    """For a reply without a query: what the page of the AI says about the words of the question. The lines are the ones it read, only the marks of Markdown are gone.
    'Nothing' only if a word stands nowhere in all that the AI read. If it stands somewhere else than in a line of its own, the window says nothing."""
    system = window.runner(setup).system[setup]
    words = [w for w in dict.fromkeys(re.findall(r"[a-z]+", question.lower())) if f":{w.capitalize()}" in names]
    if setup not in ("ontology", "plain") or not words:
        return None
    found = [line[2:].replace("`", "") for line in system.splitlines() if any(line.startswith(f"- `:{w.capitalize()}`") for w in words)]
    if not found and any(w in system.lower() for w in words):
        return None
    mark = "name" if setup == "ontology" else ""
    return {"words": words, "lines": [[[x, mark if x in names else ""] for x in re.split(r"(:\w+)", line) if x] for line in found]}


def result(a, setup):
    """One query and what came back. Nothing is reworded: names, numbers and errors are the ones that came back."""
    rows = a.get("rows") or []
    return {**{f: a.get(f) for f in ("action", "message", "columns", "row_count", "error", "query_ms")}, "rows": rows if len(rows) <= SHOWN else rows[:FIRST], "lines": lines(setup, a.get("sent"), measures, names)}


def for_page(a, prompts, setup):
    tries = [{**result(t, setup), "why": t["why"], "back": sent_back(prompts[i + 1]) if t["why"] == "empty" else None} for i, t in enumerate(a["tries"])]
    return {**result(a, setup), "tries": tries, "ms": a["ms"], "cost_usd": a["cost_usd"], "model": name(a["model"]), "raw": a["raw"][-1] if a["action"] == "error" else None,
            "had_read": None if a.get("sent") or a["tries"] or a["action"] == "error" else had_read(a["question"], setup)}


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body, kind="application/json; charset=utf-8"):
        body = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def mine(self):
        """Only this page may ask: another website in the browser must not be able to spend money here."""
        own = f"127.0.0.1:{self.server.server_port}"
        return self.headers.get("Host") == own and self.headers.get("Origin", f"http://{own}") == f"http://{own}"

    def do_GET(self):
        if not self.mine():
            return self.send(403, {"problem": "Open the window at 127.0.0.1."})
        path, _, setup = self.path.partition("?")
        if path == "/":
            return self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if path == "/state" and setup in k.SETUPS:
            with one_at_a_time:
                return self.send(200, window.state(setup))
        if path in ("/fonts/plus-jakarta-sans.woff2", "/fonts/jetbrains-mono.woff2"):
            return self.send(200, (HERE / path[1:]).read_bytes(), "font/woff2")
        self.send(404, {"problem": "There is nothing here."})

    def do_POST(self):
        if self.path != "/ask" or not self.mine() or self.headers.get("Content-Type") != "application/json":
            return self.send(403, {"problem": "Only the chat window may ask."})
        try:
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            question, setup = str(d["question"]).strip(), d["setup"]
            assert question and len(question) <= 500 and setup in k.SETUPS
        except Exception:
            return self.send(400, {"problem": "This question cannot be sent."})
        try:
            with one_at_a_time:
                self.send(200, for_page(*window.ask(question, setup), setup))
        except Exception as e:
            self.send(500, {"problem": re.sub(r"sk-[\w-]+", "(key)", str(e))[:400] or type(e).__name__})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=8440)
    a.add_argument("--model", default="deepseek", choices=tuple(NAMES))
    a.add_argument("--saved", nargs="+", default=[], help="folders with answers of runner.py")
    a.add_argument("--budget", type=float, default=0.08, help="dollars, for all questions ever asked in this window")
    a = a.parse_args()
    if a.saved:
        window = Saved(a.model, a.saved)
    else:
        frozen = HERE.parent / "FROZEN.txt"
        k.r.part2.must_be_frozen(frozen, k.fingerprint())
        ANSWERS.mkdir(exist_ok=True)
        window = Window(a.model, a.budget)
    print(f"http://127.0.0.1:{a.port} {NAMES[a.model][0]}, {'SAVED ANSWERS, NOT LIVE' if a.saved else 'live'}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()

"""The chat window of Part 2, with our own layer in it. It asks through the same code as the test: Runner.answer() in ../run.py.

    set OPENROUTER_KEY_FILE to a file that holds the key. Then:
    python server.py                    live: DeepSeek, and the engine of the setup you pick (Power BI needs the model open in Power BI Desktop)
    python server.py --saved <folder>   only for building the page: shows answers from that folder, and says so on screen
    options: [--port 8430] [--budget 0.08] [--trial]

Then open http://127.0.0.1:8430. Only this PC can reach it. The key stays in this program: the page never gets it, and it is never saved.
The key works for DeepSeek V4.1 Flash only. Part 2's openrouter.py refuses every other model, and this window has no choice of model.
The window does not start when a frozen file is different. --trial starts it before the freeze, and the page then says "trial".
Every live answer is kept in answers/, with the time, the cost and all its rows.
"""
import argparse
import datetime
import hashlib
import http.server
import importlib.util
import json
import pathlib
import random
import re
import sys
import threading

sys.dont_write_bytecode = True        # leave the folder of the test as it is
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("part3_run", HERE.parent / "run.py")
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)
sys.path.insert(0, str(HERE))
from layout import first_sum, lines, short_select  # noqa: E402

MODEL = run.openrouter.MODEL
SECOND = HERE.parent / "second"
ANSWERS = HERE / "answers"
# layer2: our layer with the calculator, asked through the code of the second run. check: Power BI, and an empty result goes back once
SETUPS = (*run.SETUPS, "layer2", "check")
SHOW = ("'Coverage Year'[Coverage Year]", "'Claim'[Event Date]", "'Date'[Year]")        # these dates of the check are on screen, the others are counted


def second_run():
    """run2.py, with its own copy of the runner: its prompt line, its page and its engine. Its files have to be the frozen ones."""
    saved = dict(reversed(line.split(" *")) for line in run.read(SECOND / "FROZEN-2.txt").splitlines())
    for name in ("run2.py", "../layer2/calculator.py", "../context/layer2.md"):
        if hashlib.sha256((SECOND / name).read_bytes()).hexdigest() != saved[name]:
            raise RuntimeError(f"{name} changed after it was frozen.")
    spec = importlib.util.spec_from_file_location("part3_run2", SECOND / "run2.py")
    run2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run2)
    return run2.r


class Check:
    """The check of second/blank.py: its test for an empty result, its list of dates and its words, taken from that file."""

    def __init__(self):
        path, before = SECOND / "blank.py", list(sys.argv)
        spec = importlib.util.spec_from_file_location("part3_blank", path)
        self.blank = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(self.blank)
        finally:
            sys.argv = before
        self.words = compile(re.search(r"\n        text = (\(.*?\))\n        raw, cost", run.read(path), re.S)[1], "blank.py", "eval")

    def finds(self, a):
        return a["action"] not in ("ask", "cannot", "error") and not a.get("error") and self.blank.t.blank(a.get("rows"))

    def text(self, a, engine):
        return eval(self.words, {"a": a, "s": "powerbi", "reach": {"powerbi": self.blank.reach_powerbi(engine)}})


class Calculator:
    """Hands every request to the calculator, and keeps what the test never showed anybody: its note and the rows of the layer."""

    def __init__(self, layer):
        self.layer, self.module, self.Refused, self.one_at_a_time, self.no, self.kept = layer, layer.module, layer.Refused, layer.one_at_a_time, layer.no, None
        self.ready = layer.ready

    def run(self, request):
        self.kept = None
        found = self.layer.run(request)
        self.kept = {k: found.get(k) for k in ("note", "layer_columns", "layer_rows")}
        return found
SHOWN = 5        # up to this many rows are all on screen. Of a longer result, the first 3
measures = run.part2.load_model(run.PLACES["powerbi"] / "context/model.json")["measures"]
one_at_a_time = threading.Lock()


def written_sums():
    """The sums as they stand in metrics.yml, to mark them in the SQL. Without them the SQL is shown without marks."""
    try:
        import yaml
        metrics = yaml.safe_load(run.read(HERE.parent / "layer/metrics.yml"))["metrics"]
        return [m["value"] for m in metrics.values() if m.get("value")]
    except Exception:
        return []


written = written_sums()


class Window:
    mode = "live"

    def __init__(self, budget):
        self.budget, self.runners, self.check, self.waiting = budget, {}, None, {}
        # what earlier windows cost counts as well
        self.spent = sum(json.loads(p.read_text(encoding="utf-8"))["answer"].get("cost_usd") or 0 for p in ANSWERS.glob("*.json"))

    def runner(self, setup):
        if setup == "check":
            self.check = self.check or Check()
            setup = "powerbi"
        if setup not in self.runners or self.runners[setup].halted:
            if setup == "layer2":
                # calculator.py and Part 2 both import a file called engine. Each has to find its own
                other = sys.modules.pop("engine", None)
                try:
                    self.runners[setup] = second_run().Runner({}, HERE / "answers", setups=("layer",))
                    self.runners[setup].engine["layer"] = Calculator(self.runners[setup].engine["layer"])
                finally:
                    sys.modules.pop("engine", None)
                    if other:
                        sys.modules["engine"] = other
            else:
                self.runners[setup] = run.Runner({}, HERE / "answers", setups=(setup,))
        return self.runners[setup]

    def engine(self, setup):
        try:
            if setup in self.runners and not self.runners[setup].halted:
                self.runners[setup].engine["layer" if setup == "layer2" else setup].ready()
            elif setup in ("layer2", "check"):
                self.runner(setup).engine["powerbi" if setup == "check" else "layer"].ready()
            else:
                run.system_prompt(setup)
                run.ENGINE[setup]().ready()
                self.runner(setup)
            return True
        except Exception:
            return False

    def ask(self, question, setup):
        if self.spent >= self.budget:
            raise RuntimeError(f"The budget of ${self.budget:.2f} for this window is used.")
        r = self.runner(setup)
        now = datetime.datetime.now()
        key = now.strftime("%Y%m%d-%H%M%S")
        r.questions[key] = question        # the question as typed. Everything after this line is the code of the test
        answer = r.answer(MODEL, {"layer2": "layer", "check": "powerbi"}.get(setup, setup), key, 1)
        self.spent += answer["cost_usd"]
        more = {"setup_of_the_window": setup, "not_shown": r.engine["layer"].kept} if setup == "layer2" else {}
        saved = {"asked_at": now.isoformat(timespec="seconds"), "question": question, **more, "answer": answer}
        self.save(key, saved)
        if setup == "check":
            saved["setup_of_the_window"] = setup
            if self.check.finds(answer):
                saved["check_said"] = self.check.text(answer, r.engine["powerbi"])
                self.waiting[key] = saved
                answer = {**answer, "check": {"key": key, "text": saved["check_said"]}}
            self.save(key, saved)
        return answer

    @staticmethod
    def save(key, saved):
        (ANSWERS / f"{key}.json").write_text(json.dumps(saved, ensure_ascii=False), encoding="utf-8")

    def second(self, key):
        """The second look, step by step as in blank.py: the same words, one call, no further retry."""
        saved, r = self.waiting.pop(key), self.runner("check")
        if self.spent >= self.budget:
            raise RuntimeError(f"The budget of ${self.budget:.2f} for this window is used.")
        a = saved["answer"]
        raw, cost, ms, _ = r.ask(MODEL, "powerbi", saved["check_said"])
        self.spent += cost
        try:
            d = run.part2.parse(raw, run.ACTION["powerbi"])
        except Exception:
            d = {"action": "error", "message": "not the JSON that was asked for"}
        result = r.execute("powerbi", d) if d["action"] == run.ACTION["powerbi"] else {k: None for k in ("sent", "sql", "columns", "rows", "row_count", "query_ms", "error", "refused")}
        new = {"raw": raw, "cost_usd": cost, "ms": ms, "action": d["action"], "message": d.get("message"), **result}
        saved["answer"] = {**a, "first_empty": {k: a.get(k) for k in ("sent", "message", "columns", "rows", "ms", "query_ms", "cost_usd")}, "raw_blank": raw, **new, "cost_usd": a["cost_usd"] + cost, "ms": a["ms"] + ms, "raw": a["raw"]}
        self.save(key, saved)
        return new


class Saved:
    """Answers from a folder, for building the page. Never used for a recording."""
    mode = "saved"

    def __init__(self, folder):
        self.all = [json.loads(p.read_text(encoding="utf-8")) for p in pathlib.Path(folder).rglob("*.json")]

    def engine(self, setup):
        return False

    def ask(self, question, setup):
        found = [a for a in self.all if a.get("setup") == setup and a["question"].casefold() == question.casefold()]
        if not found:
            raise RuntimeError("There is no saved answer to this question. Start the window without --saved to ask it.")
        return random.choice(found)


def split(sent):
    """The request, and the SELECT on its rows, laid out in short lines."""
    if not isinstance(sent, dict):
        return sent, None
    then = sent.get("then")
    return {k: v for k, v in sent.items() if k != "then"}, short_select(then) if isinstance(then, str) and then.strip() else None


def for_page(a, setup):
    """What the page needs. Nothing is reworded: names, numbers, errors and reasons are the ones that came back."""
    d = {k: a.get(k) for k in ("action", "message", "columns", "row_count", "error", "refused", "retry_error", "ms", "query_ms", "cost_usd")}
    rows = a.get("rows") or []
    d["rows"] = rows if len(rows) <= SHOWN else rows[:3]
    ours = setup in ("layer", "layer2")
    d["request"], d["then"] = split(a.get("sent")) if ours else (None, None)
    d["lines"] = lines("layer" if ours else "powerbi" if setup == "check" else setup, a.get("sent"), a.get("sql"), measures, written)
    if check := a.get("check"):
        head, *dates = check["text"][check["text"].index("It came back empty"):].split("\n\n")[0].split("\n")
        shown = [x[2:] for x in dates if x[2:].startswith(SHOW)]
        d["check"] = {"key": check["key"], "head": head, "dates": shown, "more": len(dates) - len(shown)}
    d["from_line"] = first_sum(d["lines"]) if ours and d["lines"] else 0
    d["raw"] = (a.get("raw_retry") or a.get("raw")) if a.get("action") == "error" else None
    if first := a.get("first"):
        d["first"] = {k: first.get(k) for k in ("message", "error", "refused")}
        d["first"]["request"], d["first"]["then"] = split(first.get("sent")) if ours else (None, None)
    return d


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
        if path == "/state" and setup in SETUPS:
            return self.send(200, {"mode": window.mode, "engine": window.engine(setup)})
        if path in ("/fonts/plus-jakarta-sans.woff2", "/fonts/jetbrains-mono.woff2"):
            return self.send(200, (HERE / path[1:]).read_bytes(), "font/woff2")
        self.send(404, {"problem": "There is nothing here."})

    def do_POST(self):
        if self.path not in ("/ask", "/check") or not self.mine() or self.headers.get("Content-Type") != "application/json":
            return self.send(403, {"problem": "Only the chat window may ask."})
        try:
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path == "/check":
                assert d["key"] in window.waiting
            question, setup = str(d.get("question", "-")).strip(), d.get("setup", "check")
            assert question and len(question) <= 500 and setup in SETUPS
        except Exception:
            return self.send(400, {"problem": "This question cannot be sent."})
        try:
            with one_at_a_time:
                self.send(200, for_page(window.second(d["key"]) if self.path == "/check" else window.ask(question, setup), setup))
        except Exception as e:
            self.send(500, {"problem": re.sub(r"sk-[\w-]+", "(key)", str(e))[:400] or type(e).__name__})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=8430)
    a.add_argument("--saved", default="", help="a folder with answers of run.py")
    a.add_argument("--trial", action="store_true", help="live, but before the files are frozen")
    a.add_argument("--budget", type=float, default=0.08, help="dollars, for all questions ever asked in this window")
    a = a.parse_args()
    if a.saved:
        window = Saved(a.saved)
    else:
        if not a.trial:
            frozen = HERE.parent / "FROZEN.txt"
            run.part2.must_be_frozen(frozen, run.fingerprint() if frozen.exists() else "")
        ANSWERS.mkdir(exist_ok=True)
        window = Window(a.budget)
        window.mode = "trial" if a.trial else "live"
    print(f"http://127.0.0.1:{a.port} {'SAVED ANSWERS, NOT LIVE' if a.saved else window.mode}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()

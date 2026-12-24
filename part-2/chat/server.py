"""A chat window on the test of Part 2. It asks through the same code as the test: Runner.answer() in run.py.
Only the call to the AI is another one: openrouter.py takes the place of call(), and asks DeepSeek with the same prompts.

    set OPENROUTER_KEY_FILE to a file that holds the key, and open the model in Power BI Desktop. Then:
    python server.py                 live: DeepSeek, and the model that is open in Power BI Desktop
    python server.py --saved         only for building the page: shows answers that were saved in the test, and says so on screen
    options: [--port 8420] [--budget 0.08]

Then open http://127.0.0.1:8420. Only this PC can reach it. The key stays in this program: the page never gets it, and it is never saved.
Nothing of the test is changed. The window does not start when a frozen file is different.
Every live answer is kept in answers/, with the time, the cost and all its rows.
"""
import argparse
import datetime
import http.server
import json
import pathlib
import random
import re
import sys
import threading

sys.dont_write_bytecode = True        # leave the folder of the test as it is
HERE = pathlib.Path(__file__).resolve().parent
PILOT = HERE.parent
sys.path.insert(0, str(PILOT))
import run  # noqa: E402
import openrouter  # noqa: E402
from layout import lines  # noqa: E402

run.call = openrouter.call
MODEL = openrouter.MODEL
SHOWN = 5        # up to this many rows are all on screen. Of a longer result, the first 3
QUESTIONS = PILOT / "../questions/questions.json"
measures = run.load_model(PILOT / "context/model.json")["measures"]
one_at_a_time = threading.Lock()


class Window:
    def __init__(self, budget):
        self.budget, self.runner = budget, None
        # what earlier windows cost counts as well
        self.spent = sum(json.loads(p.read_text(encoding="utf-8"))["answer"].get("cost_usd") or 0 for p in (HERE / "answers").glob("*.json"))

    def ready(self):
        if self.runner is None or self.runner.halted:
            self.runner = run.Runner(PILOT, QUESTIONS, HERE / "answers", float("inf"))        # the budget is kept in ask(), because the test counts its own

    def engine(self):
        try:
            run.load_engine(PILOT)('EVALUATE ROW("ok", 1)', timeout=10)
            return True
        except Exception:
            return False

    def ask(self, question, level):
        if self.spent >= self.budget:
            raise RuntimeError(f"The budget of ${self.budget:.2f} for this window is used.")
        self.ready()
        now = datetime.datetime.now()
        key = now.strftime("%Y%m%d-%H%M%S")
        self.runner.questions[key] = question        # the question as typed. Everything after this line is the code of the test
        answer = self.runner.answer(MODEL, level, key, 1)
        self.spent += answer["cost_usd"]
        (HERE / "answers" / f"{key}.json").write_text(json.dumps({"asked_at": now.isoformat(timespec="seconds"), "question": question, "answer": answer}, ensure_ascii=False, default=run.plain), encoding="utf-8")
        return answer


class Saved:
    """Answers of the test, for building the page. Never used for a recording."""

    def engine(self):
        return False

    def ask(self, question, level):
        ids = {q["question"].casefold(): q["id"] for q in json.loads(QUESTIONS.read_text(encoding="utf-8"))}
        files = [p for p in PILOT.glob(f"runs-deepseek*/*/{level}/{ids.get(question.casefold(), 'none')}-*.json")]
        if not files:
            raise RuntimeError("There is no saved answer to this question. Start the window without --saved to ask it.")
        return json.loads(random.choice(files).read_text(encoding="utf-8"))


def for_page(a, level):
    """What the page needs. Nothing is reworded: names, numbers and errors are the ones that came back."""
    d = {k: a.get(k) for k in ("action", "message", "dax", "choice", "columns", "row_count", "error", "error_from", "first_error", "retry_error", "ms", "query_ms", "cost_usd")}
    rows = a.get("rows") or []
    d["rows"] = rows if len(rows) <= SHOWN else rows[:3]
    d["lines"] = lines(a["dax"], measures, 32 if a.get("choice") else 66) if a.get("dax") else None
    d["raw"] = (a.get("raw_retry") or a.get("raw")) if a.get("action") == "error" else None
    return json.loads(json.dumps(d, default=run.plain))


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
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}" and self.headers.get("Origin", f"http://127.0.0.1:{self.server.server_port}") == f"http://127.0.0.1:{self.server.server_port}"

    def do_GET(self):
        if not self.mine():
            return self.send(403, {"problem": "Open the window at 127.0.0.1."})
        path = self.path.split("?")[0]
        if path == "/":
            return self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if path == "/state":
            return self.send(200, {"mode": "saved" if isinstance(window, Saved) else "live", "engine": window.engine()})
        if path in ("/fonts/plus-jakarta-sans.woff2", "/fonts/jetbrains-mono.woff2"):
            return self.send(200, (HERE / path[1:]).read_bytes(), "font/woff2")
        self.send(404, {"problem": "There is nothing here."})

    def do_POST(self):
        if self.path != "/ask" or not self.mine() or self.headers.get("Content-Type") != "application/json":
            return self.send(403, {"problem": "Only the chat window may ask."})
        try:
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            question, level = str(d["question"]).strip(), d["level"]
            assert question and len(question) <= 500 and level in run.LEVELS
        except Exception:
            return self.send(400, {"problem": "This question cannot be sent."})
        try:
            with one_at_a_time:
                self.send(200, for_page(window.ask(question, level), level))
        except Exception as e:
            self.send(500, {"problem": re.sub(r"sk-[\w-]+", "(key)", str(e))[:400] or type(e).__name__})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=8420)
    a.add_argument("--saved", action="store_true")
    a.add_argument("--budget", type=float, default=0.08, help="dollars, for all questions ever asked in this window")
    a = a.parse_args()
    run.must_be_frozen(PILOT / "FROZEN.txt", run.fingerprint())
    (HERE / "answers").mkdir(exist_ok=True)
    window = Saved() if a.saved else Window(a.budget)
    if not a.saved and window.engine():
        window.ready()
    print(f"http://127.0.0.1:{a.port} {'SAVED ANSWERS, NOT LIVE' if a.saved else 'live'}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()

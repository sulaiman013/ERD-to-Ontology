"""All tests, with made-up models and a made-up Databricks. No AI, no warehouse, no sealed question.

    python test_all.py
"""
import contextlib
import io
import json
import pathlib
import tempfile
import threading
import unittest
import unittest.mock

import common
import databricks
import estimate
import guard
import models
import packets
import prompts
import runner as runner_file
import tally
from common import DEEPSEEK, OPUS, SETUPS, Stop, load, save

STAR_TABLES = {"fact_claim": {"columns": ["claim_key", "policy_key", "event_date"], "dates": ["event_date"], "primary": ["claim_key"], "foreign": [{"columns": ["policy_key"], "table": "dim_policy", "to": ["policy_key"]}]},
               "dim_policy": {"columns": ["policy_key"], "dates": [], "primary": ["policy_key"], "foreign": []}}
LAYER = '''
class Refused(Exception):
    def __init__(self, reason, instead=None):
        super().__init__(reason); self.reason = reason; self.instead = instead
def answer(request, run_sql):
    if request.get("metrics") == ["nothing_like_it"]:
        raise Refused("There is no such number.", "Did you mean claim_count?")
    got = run_sql("SELECT COUNT(*) AS n FROM acme_star.fact_claim")
    return {"columns": ["claim_count"], "rows": got["rows"], "note": "A note.", "sql": "x"}
'''


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a)
    return out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.box = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        home = pathlib.Path(self.box.name)
        self.old = dict(common.PLACES)
        common.PLACES.update(home=home, schema=home / "schema.json", descriptions=home / "d/descriptions.json", pages=home / "o/pages.json", published=home / "o/published.json", layer=home / "layer", open=home / "open", sealed=home / "sealed")
        save(home / "schema.json", {"acme_raw": {"claim": {"columns": ["Claim_Identifier", "Claim_Open_Date"], "dates": ["Claim_Open_Date"], "primary": [], "foreign": []}}, "acme_star": STAR_TABLES})
        save(home / "d/descriptions.json", {t: {"description": f"About {t}.", "columns": {c: f"About {c}." for c in a["columns"]}} for t, a in STAR_TABLES.items()})
        save(home / "o/pages.json", [{"title": "Sitting on", "description": "Reserves.", "synonyms": ["parked"], "content": "Money set aside."}])
        save(home / "layer/calculator.py", LAYER)
        save(home / "layer/describe.py", "def describe():\n    return '# The semantic layer\\n\\n- `claim_count`: Number of claims.'\n")
        save(home / "open/questions.json", [{"id": "O1", "text": "how many claims", "history": None, "kind": "number", "person": "boss", "right_answer": "SECRET"}, {"id": "O2", "text": "and open ones", "history": "They asked about claims.", "kind": "word", "person": "auditor"}])
        import sys
        for part in ("calculator", "describe"):
            sys.modules.pop(f"part6_layer_{part}", None)
        self.home = home

    def tearDown(self):
        common.PLACES.clear()
        common.PLACES.update(self.old)
        self.box.cleanup()


class FakeDatabricks:
    """Behaves like the statement service. rows: statement -> rows, or a text for an error."""

    def __init__(self, reply=None):
        self.sent, self.reply, self.lock = [], reply or (lambda s: [["7"]]), threading.Lock()

    def __call__(self, method, path, body=None):
        if method == "POST" and path.endswith("/statements"):
            with self.lock:
                self.sent.append(body["statement"])
            got = self.reply(body["statement"])
            if isinstance(got, dict):
                return got
            if isinstance(got, str):
                return {"statement_id": "s", "status": {"state": "FAILED", "error": {"message": got}}}
            return {"statement_id": "s", "status": {"state": "SUCCEEDED"}, "manifest": {"schema": {"columns": [{"name": f"c{i}", "type_name": "LONG"} for i in range(len(got[0]) if got else 1)]}}, "result": {"data_array": got}}
        return {}


def sql(reply=None):
    fake = FakeDatabricks(reply)
    return databricks.Sql(call=fake, stamp={}, pause=lambda s: None), fake


class FakeOntology:
    def __init__(self):
        self.calls = []

    def __call__(self, body, session):
        if body["method"] == "initialize":
            return 200, "session", {"result": {}}
        if body["method"] != "tools/call":
            return 200, session, {}
        self.calls.append(body["params"])
        if body["params"]["name"] == "ontology_search":
            if body["params"]["arguments"]["search_query"] == "quota":
                return 429, session, {"message": "too many"}
            return 200, session, {"result": {"structuredContent": {"pages": [{"name": "pages/1", "display_name": "Sitting on", "description": "Reserves.", "synonyms": ["parked"]}], "snippets": [], "errors": []}}}
        if body["params"]["arguments"]["asset_id"] != "pages/1":
            return 200, session, {"error": {"code": -32602, "message": "no such page"}}
        return 200, session, {"result": {"structuredContent": {"knowledge_page": {"body": "Money set aside."}}}}


class FakeModel:
    """Says its lines one after the other."""

    def __init__(self, *lines):
        self.lines, self.seen, self.lock = list(lines), [], threading.Lock()

    def __call__(self, system, prompt):
        with self.lock:
            self.seen.append((system, prompt))
            line = self.lines.pop(0) if len(self.lines) > 1 else self.lines[0]
        if isinstance(line, BaseException):
            raise line
        return models.reply(line if isinstance(line, str) else json.dumps(line), 100, 10, 50, 0.001, 0)


END, SQL_OK = {"action": "answer", "message": "There are 7 claims."}, {"action": "sql", "sql": "SELECT COUNT(*) FROM fact_claim"}


class Guard(unittest.TestCase):
    def test_lets_reading_through(self):
        for s in ("SELECT 1", "select * from fact_claim;", "WITH a AS (SELECT 1 AS x) SELECT * FROM a JOIN acme_star.dim_policy p ON a.x = p.policy_key", "SELECT EXTRACT(YEAR FROM event_date), TRIM(BOTH ' ' FROM x) FROM workspace.acme_star.fact_claim",
                  "SELECT a IS DISTINCT FROM b FROM fact_claim, dim_policy", "SELECT * FROM (SELECT 1) t, dim_policy", "SELECT x FROM (VALUES (1), (2)) AS t(x)", "SELECT 'DROP TABLE x; -- no' AS t FROM `fact_claim`", "SELECT c.update FROM fact_claim c",
                  "SELECT * FROM fact_claim LATERAL VIEW explode(sequence(1, 3)) e AS n", "SELECT * EXCEPT (a) FROM fact_claim WHERE d > DATE'2020-01-01' /* a /* nested */ note */", "SELECT COUNT(*) FROM fact_claim WHERE x IN (SELECT y FROM acme_star.dim_policy)"):
            with self.subTest(s):
                guard.check(s, "acme_star")

    def test_refuses_the_rest(self):
        for s in ("", None, 5, "DROP TABLE x", "SELECT 1; DROP TABLE x", "WITH a AS (SELECT 1) INSERT INTO t SELECT * FROM a", "DESCRIBE x", "SHOW TABLES", "SELECT * FROM acme_raw.claim", "SELECT * FROM workspace.acme_raw.claim", "SELECT * FROM `acme_raw`.`claim`",
                  "SELECT * FROM information_schema.columns", "SELECT * FROM system.query.history", "SELECT * FROM other.t", "SELECT * FROM fact_claim, acme_clean.x", "SELECT * FROM fact_claim a JOIN b.c ON 1=1, d.e", "SELECT * FROM read_files('/x')", "SELECT ai_query('m', 'x')",
                  "SELECT * FROM csv.`/Volumes/x`", "SELECT r'\\' , x FROM acme_raw.claim --'", "SELECT * FROM IDENTIFIER('acme_raw.claim')", "SELECT secret('a','b')", "SELECT (SELECT 1 FROM acme_raw.claim)", "SELECT /* open", "SELECT * FROM (acme_raw.claim)", "SELECT http_request(1)", "SELECT * FROM 'x'"):
            with self.subTest(s), self.assertRaises(guard.NotAllowed):
                guard.check(s, "acme_star")

    def test_notes_do_not_reach_databricks(self):
        self.assertNotIn("question", guard.check("SELECT 1 -- the question was\n AS x /* question */", "acme_star"))


class Databricks(Base):
    def test_types_and_kept_results(self):
        s, fake = sql()
        a, b = s.run("SELECT 1", "acme_star"), s.run("SELECT 1 -- again", "acme_star")
        self.assertEqual((a["rows"], a["kept"], b["kept"], len(fake.sent)), ([[7]], False, True, 1))
        self.assertEqual([databricks.typed(*x) for x in (("1.5", "DECIMAL"), ("true", "BOOLEAN"), (None, "INT"), ("2024-01-01", "DATE"))], [1.5, True, None, "2024-01-01"])

    def test_same_statement_at_the_same_time_is_sent_once(self):
        s, fake = sql()
        threads = [threading.Thread(target=s.run, args=("SELECT 2", "acme_star")) for _ in range(8)]
        [t.start() for t in threads], [t.join() for t in threads]
        self.assertEqual(len(fake.sent), 1)

    def test_a_mistake_of_the_ai_is_kept_too(self):
        s, fake = sql(lambda q: "[TABLE_OR_VIEW_NOT_FOUND] no such table. SQLSTATE: 42P01")
        for _ in range(2):
            with self.assertRaises(databricks.Failed):
                s.run("SELECT * FROM x", "acme_star")
        self.assertEqual(len(fake.sent), 1)

    def test_limits_stop_the_run(self):
        for reply in ("Your account has exceeded the daily usage limit.", {"error": 429, "message": "too many"}, {"error": 403, "message": "no"}, {"error": 503, "message": "gone"}, "Something in the machine room broke."):
            with self.subTest(reply):
                s, fake = sql(lambda q: reply)
                with self.assertRaises(Stop):
                    s.run("SELECT 3", "acme_star")
                with self.assertRaises(Stop):
                    s.run("SELECT 4", "acme_star")
                self.assertNotIn("SELECT 4", fake.sent)
                self.assertFalse(list((self.home / "cache").rglob("*.json")))

    def test_missing_data_is_not_a_mistake_of_the_ai(self):
        missing = "[TABLE_OR_VIEW_NOT_FOUND] The table or view `acme_star`.`%s` cannot be found. SQLSTATE: 42P01"
        with self.assertRaises(databricks.Failed):
            sql(lambda q: missing % "invented")[0].run("SELECT * FROM invented", "acme_star")
        with self.assertRaises(Stop):
            sql(lambda q: missing % "fact_claim")[0].run("SELECT * FROM fact_claim", "acme_star")

    def test_short_trouble_is_waited_out(self):
        answers = [{"error": 429, "message": "slow down"}, {"error": 502, "message": "x"}, [["7"]]]
        s, _ = sql(lambda q: answers.pop(0))
        self.assertEqual(s.run("SELECT 5", "acme_star")["rows"], [[7]])

    def test_ontology(self):
        fake = FakeOntology()
        o = databricks.Ontology(post=fake, pause=lambda s: None)
        self.assertIn("Page pages/1: Sitting on", prompts.search_text(o.search("q", "reserve")[0]))
        o.search("q", "reserve")
        self.assertEqual(len(fake.calls), 1)
        self.assertEqual(prompts.opened_text(o.page("pages/1")[0]), load(common.PLACES["pages"])[0]["content"])
        with self.assertRaises(databricks.Failed):
            o.page("pages/2")
        with self.assertRaises(guard.NotAllowed):
            o.tool("ontology_create_page", {})
        with self.assertRaises(Stop):
            o.search("q", "quota")


class Prompts(Base):
    def test_only_what_belongs_to_a_setup(self):
        t = {s: prompts.system_prompt(s) for s in SETUPS}
        self.assertIn("Claim_Identifier", t["raw"])
        self.assertNotIn("fact_claim", t["raw"])
        self.assertIn("policy_key (points to dim_policy.policy_key)", t["star"])
        self.assertNotIn("About", t["star"])
        self.assertIn("About event_date.", t["star_described"])
        self.assertEqual([s for s in SETUPS if "search_ontology" in t[s]], ["layer_ontology"])
        self.assertEqual([s for s in SETUPS if "Money set aside." in t[s]], ["layer_text"])
        self.assertEqual([s for s in SETUPS if '"action": "sql"' in t[s]], ["raw", "star", "star_described"])
        self.assertNotRegex("".join(t.values()).split("# The semantic layer")[0], "[\u2013\u2014]")

    def test_questions_lose_their_answers(self):
        q = common.questions("open")
        self.assertNotIn("SECRET", json.dumps(q))
        self.assertEqual(q["O2"], {"question": "and open ones", "history": "They asked about claims."})


class Loop(Base):
    def go(self, *lines, setup="star", qid="O1", reply=None, ontology=None):
        self.model, (s, self.fake) = FakeModel(*lines), sql(reply)
        bench = runner_file.Bench(s, databricks.Ontology(post=ontology or FakeOntology(), pause=lambda s: None))
        self.r = runner_file.Runner(common.questions("open"), self.home / "runs-open", bench, [setup], {DEEPSEEK: 1.0, OPUS: 1.0}, {DEEPSEEK: self.model, OPUS: self.model}, lambda s: None)
        self.word = self.r.one((DEEPSEEK, setup, qid, 1))
        path = next((self.home / "runs-open").rglob("*.json"), None)
        return load(path) if path else None

    def test_query_then_answer(self):
        a = self.go(SQL_OK, END)
        self.assertEqual((a["action"], a["message"], len(a["steps"]), a["steps"][0]["rows"]), ("answer", "There are 7 claims.", 2, [[7]]))
        self.assertIn("1 row:\nc0\n7", self.model.seen[1][1])
        self.assertEqual((a["tokens_in"], a["tokens_out"]), (200, 20))
        self.assertEqual(self.r.one((DEEPSEEK, "star", "O1", 1)), "kept")

    def test_history_is_told(self):
        self.go(END, qid="O2")
        self.assertTrue(self.model.seen[0][1].startswith("Earlier in this conversation: They asked about claims."))

    def test_one_more_try_and_not_two(self):
        a = self.go({"action": "sql", "sql": "DROP TABLE x"}, {"action": "sql", "sql": "SELECT * FROM acme_raw.claim"}, SQL_OK, END)
        self.assertEqual([s.get("not_run", False) for s in a["steps"]], [False, False, True, False])
        self.assertIn("You have one more try", self.model.seen[1][1])
        self.assertIn("Reply with one of the three endings", self.model.seen[2][1])
        self.assertEqual(self.fake.sent, [])

    def test_one_check_after_nothing(self):
        first = lambda q: [["x", "2015-01-01", "2024-12-31"]] if "MIN(" in q else [[None]]
        with unittest.mock.patch.object(databricks, "typed", lambda v, k: v):
            a = self.go(SQL_OK, {"action": "sql", "sql": "SELECT 2"}, END, reply=first)
        self.assertEqual([bool(s.get("empty_check")) for s in a["steps"]], [True, False, False])
        self.assertIn("2015-01-01 to 2024-12-31", self.model.seen[1][1])

    def test_eight_steps(self):
        a = self.go(SQL_OK)
        self.assertEqual((a["action"], a["message"], len(a["steps"]), a["steps"][-1]["not_run"]), ("none", None, 8, True))
        self.assertIn("the last one", self.model.seen[-1][1])

    def test_layer(self):
        a = self.go({"action": "ask_layer", "request": {"metrics": ["nothing_like_it"]}}, {"action": "ask_layer", "request": {"metrics": ["claim_count"]}}, END, setup="layer")
        self.assertTrue(a["steps"][0]["refused"])
        self.assertIn("Did you mean claim_count?", self.model.seen[1][1])
        self.assertEqual((a["steps"][1]["rows"], a["steps"][1]["note"]), ([[7]], "A note."))

    def test_an_action_of_another_setup_is_not_offered(self):
        a = self.go({"action": "search_ontology", "query": "x"}, END, setup="layer")
        self.assertIn("there is no action", a["steps"][0]["back"].lower())

    def test_ontology(self):
        a = self.go({"action": "search_ontology", "query": "sitting on"}, {"action": "open_page", "page": "pages/1"}, END, setup="layer_ontology")
        self.assertEqual([s.get("pages") for s in a["steps"][:2]], [[{"name": "pages/1", "title": "Sitting on"}]] * 2)
        self.assertIn("Money set aside.", self.model.seen[2][1])

    def test_a_limit_is_not_an_answer(self):
        self.assertIsNone(self.go(SQL_OK, END, reply=lambda q: "exceeded the daily usage limit"))
        self.assertEqual(self.word, "stopped")
        self.assertEqual(len(list((self.home / "unfinished").glob("*.json"))), 1)
        self.assertEqual(self.r.one((OPUS, "star", "O1", 1)), "later")        # Databricks is gone for both models

    def test_a_limit_inside_the_layer(self):
        self.assertIsNone(self.go({"action": "ask_layer", "request": {"metrics": ["claim_count"]}}, END, setup="layer", reply=lambda q: {"error": 429, "message": "x"}))
        self.assertEqual(self.word, "stopped")

    def test_a_used_up_plan_stops_only_that_model(self):
        self.assertIsNone(self.go(Stop("the plan")))
        self.assertEqual((self.word, list(self.r.halted)), ("stopped", [DEEPSEEK]))

    def test_the_budget(self):
        self.go(END)
        self.r.purse.used[DEEPSEEK] = 2
        self.assertEqual(self.r.one((DEEPSEEK, "star", "O2", 1)), "stopped")

    def test_reading_replies(self):
        p = runner_file.parse
        self.assertEqual(p('```json\n{"action": "sql", "sql": "SELECT 1"}\n```\nResult: 5 {"action": "answer", "message": "5"}')["action"], "sql")
        self.assertEqual(p("There are none.")["action"], "answer")
        for bad in ("", "{not json}", '{"sql": "x"}'):
            with self.assertRaises(ValueError):
                p(bad)

    def test_many_at_once(self):
        self.go(END)
        jobs = runner_file.order([(m, "star", q, n) for m in (DEEPSEEK, OPUS) for q in ("O1", "O2") for n in (1, 2, 3)])
        count, _ = self.r.run(jobs)
        self.assertEqual(count, {"done": 11, "kept": 1})
        self.assertEqual({j[1] for j in runner_file.order([(DEEPSEEK, s, "O1", 1) for s in SETUPS])[:1]}, {"layer_ontology"})


class Judging(Base):
    def test_packets_and_tally(self):
        save(self.home / "sealed/q.json", [{"id": q, "text": q, "kind": k, "person": "boss"} for q, k in (("a", "number"), ("b", "limit"))])
        good = {"layer": {"a": 1}, "layer_ontology": {"a": 1, "b": 1}}
        for m in (DEEPSEEK, OPUS):
            for s in ("layer", "layer_ontology"):
                for q in "ab":
                    for n in (1, 2):
                        steps = [{"action": "search_ontology", "pages": [{"name": "pages/1", "title": "Reserves"}]}] if s == "layer_ontology" and q == "b" else []
                        save(self.home / f"runs-sealed/{m.split('/')[-1]}/{s}/{q}-{n}.json", {"model": m, "setup": s, "question_id": q, "question": q, "history": None, "run": n, "action": "answer", "message": "yes" if good[s].get(q) else "wrong", "steps": steps, "tokens_in": 1, "tokens_out": 1, "cost_usd": 0, "seconds": 1})
        quiet(packets.main, ["--judges", "2", "--second", "6"])
        for p in (self.home / "judge").glob("packet-*.json"):
            text = p.read_text(encoding="utf-8")
            for word in ("layer", "deepseek", "opus", "run", "steps", "sealed"):
                self.assertNotIn(word, text.lower())
            save(self.home / f"judge/verdicts-{p.stem[7:]}.json", [{"code": x["code"], "verdict": "good" if x["reply"] == "yes" else "misleading", "why": "w"} for q in load(p) for x in q["answers"]])
        with self.assertRaises(SystemExit):
            packets.main([])
        self.assertEqual(quiet(tally.main, ["--checklist", "1"]).strip(), "Complete.")
        quiet(tally.main, [])
        text = (self.home / "results/summary.md").read_text(encoding="utf-8")
        self.assertIn("good 100% against 50%, +50.0 points: layer_ontology is better. Misleading 0% against 50%. Questions better 1, worse 0, the same 1.", text)
        self.assertIn("6 of 6 the same verdict (100%), kappa 1.00", text)
        self.assertIn("| 50% | 0.5 | 0.0 |", text)
        self.assertIn("Reserves (4)", text)

    def test_kappa(self):
        self.assertAlmostEqual(tally.kappa([("good", "good"), ("good", "fair"), ("fair", "fair"), ("fair", "good")]), 0.0)

    def test_estimate(self):
        self.assertAlmostEqual(estimate.awake([{"at": 1000, "ms": 0}, {"at": 1300, "ms": 0}]), 15.0)


class Models(unittest.TestCase):
    def test_no_other_model_on_the_key(self):
        for m in (OPUS, "anthropic/claude-opus-5.6", "deepseek/deepseek-chat"):
            with self.assertRaises(Stop):
                models.deepseek("s", "p", m)
        self.assertEqual(set(models.CALL), {DEEPSEEK, OPUS})

    def test_no_key_reaches_claude(self):
        with unittest.mock.patch.dict("os.environ", {"ANTHROPIC_API_KEY": "x", "CLAUDECODE": "1", "ANTHROPIC_BASE_URL": "y"}):
            env = models.claude_environment()
        self.assertFalse([k for k in env if k.startswith("ANTHROPIC") or k == "CLAUDECODE"])

    def test_nothing_of_this_pc_gets_into_the_prompt(self):
        import isolation
        seen = isolation.look(isolation.capture())
        self.assertEqual((seen["bait"], seen["unexpected"], seen["tools"], seen["model"], seen["effort"]), (False, [], [], OPUS, "medium"))


if __name__ == "__main__":
    unittest.main()

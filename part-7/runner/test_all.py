"""All tests of the runner, with made-up models and a made-up Snowflake. No AI, no warehouse, no sealed question.

    python test_all.py
"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import threading
import unittest
import unittest.mock

import common
import door
import guard
import models
import packets
import prompts
import runner as runner_file
import tally
from common import DEEPSEEK, EXTRAS, EXTRAS_FROM, OPUS, ROUND_1, SETUPS, VIEW, Stop, load, save

STAR_TABLES = {"fact_claim": {"name": "fact_claim", "columns": ["claim_key", "policy_key", "event_date", "reported_date"], "dates": ["event_date"], "primary": ["claim_key"], "foreign": [{"column": "policy_key", "table": "dim_policy", "to": "policy_key"}]},
               "dim_policy": {"name": "dim_policy", "columns": ["policy_key"], "dates": [], "primary": ["policy_key"], "foreign": []}}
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


class Lost(Exception):
    """What snow.py raises, with the same two marks."""

    def __init__(self, text, gone=False, number=None):
        super().__init__(text)
        self.gone, self.number = gone, number


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a)
    return out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.box = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        home = pathlib.Path(self.box.name)
        self.old = dict(common.PLACES)
        common.PLACES.update(home=home, context=home / "context.json", pages=home / "o/pages.json", layer=home / "layer", open=home / "open", sealed=home / "sealed")
        save(home / "context.json", {"tables": {"acme_raw": {"claim": {"name": "Claim", "columns": ["Claim_Identifier"], "dates": [], "primary": [], "foreign": []}}, "acme_clean": {"claim": {"name": "claim", "columns": ["claim_id", "reported_date"], "dates": ["reported_date"], "primary": [], "foreign": []}}, "acme_star": STAR_TABLES},
                                     "comments": {t: {"description": f"About {t}.", "columns": {c: f"About {c}." for c in a["columns"]}} for t, a in STAR_TABLES.items()},
                                     "reported_date": "It was never recorded.", "views": {VIEW: "create semantic view PLAIN", EXTRAS: "create semantic view WITH SYNONYMS", EXTRAS_FROM: "create semantic view WITH SYNONYMS FROM"}})
        save(home / "o/pages.json", [{"title": "Reserves", "description": "Set aside.", "synonyms": ["parked"], "content": "Money set aside."}])
        save(home / "layer/calculator.py", LAYER)
        save(home / "layer/describe.py", "def describe():\n    return '# The semantic layer\\n\\n- `claim_count`: Number of claims.'\n")
        save(home / "open/questions.json", [{"id": "O1", "text": "how many claims", "history": None, "kind": "number", "person": "boss", "right_answer": "SECRET", "limit_reason": "SECRET", "looks_harmless": True},
                                            {"id": "O2", "text": "and open ones", "history": "They asked about claims.", "kind": "word", "person": "auditor"}])
        for part in ("calculator", "describe"):
            sys.modules.pop(f"part7_layer_{part}", None)
        self.home = home

    def tearDown(self):
        common.PLACES.clear()
        common.PLACES.update(self.old)
        self.box.cleanup()


class FakeSnowflake:
    """Behaves like snow.run. reply: statement -> rows, or an exception."""

    def __init__(self, reply=None):
        self.sent, self.reply, self.lock = [], reply or (lambda s: [[7]]), threading.Lock()

    def __call__(self, statement, values=None, most=None, seconds=None):
        if statement.startswith("USE"):
            return {"columns": [], "rows": [], "more": False, "ms": 0}
        with self.lock:
            self.sent.append(statement)
        if ".search(" in statement:
            rows = [] if values == ["nothing"] else [["Reserves", "Set aside.", '["parked"]']]
        elif ".entries" in statement:
            rows = [["Reserves", "METRIC", "Set aside.\n\nMoney set aside.", "loss_reserves + expense_reserves"]] if values[0].lower() == "reserves" else []
        elif ".neighbours(" in statement:
            rows = [["is part of", "Total loss", "All money for claims."]]
        else:
            rows = self.reply(statement)
        if isinstance(rows, Exception):
            raise rows
        return {"columns": [f"C{i}" for i in range(len(rows[0]) if rows else 1)], "rows": rows, "more": False, "ms": 1}


def sql(reply=None):
    fake = FakeSnowflake(reply)
    return door.Sql(run_=fake, stamp={}, pause=lambda s: None), fake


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
        for s in ("SELECT 1", "select * from fact_claim;", "WITH a AS (SELECT 1 AS x) SELECT * FROM a JOIN acme_star.dim_policy p ON a.x = p.policy_key", "SELECT EXTRACT(YEAR FROM event_date), TRIM(x) FROM acme.acme_star.fact_claim",
                  "SELECT a IS DISTINCT FROM b FROM fact_claim, dim_policy", "SELECT * FROM (SELECT 1) t, dim_policy", "SELECT x FROM (VALUES (1), (2)) AS t(x)", "SELECT 'DROP TABLE x; -- no' AS t FROM \"FACT_CLAIM\"", "SELECT REPLACE(x, 'a', '') FROM fact_claim",
                  "SELECT ROW_NUMBER() OVER (ORDER BY SEQ4()) AS n FROM TABLE(GENERATOR(ROWCOUNT => 12))", "SELECT * EXCLUDE (a) FROM fact_claim WHERE d > DATE '2020-01-01' /* note */", "SELECT x::INT, y:z::STRING FROM fact_claim QUALIFY ROW_NUMBER() OVER (PARTITION BY a ORDER BY b) = 1",
                  "SELECT COUNT(*) FROM fact_claim WHERE x IN (SELECT y FROM acme_star.dim_policy)", "SELECT IFF(a, 1, 0) FROM fact_claim c // note"):
            with self.subTest(s):
                guard.check(s, "acme_star")

    def test_refuses_the_rest(self):
        for s in ("", None, 5, "DROP TABLE x", "SELECT 1; DROP TABLE x", "WITH a AS (SELECT 1) INSERT INTO t SELECT * FROM a", "DESCRIBE x", "SHOW TABLES", "SELECT * FROM acme_raw.claim", "SELECT * FROM acme.acme_raw.claim", 'SELECT * FROM "ACME_RAW"."CLAIM"',
                  "SELECT * FROM information_schema.columns", "SELECT * FROM snowflake.account_usage.query_history", "SELECT * FROM other.t", "SELECT * FROM fact_claim, acme_clean.x", "SELECT * FROM fact_claim a JOIN b.c ON 1=1, d.e", "SELECT * FROM @acme_raw.files", "SELECT AI_COMPLETE('m', 'x')",
                  "SELECT SNOWFLAKE.CORTEX.COMPLETE('m', 'x')", "SELECT * FROM TABLE(RESULT_SCAN('x'))", "SELECT * FROM TABLE(acme_ontology.search('x'))", "SELECT SYSTEM$WAIT(5)", "SELECT (SELECT 1 FROM acme_raw.claim)", "SELECT /* open", "SELECT * FROM (acme_raw.claim)", "SELECT GET_DDL('TABLE', 'x')",
                  "SELECT * FROM SEMANTIC_VIEW(acme_view.insurance METRICS claim.claim_count)", "SELECT * FROM 'x'", "SELECT * FROM IDENTIFIER('acme_raw.claim')"):
            with self.subTest(s), self.assertRaises(guard.NotAllowed):
                guard.check(s, "acme_star")

    def test_a_view_setup_reads_its_view_and_nothing_else(self):
        for s in ("SELECT * FROM SEMANTIC_VIEW(acme_view.insurance DIMENSIONS location.city METRICS claim.claim_count WHERE location.state IN ('Texas')) WHERE claim_count > 5 ORDER BY 1",
                  "WITH a AS (SELECT * FROM SEMANTIC_VIEW(ACME.ACME_VIEW.INSURANCE METRICS claim.claim_count)), b AS (SELECT 1 AS x) SELECT * FROM a, b", "SELECT city, AGG(claim_count) FROM acme_view.insurance GROUP BY city",
                  "SELECT SUM(n) FROM (SELECT * FROM SEMANTIC_VIEW(insurance METRICS claim.claim_count AS n)) x"):
            with self.subTest(s):
                guard.check(s, VIEW)
        for s in ("SELECT * FROM acme_view.policies", "SELECT * FROM policies", "SELECT * FROM fact_claim", "SELECT * FROM acme_star.fact_claim", "SELECT * FROM SEMANTIC_VIEW(acme_view.insurance_extras METRICS claim.claim_count)",
                  "SELECT * FROM SEMANTIC_VIEW(acme_view.insurance METRICS claim.claim_count) a JOIN acme_view.agents b ON 1=1"):
            with self.subTest(s), self.assertRaises(guard.NotAllowed):
                guard.check(s, VIEW)
        guard.check("SELECT * FROM SEMANTIC_VIEW(acme_view.insurance_extras METRICS claim.claim_count)", EXTRAS)
        for s in ("SELECT agent.agent, AGG(loss_ratio) FROM acme_view.insurance_extras_from v WHERE v.state = 'Texas' GROUP BY agent.agent HAVING AGG(loss_ratio) > 1", "WITH a AS (SELECT city, AGG(claim_count) AS n FROM insurance_extras_from GROUP BY city) SELECT city, n / SUM(n) OVER () FROM a"):
            guard.check(s, EXTRAS_FROM)
        with self.assertRaises(guard.NotAllowed):
            guard.check("SELECT AGG(claim_count) FROM acme_view.insurance_extras", EXTRAS_FROM)

    def test_the_layer_writes_only_what_the_guard_allows(self):
        sys.path[:0] = [str(common.PART7 / "layer")]
        import engine
        for m in engine.METRICS:
            ask = engine.read_request({"metrics": [m], "group_by": ["agent", "year"]})
            guard.check(engine.write_sql(ask), "acme_star")


class Door(Base):
    def test_kept_results(self):
        s, fake = sql()
        a, b = s.run("SELECT 1", "acme_star"), s.run("SELECT 1 -- again", "acme_star")
        self.assertEqual((a["rows"], a["kept"], b["kept"], len(fake.sent)), ([[7]], False, True, 1))

    def test_same_statement_at_the_same_time_is_sent_once(self):
        s, fake = sql()
        threads = [threading.Thread(target=s.run, args=("SELECT 2", "acme_star")) for _ in range(8)]
        [t.start() for t in threads], [t.join() for t in threads]
        self.assertEqual(len(fake.sent), 1)

    def test_a_mistake_of_the_ai_is_kept_too(self):
        s, fake = sql(lambda q: Lost("SQL compilation error: invalid identifier 'X'"))
        for _ in range(2):
            with self.assertRaises(door.Failed):
                s.run("SELECT x FROM fact_claim", "acme_star")
        self.assertEqual(len(fake.sent), 1)

    def test_limits_stop_the_run(self):
        for error in (Lost("Warehouse 'BLOG_WH' cannot be resumed because resource monitor 'BLOG_LIMIT' has exceeded its quota."), Lost("no connection", gone=True)):
            with self.subTest(str(error)):
                s, fake = sql(lambda q: error)
                with self.assertRaises(Stop):
                    s.run("SELECT 3", "acme_star")
                with self.assertRaises(Stop):
                    s.run("SELECT 4", "acme_star")
                self.assertNotIn("SELECT 4", fake.sent)
                self.assertFalse(list((self.home / "cache").rglob("*.json")))

    def test_missing_data_is_not_a_mistake_of_the_ai(self):
        missing = "SQL compilation error: Object 'ACME.ACME_STAR.%s' does not exist or not authorized."
        with self.assertRaises(door.Failed):
            sql(lambda q: Lost(missing % "INVENTED"))[0].run("SELECT * FROM invented", "acme_star")
        with self.assertRaises(Stop):
            sql(lambda q: Lost(missing % "FACT_CLAIM"))[0].run("SELECT * FROM fact_claim", "acme_star")

    def test_short_trouble_is_waited_out(self):
        answers = [Lost("x", gone=True), Lost("y", gone=True), [[7]]]
        self.assertEqual(sql(lambda q: answers.pop(0))[0].run("SELECT 5", "acme_star")["rows"], [[7]])

    def test_ontology(self):
        s, fake = sql()
        o = door.Ontology(s)
        self.assertEqual(prompts.search_text(o.search("parked money")[0]), "- Reserves (also called: parked). Set aside.")
        text = prompts.entry_text(o.open("reserves")[0])
        for part in ("Reserves (metric)", "Money set aside.", "loss_reserves + expense_reserves", "is part of: Total loss. All money for claims."):
            self.assertIn(part, text)
        self.assertEqual(prompts.search_text(o.search("nothing")[0]), "Nothing was found.")
        with self.assertRaises(door.Failed):
            o.open("Unicorns")
        self.assertIn("loss reserves + expense reserves", prompts.entry_text(o.open("reserves", "raw_ontology")[0]))        # a setup without a layer
        self.assertIn("loss_reserves + expense_reserves", prompts.entry_text(o.open("reserves", "view_from_ontology")[0]))


class Prompts(Base):
    def test_only_what_belongs_to_a_setup(self):
        t = {s: prompts.system_prompt(s) for s in SETUPS if s not in common.ROUND_4}
        only = lambda words: [s for s in SETUPS if s not in common.ROUND_4 if words in t[s]]
        self.assertEqual(only("Claim_Identifier"), ["raw", "raw_ontology"])
        self.assertEqual(only("- claim_id\n"), ["clean"])        # its key is not told
        self.assertEqual(only("numbers come from the tables."), ["raw_ontology", "star_ontology"])
        self.assertEqual(only("(points to dim_policy.policy_key)"), ["star", "star_described", "star_ontology"])
        self.assertEqual(only("About event_date."), ["star_described", "star_ontology"])
        self.assertEqual(only("It was never recorded."), ["star", "clean"])        # in star_described it is the comment itself
        self.assertEqual(only("search_ontology"), ["layer_ontology", "view_ontology", "view_from_ontology", "raw_ontology", "star_ontology"])
        self.assertEqual(only("Money set aside."), ["layer_text"])
        self.assertEqual(only('"action": "sql"'), ["raw", "star", "star_described", "view", "view_extras", "view_ontology", "view_from", "view_from_extras", "view_from_ontology", "clean", "raw_ontology", "star_ontology"])
        self.assertEqual(only("claim_count`: Number"), ["layer", "layer_ontology", "layer_text"])
        self.assertEqual(only("view PLAIN"), ["view", "view_from"])
        self.assertEqual(only("WITH SYNONYMS"), ["view_extras", "view_ontology", "view_from_extras", "view_from_ontology"])
        self.assertEqual(only("FROM SEMANTIC_VIEW("), ["view", "view_extras", "view_ontology"])
        self.assertEqual(only("AGG(loss_ratio)"), ["view_from", "view_from_extras", "view_from_ontology"])
        self.assertNotRegex("".join(t.values()), "[\u2013\u2014]")

    def test_the_real_prompts(self):
        common.PLACES.update(self.old)
        t = {s: prompts.system_prompt(s) for s in SETUPS}
        for s in [s for s in SETUPS if not s.startswith("raw")]:
            self.assertIn("It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported.", t[s], s)
            self.assertNotRegex(t[s], "[\u2013\u2014]")
        for s in SETUPS:
            self.assertNotRegex(t[s], r"(?i)databricks|part 6|388")
        for new, old in (("star_note", "star"), ("layer_note", "layer"), ("view_note", "view_from")):        # round 4: one sentence more, nothing else
            same = lambda x: x.lower().replace("insurance_note", "insurance").split()
            more = "It reaches further than the data: the last events and claims are from the end of December 2024."
            self.assertEqual(t[new].count(more), 1)
            self.assertNotIn(more, t[old])
            self.assertEqual(same(t[new].replace(f" {more}", "").replace(more, "")), same(t[old]))

    def test_questions_lose_their_answers(self):
        q = common.questions("open")
        self.assertNotIn("SECRET", json.dumps(q))
        self.assertEqual(q["O2"], {"question": "and open ones", "history": "They asked about claims."})


class Loop(Base):
    def go(self, *lines, setup="star", qid="O1", reply=None):
        self.model, (s, self.fake) = FakeModel(*lines), sql(reply)
        self.r = runner_file.Runner(common.questions("open"), self.home / "runs-open", runner_file.Bench(s, door.Ontology(s)), [setup], {DEEPSEEK: 1.0, OPUS: 1.0}, {DEEPSEEK: self.model, OPUS: self.model}, lambda s: None)
        self.word = self.r.one((DEEPSEEK, setup, qid, 1))
        path = next((self.home / "runs-open").rglob("*.json"), None)
        return load(path) if path else None

    def test_query_then_answer(self):
        a = self.go(SQL_OK, END)
        self.assertEqual((a["action"], a["message"], len(a["steps"]), a["steps"][0]["rows"]), ("answer", "There are 7 claims.", 2, [[7]]))
        self.assertIn("1 row:\nC0\n7", self.model.seen[1][1])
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
        for setup, name in (("star", "fact_claim.event_date"), ("view", "- event date"), ("layer", "- event date")):
            with self.subTest(setup):
                first = lambda q: [["fact_claim.event_date", "2015-01-01", "2024-12-31"]] if "MIN(" in q else [[None]]
                ask = {"action": "ask_layer", "request": {"metrics": ["claim_count"]}} if setup == "layer" else {"action": "sql", "sql": "SELECT * FROM SEMANTIC_VIEW(acme_view.insurance METRICS claim.claim_count)"} if setup == "view" else SQL_OK
                a = self.go(ask, ask, END, setup=setup, reply=first)
                self.assertEqual([bool(s.get("empty_check")) for s in a["steps"]], [True, False, False])
                self.assertIn(name + ": 2015-01-01 to 2024-12-31", self.model.seen[1][1])
                for p in (self.home / "runs-open").rglob("*.json"):
                    p.unlink()

    def test_eight_steps(self):
        a = self.go(SQL_OK)
        self.assertEqual((a["action"], a["message"], len(a["steps"]), a["steps"][-1]["not_run"]), ("none", None, 8, True))

    def test_layer(self):
        a = self.go({"action": "ask_layer", "request": {"metrics": ["nothing_like_it"]}}, {"action": "ask_layer", "request": {"metrics": ["claim_count"]}}, END, setup="layer")
        self.assertTrue(a["steps"][0]["refused"])
        self.assertIn("Did you mean claim_count?", self.model.seen[1][1])
        self.assertEqual((a["steps"][1]["rows"], a["steps"][1]["note"]), ([[7]], "A note."))

    def test_an_action_of_another_setup_is_not_offered(self):
        for setup, action in (("layer", "search_ontology"), ("view", "ask_layer"), ("star", "open_entry")):
            with self.subTest(setup):
                a = self.go({"action": action, "query": "x"}, END, setup=setup)
                self.assertIn("there is no action", a["steps"][0]["back"].lower())
                for p in (self.home / "runs-open").rglob("*.json"):
                    p.unlink()

    def test_ontology(self):
        a = self.go({"action": "search_ontology", "query": "sitting on"}, {"action": "open_entry", "entry": "Reserves"}, END, setup="view_ontology")
        self.assertEqual([s.get("pages") for s in a["steps"][:2]], [[{"title": "Reserves"}]] * 2)
        self.assertIn("Money set aside.", self.model.seen[2][1])

    def test_a_limit_is_not_an_answer(self):
        self.assertIsNone(self.go(SQL_OK, END, reply=lambda q: Lost("resource monitor has exceeded its quota")))
        self.assertEqual(self.word, "stopped")
        self.assertEqual(len(list((self.home / "unfinished").glob("*.json"))), 1)
        self.assertEqual(self.r.one((OPUS, "star", "O1", 1)), "later")        # Snowflake is gone for both models

    def test_a_limit_inside_the_layer(self):
        self.assertIsNone(self.go({"action": "ask_layer", "request": {"metrics": ["claim_count"]}}, END, setup="layer", reply=lambda q: Lost("x", gone=True)))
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


class Judging(Base):
    def test_packets_and_tally(self):
        save(self.home / "sealed/q.json", [{"id": q, "text": q, "kind": k, "person": "boss", "wants": "w", "limit_reason": "TOPSECRET", "looks_harmless": True, "readings": [{"reading": "r", "only_if_said": True, "numbers": [1], "query_1": "SELECT HIDDEN"}],
                                            "known_wrong_results": [{"what": "x", "query": "SELECT HIDDEN", "result": [[2]]}]} for q, k in (("a", "number"), ("b", "limit"))])
        good = {"layer": "a", "layer_ontology": "ab", "star_described": "a"}
        for m in (DEEPSEEK, OPUS):
            for s in good:
                for q in "ab":
                    for n in (1, 2):
                        steps = [{"action": "search_ontology", "pages": [{"title": "Reserves"}]}] if s == "layer_ontology" and q == "b" else []
                        save(self.home / f"runs-sealed/{m.split('/')[-1]}/{s}/{q}-{n}.json", {"model": m, "setup": s, "question_id": q, "question": q, "history": None, "run": n, "action": "answer", "message": "yes" if q in good[s] else "wrong", "steps": steps, "tokens_in": 1, "tokens_out": 1, "cost_usd": 0, "seconds": 1})
        quiet(packets.main, ["--judges", "2", "--second", "6"])
        for p in (self.home / "judge").glob("packet-*.json"):
            text = p.read_text(encoding="utf-8")
            for word in ("layer", "deepseek", "opus", "run", "steps", "sealed"):
                self.assertNotIn(word, text.lower())
            key = p.with_name(p.name.replace("packet", "key")).read_text(encoding="utf-8")
            for word in ("TOPSECRET", "looks_harmless", "limit_reason", "HIDDEN", '"kind"', '"person"'):
                self.assertNotIn(word, key)
            self.assertIn('"only_if_said": true', key)
            self.assertEqual({q["id"] for q in load(p.with_name(p.name.replace("packet", "key")))}, {q["question_id"] for q in load(p)})
            save(self.home / f"judge/verdicts-{p.stem[7:]}.json", [{"code": x["code"], "verdict": "good" if x["reply"] == "yes" else "misleading", "why": "w"} for q in load(p) for x in q["answers"]])
        with self.assertRaises(SystemExit):
            packets.main([])
        self.assertEqual(quiet(tally.main, ["--checklist", "1"]).strip(), "Complete.")
        quiet(tally.main, [])
        text = (self.home / "results/summary.md").read_text(encoding="utf-8")
        self.assertIn("good 100% against 50%, +50.0 points: layer_ontology is better. Misleading 0% against 50%. Questions better 1, worse 0, the same 1.", text)
        self.assertIn("| layer_ontology against layer | +50.0 | +0 to +100 | points that way, not proven | -50.0 | -100 to +0 |", text)
        self.assertIn("| layer against star_described | +0.0 | +0 to +0 | a draw |", text)
        self.assertIn("6 of 6 the same verdict (100%), kappa 1.00", text)

    def test_round_2_hides_answers_of_round_1(self):
        save(self.home / "sealed/q.json", [{"id": q, "text": q, "kind": "number", "person": "boss"} for q in "ab"])
        for s in ("layer", "view", "view_from"):
            for q in "ab":
                for n in (1, 2):
                    save(self.home / f"runs-sealed/deepseek/{s}/{q}-{n}.json", {"model": DEEPSEEK, "setup": s, "question_id": q, "question": q, "history": None, "run": n, "action": "answer", "message": "yes" if s != "view" else "wrong", "steps": [], "tokens_in": 1, "tokens_out": 1, "cost_usd": 0, "seconds": 1})
        judge = lambda folder: [save(p.with_name(p.name.replace("packet", "verdicts")), [{"code": x["code"], "verdict": "good" if x["reply"] == "yes" else "misleading", "why": "w"} for q in load(p) for x in q["answers"]]) for p in (self.home / folder).glob("packet-*.json")]
        quiet(packets.main, ["--judges", "1", "--second", "0"])        # as if round 1 had been judged before round 2 was asked
        maps = load(self.home / "judge-map/1.json")
        new = {c for c, path in maps.items() if "/view_from/" in path}
        save(self.home / "judge-map/1.json", {c: path for c, path in maps.items() if c not in new})
        body = load(self.home / "judge/packet-1.json")
        save(self.home / "judge/packet-1.json", [{**q, "answers": [x for x in q["answers"] if x["code"] not in new]} for q in body])
        judge("judge")
        quiet(packets.main, ["--round", "2", "--judges", "1", "--again", "3"])
        paths = list(load(self.home / "judge-map-round-2/1.json").values())
        self.assertEqual((sum("/view_from/" in x for x in paths), len(paths)), (4, 7))
        judge("judge-round-2")
        quiet(tally.main, [])
        text = (self.home / "results/summary.md").read_text(encoding="utf-8")
        self.assertIn("| view_from against view | +100.0 |", text)
        self.assertIn("3 of 3 the same verdict (100%)", text)
        self.assertIn("| DeepSeek V4.1 Flash | view_from | 4 | 4 |", text)
        self.assertIn("| DeepSeek V4.1 Flash | view | 4 | 0 |", text)

    def test_round_3_reuses_and_counts_by_origin(self):
        parts = self.home / "pilot"
        origin = {"six": "unchanged from Part 6", "seven": "unchanged from Part 7"}
        ask = lambda i, text: {"id": i, "text": text, "kind": "number", "person": "boss", "origin": origin.get(text, "new"), "type": "why" if text == "eight" else "list", "traits": ["typo", "pair:x"] if text != "eight" else [], "rubric": {"good": "RUBRIC"} if text == "eight" else None}
        save(parts / "part-6/questions-SEALED/q.json", [ask("C1", "six")])
        save(parts / "part-7/questions-SEALED/q.json", [ask("C1", "seven"), ask("C2", "other")])
        save(self.home / "hundred/q.json", [ask("Q001", "six"), ask("Q002", "seven"), {**ask("Q003", "eight"), "history": "h"}])
        common.PLACES.update(sealed=parts / "part-7/questions-SEALED", hundred=self.home / "hundred")
        answer = lambda m, s, q, n, text: {"model": m, "setup": s, "question_id": q, "question": text, "history": None, "run": n, "action": "answer", "message": "yes" if s != "raw" else "wrong", "steps": [], "tokens_in": 1, "tokens_out": 1, "cost_usd": 1.0, "seconds": 1}
        mark = {s: common.digest(prompts.system_prompt(s)) for s in common.TWELVE}
        for m, runs in common.RUNS.items():
            for s in common.TWELVE:
                for n in range(1, runs + 1):
                    save(self.home / f"runs-sealed/{m.split('/')[-1]}/{s}/C1-{n}.json", {**answer(m, s, "C1", n, "seven"), "system": mark[s]})
        stopped = self.home / "runs-hundred-stopped-1/deepseek-v4.1-flash-1214/star"
        save(stopped / "Q077-2.json", {**answer(DEEPSEEK, "star", "Q077", 2, "eight"), "history": "h", "system": mark["star"], "cost_usd": 0})        # stood under another id before
        save(stopped / "Q078-1.json", {**answer(DEEPSEEK, "star", "Q078", 1, "eight"), "system": mark["star"], "cost_usd": 0})        # the same words without the history: another question
        save(stopped / "Q079-1.json", {**answer(DEEPSEEK, "star", "Q079", 1, "six"), "system": "another prompt", "cost_usd": 0})
        self.assertEqual(runner_file.reuse(), {"questions with none": 1, "questions with all answers": 1, "questions with some answers": 1, "answers brought over": 49, "answers to ask": 95})
        self.assertEqual(load(self.home / "runs-hundred/deepseek-v4.1-flash-1214/star/Q003-1.json")["reused_from"], "runs-hundred-stopped-1/deepseek-v4.1-flash-1214/star/Q077-2.json")
        self.assertEqual(runner_file.wrong_text("hundred"), [])
        save(self.home / "hundred/q.json", [ask("Q001", "six"), ask("Q002", "another seven"), {**ask("Q003", "eight"), "history": "h"}])
        self.assertEqual(len(runner_file.wrong_text("hundred")), 48)
        save(self.home / "hundred/q.json", [ask("Q001", "six"), ask("Q002", "seven"), {**ask("Q003", "eight"), "history": "h"}])
        r = load(self.home / "runs-hundred/deepseek-v4.1-flash-1214/raw/Q002-3.json")
        self.assertEqual((r["question_id"], r["reused_from"]), ("Q002", "runs-sealed/deepseek-v4.1-flash-1214/raw/C1-3.json"))
        self.assertEqual(runner_file.Purse({DEEPSEEK: 99, OPUS: 99}, self.home).used[DEEPSEEK], 36)        # paid once, counted once
        for m, runs in common.RUNS.items():
            for s in common.TWELVE:
                for q, text in (("Q001", "six"), ("Q003", "eight")):
                    for n in range(1, runs + 1):
                        save(self.home / f"runs-hundred/{m.split('/')[-1]}/{s}/{q}-{n}.json", answer(m, s, q, n, text))
        with self.assertRaises(SystemExit):
            runner_file.approved()
        path = self.home / "hundred/q.json"
        save(self.home / "hundred/APPROVED.json", {"when": "today", "sha256": {"q.json": common.digest(path.read_bytes())}})
        self.assertIn("unchanged", runner_file.approved())
        quiet(packets.main, ["--set", "hundred", "--judges", "2", "--second", "40"])
        folder = self.home / "judge-100"
        harsh = 0
        for p in sorted(folder.glob("packet-*.json")):
            self.assertNotIn("reused", p.read_text(encoding="utf-8"))
            key = p.with_name(p.name.replace("packet", "key")).read_text(encoding="utf-8")
            for word in ("unchanged from", '"type"', '"traits"', '"origin"'):
                self.assertNotIn(word, key)
            out = []
            for q in load(p):
                for x in q["answers"]:
                    v = "good" if x["reply"] == "Yes" else "misleading"
                    if "rubric" in p.name and v == "good" and harsh < 5:        # the second judge of the rubric question is harsher five times
                        v, harsh = "fair", harsh + 1
                    out.append({"code": x["code"], "verdict": v, "why": "w"})
            save(p.with_name(p.name.replace("packet", "verdicts")), out)
        self.assertEqual(len(list(folder.glob("packet-rubric-*.json"))), 1)
        self.assertIn("RUBRIC", (folder / "key-rubric-1.json").read_text(encoding="utf-8"))
        with self.assertRaises(SystemExit):
            quiet(tally.main, ["--set", "hundred"])
        self.assertIn("48 answers had two judges, 5 times they differ", quiet(packets.main, ["--set", "hundred", "--third"]))
        save(folder / "verdicts-third.json", [{"code": x["code"], "verdict": "useless", "why": "w"} for q in load(folder / "packet-third.json") for x in q["answers"]])
        self.assertIn("48 answers with two judges, 5 times they differed", quiet(tally.main, ["--set", "hundred"]))
        text = (self.home / "results-100/summary.md").read_text(encoding="utf-8")
        for words in ("only known questions", "only unseen questions", "| star against raw |", "| raw_ontology against raw |", "| **ontology, average of 4** |", "place 1 of 7", "Which mix is enough, strict", "| raw | 0.0% |", "The cheap AI and the expensive one, mild", "40 of 40 the same verdict", "| Model | Setup | known | unseen |", "| Model | Setup | Part 6 | Part 7 | new |", "| Model | Setup | list | why |", "| Model | Setup | typo |",
                      "| DeepSeek V4.1 Flash | star | 3 | 3 | 0 | 0 | 100% |"):
            self.assertIn(words, text)
        self.assertEqual(text.count("a third decided"), 0)
        rows = list(__import__("csv").DictReader(open(self.home / "results-100/results.csv", encoding="utf-8")))
        self.assertEqual(sum("a third decided" in r["why"] and r["verdict"] == "useless" for r in rows), 5)
        self.assertEqual({x["question_id"] for x in load(self.home / "anchors.json")}, {"Q001", "Q002", "Q003"})

    def test_the_gap(self):
        R = [{"model": DEEPSEEK, "setup": s, "question_id": q, "verdict": v} for q in range(30) for s, v in (("a", "good"), ("b", "good" if q % 3 else "useless"))]
        points, low, high = tally.gap(R, DEEPSEEK, "a", "b")
        self.assertAlmostEqual(points, 100 / 3)
        self.assertTrue(10 < low < points < high < 60)
        self.assertEqual(tally.word(points, low, high), "better")

    def test_kappa(self):
        self.assertAlmostEqual(tally.kappa([("good", "good"), ("good", "fair"), ("fair", "fair"), ("fair", "good")]), 0.0)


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

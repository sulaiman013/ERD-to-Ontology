"""All tests of the runner, with made-up models and a made-up Databricks. No AI, no warehouse, no question that counts.

    python test_all.py
"""
import contextlib
import csv
import io
import json
import pathlib
import sys
import tempfile
import threading
import types
import unittest
import unittest.mock

import anchors
import common
import door
import guard
import models
import packets
import prompts
import runner as runner_file
import searches
import tally
from common import DEEPSEEK, EXTRAS, OPUS, SETUPS, VIEW, Stop, load, save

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
    """What dbx.py raises, with the same marks."""

    def __init__(self, text, gone=False, limit=False, slow=False):
        super().__init__(text)
        self.gone, self.limit, self.slow = gone, limit, slow


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a)
    return out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.box = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        home = pathlib.Path(self.box.name)
        self.old = dict(common.PLACES)
        common.PLACES.update(home=home, context=home / "context.json", pages=home / "o/pages.json", layer=home / "layer", open=home / "open", hundred=home / "hundred")
        save(home / "context.json", {"tables": {"acme_raw": {"claim": {"name": "Claim", "columns": ["Claim_Identifier"], "dates": [], "primary": [], "foreign": []}}, "acme_star": STAR_TABLES, "acme_clean": {"claim": {"name": "claim", "columns": ["claim_id", "event_date", "reported_date"], "dates": ["event_date"], "primary": [], "foreign": []}}},
                                     "comments": {t: {"description": f"About {t}.", "columns": {c: f"About {c}." for c in a["columns"]}} for t, a in STAR_TABLES.items()},
                                     "reported_date": "It was never recorded.", "views": {VIEW: {"insurance": "measures: PLAIN", "claims": "measures: C", "claim_amounts": "measures: A"}, EXTRAS: {"insurance": "synonyms: WITH", "claims": "measures: C", "claim_amounts": "measures: A"}}})
        save(home / "o/pages.json", [{"title": "Reserves", "description": "Set aside.", "synonyms": ["parked"], "content": "Money set aside."}])
        save(home / "layer/calculator.py", LAYER)
        save(home / "layer/describe.py", "def describe():\n    return '# The semantic layer\\n\\n- `claim_count`: Number of claims.'\n")
        save(home / "open/questions.json", [{"id": "O1", "text": "how many claims", "history": None, "kind": "number", "person": "boss", "right_answer": "SECRET", "limit_reason": "SECRET", "looks_harmless": True},
                                            {"id": "O2", "text": "and open ones", "history": "They asked about claims.", "kind": "word", "person": "auditor"}])
        for part in ("calculator", "describe"):
            sys.modules.pop(f"dbx100_layer_{part}", None)
        self.home = home

    def tearDown(self):
        common.PLACES.clear()
        common.PLACES.update(self.old)
        self.box.cleanup()


class FakeDatabricks:
    """Behaves like dbx.run. reply: statement -> rows, or an exception."""

    def __init__(self, reply=None):
        self.sent, self.places, self.reply, self.lock = [], [], reply or (lambda s: [[7]]), threading.Lock()

    def __call__(self, statement, schema=None, most=None, seconds=None):
        with self.lock:
            self.sent.append(statement)
            self.places.append(schema)
        rows = self.reply(statement)
        if isinstance(rows, Exception):
            raise rows
        return {"columns": [f"C{i}" for i in range(len(rows[0]) if rows else 1)], "rows": rows, "more": False, "ms": 1}


def sql(reply=None):
    fake = FakeDatabricks(reply)
    return door.Sql(run_=fake, stamp={}, pause=lambda s: None), fake


def pages(name, arguments):
    """Behaves like the MCP server."""
    if name == "ontology_get_asset_info":
        assert arguments["asset_id"] == "pages/1"
        return {"asset_id": "pages/1", "knowledge_page": {"body": "Money set aside.", "linked_assets": []}}
    if arguments["search_query"] == "nothing":
        return {"pages": [], "snippets": []}
    snippets = [{"headline": "H", "text": "LEARNED", "source": {"asset_name": "x"}}] if arguments["search_query"] == "learned" else []
    return {"pages": [{"name": "pages/1", "display_name": "Reserves", "description": "Set aside.", "synonyms": ["parked"]}], "snippets": snippets}


def onto(s, ask=pages):
    return door.Ontology(s, ask=ask, ids={"Reserves": "pages/1"}, stamp="x", pause=lambda s: None)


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
                  "SELECT a IS DISTINCT FROM b FROM fact_claim, dim_policy", "SELECT * FROM (SELECT 1) t, dim_policy", "SELECT x FROM (VALUES (1), (2)) AS t(x)", "SELECT 'DROP TABLE x; -- no' AS t FROM `fact_claim`", "SELECT REPLACE(x, 'a', '') FROM fact_claim",
                  "SELECT * FROM fact_claim WHERE d > DATE'2020-01-01' /* note */", "SELECT x::INT FROM fact_claim QUALIFY ROW_NUMBER() OVER (PARTITION BY a ORDER BY b) = 1", "SELECT * FROM fact_claim LATERAL VIEW EXPLODE(SEQUENCE(1, 3)) t AS n",
                  "SELECT COUNT(*) FILTER (WHERE x) FROM fact_claim WHERE x IN (SELECT y FROM acme_star.dim_policy)", "SELECT a <=> b FROM fact_claim c -- note"):
            with self.subTest(s):
                guard.check(s, "acme_star")

    def test_refuses_the_rest(self):
        for s in ("", None, 5, "DROP TABLE x", "SELECT 1; DROP TABLE x", "WITH a AS (SELECT 1) INSERT INTO t SELECT * FROM a", "DESCRIBE x", "SHOW TABLES", "SELECT * FROM acme_raw.claim", "SELECT * FROM acme.acme_raw.claim", "SELECT * FROM `acme_raw`.`claim`",
                  "SELECT * FROM workspace.acme_star.fact_claim", "SELECT * FROM information_schema.columns", "SELECT * FROM system.query.history", "SELECT * FROM other.t", "SELECT * FROM fact_claim, acme_clean.x", "SELECT * FROM fact_claim a JOIN b.c ON 1=1, d.e",
                  "SELECT AI_QUERY('m', 'x')", "SELECT * FROM READ_FILES('x')", "SELECT (SELECT 1 FROM acme_raw.claim)", "SELECT /* open", "SELECT * FROM (acme_raw.claim)", "SELECT * FROM acme_view.insurance", "SELECT * FROM acme_parts.agents", "SELECT * FROM 'x'",
                  "SELECT * FROM IDENTIFIER('acme_raw.claim')"):
            with self.subTest(s), self.assertRaises(guard.NotAllowed):
                guard.check(s, "acme_star")

    def test_a_view_setup_reads_its_views_and_nothing_else(self):
        for s in ("SELECT city, MEASURE(claim_count) FROM acme_view.insurance GROUP BY city", "WITH a AS (SELECT state, MEASURE(total_loss) AS x FROM claims GROUP BY state), b AS (SELECT state, MEASURE(total_premium) AS y FROM acme.acme_view.insurance GROUP BY ALL) SELECT * FROM a JOIN b USING (state)",
                  "SELECT SUM(n) FROM (SELECT MEASURE(claim_count) AS n FROM claim_amounts) x"):
            with self.subTest(s):
                guard.check(s, VIEW)
        for s in ("SELECT * FROM acme_parts.policies", "SELECT * FROM acme_star.fact_claim", "SELECT MEASURE(claim_count) FROM acme_view_extras.claims", "SELECT MEASURE(x) FROM claims c JOIN acme_parts.agents b ON 1=1"):
            with self.subTest(s), self.assertRaises(guard.NotAllowed) as said:
                guard.check(s, VIEW)
            self.assertIn("Only the metric views of acme_view can be read", str(said.exception))
        guard.check("SELECT MEASURE(claim_count) FROM acme_view_extras.claims", EXTRAS)

    def test_the_layer_writes_only_what_the_guard_allows(self):
        sys.path[:0] = [str(common.OURS / "layer")]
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
        s, fake = sql(lambda q: Lost("[UNRESOLVED_COLUMN] A column with name `x` cannot be resolved. SQLSTATE: 42703"))
        for _ in range(2):
            with self.assertRaises(door.Failed):
                s.run("SELECT x FROM fact_claim", "acme_star")
        self.assertEqual(len(fake.sent), 1)

    def test_limits_stop_the_run(self):
        for error in (Lost("the daily quota is used", gone=True, limit=True), Lost("no connection", gone=True)):
            with self.subTest(str(error)):
                s, fake = sql(lambda q: error)
                with self.assertRaises(Stop):
                    s.run("SELECT 3", "acme_star")
                with self.assertRaises(Stop):
                    s.run("SELECT 4", "acme_star")
                self.assertNotIn("SELECT 4", fake.sent)
                self.assertFalse(list((self.home / "cache").rglob("*.json")))

    def test_missing_data_is_not_a_mistake_of_the_ai(self):
        missing = "[TABLE_OR_VIEW_NOT_FOUND] The table or view `acme`.`acme_star`.`%s` cannot be found. SQLSTATE: 42P01"
        with self.assertRaises(door.Failed):
            sql(lambda q: Lost(missing % "invented"))[0].run("SELECT * FROM invented", "acme_star")
        with self.assertRaises(Stop):
            sql(lambda q: Lost(missing % "fact_claim"))[0].run("SELECT * FROM fact_claim", "acme_star")

    def test_short_trouble_is_waited_out(self):
        answers = [Lost("x", gone=True), Lost("y", gone=True), [[7]]]
        self.assertEqual(sql(lambda q: answers.pop(0))[0].run("SELECT 5", "acme_star")["rows"], [[7]])

    def test_the_schema_goes_along(self):
        s, fake = sql()
        s.run("SELECT 1", "acme_star"), s.run("SELECT 1", "acme_raw")
        self.assertEqual(fake.places, ["acme_star", "acme_raw"])        # the same words on another schema are another question

    def test_too_slow_is_told_to_the_ai(self):
        with self.assertRaises(door.Failed):
            sql(lambda q: Lost("ran longer", slow=True))[0].run("SELECT 6", "acme_star")

    def test_ontology(self):
        s, fake = sql()
        o = onto(s)
        self.assertEqual(prompts.search_text(o.search("parked money")[0]), "- Reserves (also called: parked). Set aside.")
        self.assertEqual(prompts.entry_text(o.open("reserves")[0]), "Reserves (page)\n\nMoney set aside.")
        self.assertTrue(o.open("Reserves")[1])
        self.assertEqual(prompts.search_text(o.search("nothing")[0]), "Nothing was found.")
        with self.assertRaises(door.Failed):
            o.open("Unicorns")
        self.assertNotIn("pages/1", "".join(p.read_text(encoding="utf-8") for p in (self.home / "cache").rglob("*.json")))        # no id is saved

    def test_field_names_are_taken_out_only_where_the_layer_is_missing(self):
        s, _ = sql()
        body = "Add up `total_loss`. In the semantic layer that is `total_loss`."
        o = door.Ontology(s, ask=lambda name, arguments: {"knowledge_page": {"body": body}} if name == "ontology_get_asset_info" else pages(name, arguments), ids={"Reserves": "pages/1"}, stamp="x")
        for who in ("raw_ontology", "layer_ontology", "star_ontology", "view_from_ontology", "check", "raw_ontology"):        # the kept result is the page as it is, whoever came first
            self.assertEqual(o.open("Reserves", who)[0]["definition"], "Add up total loss." if who in ("raw_ontology", "star_ontology") else body, who)
        self.assertEqual(o.search("parked", "raw_ontology")[0], o.search("parked", "layer_ontology")[0])        # everybody searches the same pages

    def test_learned_snippets_are_written_down_and_not_shown(self):
        s, _ = sql()
        self.assertNotIn("LEARNED", prompts.search_text(onto(s).search("learned")[0]))
        self.assertEqual(load(next((self.home / "learned").glob("*.json")))["snippets"][0]["text"], "LEARNED")

    def test_a_gone_ontology_stops_the_run(self):
        def gone(name, arguments):
            raise ConnectionError("HTTP 429 usage limit")
        s, _ = sql()
        with self.assertRaises(Stop):
            onto(s, gone).search("x")
        with self.assertRaises(Stop):
            s.run("SELECT 7", "acme_star")

    def test_no_address_leaves(self):
        import re
        text = door.dbx().clean("see https://dbc-1234-ab.cloud.databricks.com/sql?o=77 now")
        self.assertFalse(re.search("dbc|77", text))


class Prompts(Base):
    def test_only_what_belongs_to_a_setup(self):
        t = {s: prompts.system_prompt(s) for s in SETUPS}
        only = lambda words: [s for s in SETUPS if words in t[s]]
        self.assertEqual(only("Claim_Identifier"), ["raw", "raw_ontology"])
        self.assertEqual(only("claim_id"), ["clean"])
        self.assertEqual(only("(points to dim_policy.policy_key)"), ["star", "star_described", "star_ontology"])
        self.assertEqual(only("primary key"), ["star", "star_described", "star_ontology"])
        self.assertEqual(only("About event_date."), ["star_described", "star_ontology"])
        self.assertEqual(only("It was never recorded."), ["clean", "star"])        # with descriptions it is the comment itself
        self.assertEqual(only("search_ontology"), ["raw_ontology", "star_ontology", "layer_ontology", "view_from_ontology"])
        self.assertEqual(only("Money set aside."), ["layer_text"])
        self.assertEqual(only('"action": "sql"'), ["raw", "clean", "star", "star_described", "raw_ontology", "star_ontology", "view_from", "view_from_extras", "view_from_ontology"])
        self.assertEqual(only("claim_count`: Number"), ["layer", "layer_ontology", "layer_text"])
        self.assertEqual(only("measures: PLAIN"), ["view_from"])
        self.assertEqual(only("synonyms: WITH"), ["view_from_extras", "view_from_ontology"])
        self.assertEqual(only("FROM acme_view.insurance"), ["view_from"])
        self.assertEqual(only("FROM acme_view_extras.insurance"), ["view_from_extras", "view_from_ontology"])
        self.assertNotRegex("".join(t.values()), "[\u2013\u2014]")

    def test_the_real_prompts(self):
        common.PLACES.update(self.old)
        t = {s: " ".join(prompts.system_prompt(s).replace("\\\n", "").replace("\\ ", " ").split()) for s in SETUPS}        # Databricks breaks long comments over lines
        for s in [s for s in SETUPS if not s.startswith("raw")]:
            self.assertIn("It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported.", t[s], s)
            self.assertNotRegex(t[s], "[\u2013\u2014]")
        for s in SETUPS:
            self.assertNotRegex(t[s], r"(?i)snowflake|part 6|388|semantic_view|dbc-")

    def test_questions_lose_their_answers(self):
        q = common.questions("open")
        self.assertNotIn("SECRET", json.dumps(q))
        self.assertEqual(q["O2"], {"question": "and open ones", "history": "They asked about claims."})


class Loop(Base):
    def go(self, *lines, setup="star", qid="O1", reply=None):
        self.model, (s, self.fake) = FakeModel(*lines), sql(reply)
        self.r = runner_file.Runner(common.questions("open"), self.home / "runs-open", runner_file.Bench(s, onto(s)), [setup], {DEEPSEEK: 1.0, OPUS: 1.0}, {DEEPSEEK: self.model, OPUS: self.model}, lambda s: None)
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
        for setup, name in (("star", "fact_claim.event_date"), ("view_from", "- event date"), ("layer", "- event date"), ("clean", "claim.event_date"), ("star_ontology", "fact_claim.event_date")):
            with self.subTest(setup):
                first = lambda q: [["fact_claim.event_date", "2015-01-01", "2024-12-31"]] if "MIN(" in q else [[None]]
                ask = {"action": "ask_layer", "request": {"metrics": ["claim_count"]}} if setup == "layer" else {"action": "sql", "sql": "SELECT MEASURE(claim_count) AS n FROM acme_view.insurance"} if setup == "view_from" else {"action": "sql", "sql": "SELECT COUNT(*) FROM claim"} if setup == "clean" else SQL_OK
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
        for setup, action in (("layer", "search_ontology"), ("view_from", "ask_layer"), ("star", "open_entry"), ("clean", "search_ontology"), ("raw_ontology", "ask_layer")):
            with self.subTest(setup):
                a = self.go({"action": action, "query": "x"}, END, setup=setup)
                self.assertIn("there is no action", a["steps"][0]["back"].lower())
                for p in (self.home / "runs-open").rglob("*.json"):
                    p.unlink()

    def test_ontology(self):
        a = self.go({"action": "search_ontology", "query": "sitting on"}, {"action": "open_entry", "entry": "Reserves"}, END, setup="view_from_ontology")
        self.assertEqual([s.get("pages") for s in a["steps"][:2]], [[{"title": "Reserves"}]] * 2)
        self.assertIn("Money set aside.", self.model.seen[2][1])

    def test_a_limit_is_not_an_answer(self):
        self.assertIsNone(self.go(SQL_OK, END, reply=lambda q: Lost("the quota is used", gone=True, limit=True)))
        self.assertEqual(self.word, "stopped")
        self.assertEqual(len(list((self.home / "unfinished").glob("*.json"))), 1)
        self.assertEqual(self.r.one((OPUS, "star", "O1", 1)), "later")        # Databricks is gone for both models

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


class Searches(Base):
    def test_place_of_the_opened_page(self):
        found = lambda *t: {"action": "search_ontology", "pages": [{"title": x} for x in t]}
        opened = lambda t: {"action": "open_entry", "pages": [{"title": t}]}
        a = {"model": DEEPSEEK, "setup": "layer_ontology", "question_id": "Q1", "run": 1, "steps": [found("a", "b", "c", "d"), opened("d"), found(), found("b", "e"), opened("a"), opened("E"), {"action": "open_entry", "pages": None}, opened("z")]}
        rows, lost = searches.read_answer(a)
        self.assertEqual([(r["step"], r["pages"], r["opened_places"]) for r in rows], [(1, 4, [4, 1]), (3, 0, []), (4, 2, [2])])
        self.assertEqual(lost, 1)        # z was in no search
        self.assertEqual([r["opened_in_first_three"] for r in rows], ["some", "", "yes"])


    def test_what_an_unsteady_search_could_have_cost(self):
        sys.path[:0] = [str(common.OURS / "ontology")]
        import search_cost
        run = {"x": {"got": ["a", "b"], "uses": [("Q1", ["b"]), ("Q2", [])]}, "y": {"got": ["c"], "uses": [("Q2", [])]}}
        passes = [{"x": ["a", "b"], "y": ["c"]}, {"x": ["a"], "y": ["d", "c"]}, {"x": ["b", "a"], "y": ["c"]}, {"x": [], "y": ["c"]}, {"x": ["a", "b"], "y": ["c"]}]
        got = search_cost.measure(run, passes, {"Q1": "b", "Q2": "d"})
        self.assertEqual((got["searches"], got["same list every time"], got["same list, mean of the passes"]), (2, 0, 1.2))
        self.assertEqual((got["with an opened page"], got["opened page missing at least once"], got["opened page missing every time"], got["opened page missing, mean of the passes"]), (1, 1, 0, 0.4))
        self.assertEqual((got["search and needed page"], got["needed page there in the run"], got["needed page there, passes from fewest to most"]), (3, 1, [0, 1, 1, 1, 1]))
        self.assertEqual((got["there in the run, missing at least once"], got["missing in the run, there at least once"]), (1, 1))
        self.assertNotIn("search and needed page", search_cost.measure(run, passes, {}))


class Round4(Base):
    def test_one_sentence_more_and_nothing_else(self):
        common.PLACES.update(self.old)
        for part in ("calculator", "describe"):
            sys.modules.pop(f"dbx100_layer_{part}", None)
        for new, old, times in (("star_note", "star", 1), ("layer_note", "layer", 1)):
            a, b = prompts.system_prompt(new), prompts.system_prompt(old)
            self.assertEqual(a.count(prompts.note()), times)
            self.assertEqual(" ".join(a.replace(prompts.note(), "").split()), " ".join(b.split()))
        self.assertFalse(set(common.ROUND_4) & set(SETUPS))


class Again(Base):
    """A run over days, and questions that are written again in between."""
    ANSWER = {"model": DEEPSEEK, "setup": "star", "run": 1, "history": None, "action": "answer", "message": "yes", "steps": [], "cost_usd": 1.0}

    def test_a_stopped_run_goes_on(self):
        state = {"limit": True}
        s, _ = sql(lambda q: Lost("quota", gone=True, limit=True) if state["limit"] else [[7]])
        jobs = [(DEEPSEEK, "star", q, n) for q in ("O1", "O2") for n in (1, 2, 3)]
        new = lambda s: runner_file.Runner(common.questions("open"), self.home / "runs-open", runner_file.Bench(s, onto(s)), ["star"], {DEEPSEEK: 1.0, OPUS: 1.0}, {DEEPSEEK: lambda a, p: models.reply(json.dumps(END if "What came back" in p else SQL_OK), 1, 1, 0, 0, 0)}, lambda s: None)
        count, _ = new(s).run(jobs)
        self.assertNotIn("done", count)
        self.assertFalse(list((self.home / "runs-open").rglob("*.json")))
        state["limit"] = False
        self.assertEqual(new(sql()[0]).run(jobs)[0], {"done": 6})
        self.assertEqual(new(sql()[0]).run(jobs)[0], {"kept": 6})

    def test_reuse_goes_by_text_and_history_and_prompt(self):
        ask = lambda i, text, history=None: {"id": i, "text": text, "history": history}
        save(self.home / "hundred/q.json", [ask("Q001", "how  many"), ask("Q002", "how many", "Before."), ask("Q003", "new")])
        mark, old = common.digest(prompts.system_prompt("star")), self.home / "runs-hundred-stopped-1/deepseek-v4.1-flash-1214/star"
        save(old / "Q050-1.json", {**self.ANSWER, "question_id": "Q050", "question": "how many", "system": mark})
        save(old / "Q051-1.json", {**self.ANSWER, "question_id": "Q051", "question": "new", "system": "another prompt"})
        full = len(SETUPS) * sum(common.RUNS.values())
        self.assertEqual(runner_file.reuse(), {"questions with some answers": 1, "questions with none": 2, "answers brought over": 1, "answers to ask": 3 * full - 1})
        self.assertEqual([p.name for p in (self.home / "runs-hundred").rglob("*.json")], ["Q001-1.json"])
        self.assertEqual(runner_file.wrong_text("hundred"), [])
        save(self.home / "hundred/q.json", [ask("Q001", "written again")])
        self.assertEqual(len(runner_file.wrong_text("hundred")), 1)

    def test_patient_waits_only_when_waiting_helps(self):
        for codes, waits in (([3, 3, 0], 2), ([4], 0), ([3, 1], 1)):
            left, slept = list(codes), []
            with unittest.mock.patch("subprocess.call", lambda c: left.pop(0)), unittest.mock.patch.object(runner_file.time, "sleep", slept.append), self.assertRaises(SystemExit) as end:
                quiet(runner_file.patient, types.SimpleNamespace(patient=30), ["--set", "hundred", "--models", "deepseek", "--patient", "30"])
            self.assertEqual((slept, end.exception.code), ([1800] * waits, codes[-1]))


class Judging(Base):
    """packets.py and tally.py are the files of every platform. They have to run with the places of this one, and the anchors are added around them."""

    def test_packets_anchors_and_tally(self):
        ask = lambda i, **more: {"id": i, "text": f"text {i}", "history": None, "kind": "number", "person": "boss", "origin": "new", "type": "t", "right_answer": "yes", **more}
        given = [ask("Q001"), ask("Q002", origin="unchanged from Part 6"), ask("Q003", rubric="words")]
        save(self.home / "hundred/questions.json", given)
        for m, runs in common.RUNS.items():
            for s in SETUPS:
                for q in given:
                    for n in range(1, runs + 1):
                        steps = [{"action": "search_ontology", "pages": [{"title": "a"}, {"title": "b"}]}, {"action": "open_entry", "pages": [{"title": "b"}]}] if s.endswith("_ontology") else []
                        save(self.home / f"runs-hundred/{m.split('/')[-1]}/{s}/{q['id']}-{n}.json", {"model": m, "setup": s, "question_id": q["id"], "question": q["text"], "history": None, "run": n, "action": "answer", "message": "Right." if s != "raw" else "Wrong.", "steps": steps, "tokens_in": 1, "tokens_out": 1, "cost_usd": 0, "seconds": 1})
        quiet(packets.main, ["--set", "hundred", "--judges", "2", "--second", "10"])
        anchor = lambda q, verdict, text: {"question_id": q, "path": "elsewhere", "model": "m", "setup": "s", "end": "answer", "message": text, "verdict": verdict, "why": "w"}
        save(self.home / "anchors-of-snowflake.json", [anchor("Q001", "good", "**Right.**"), anchor("Q002", "useless", "Right."), anchor("Q003", "good", "Right."), anchor("Q999", "good", "Right.")])
        mix = lambda: anchors.mix(self.home / "anchors-of-snowflake.json")
        size = lambda folder: {p.name: sum(len(q["answers"]) for q in load(p)) for p in (self.home / folder).glob("packet-*.json")}
        before = size("judge-100")
        self.assertIn("3 anchors", quiet(mix))
        with self.assertRaisesRegex(SystemExit, "already there"):
            mix()
        after = size("judge-100-a")
        self.assertEqual(size("judge-100"), before)        # judge B never sees an anchor
        self.assertEqual(sum(after.values()) - sum(before.values()), 3)
        self.assertEqual({n: k for n, k in after.items() if not n[7].isdigit()}, {n: k for n, k in before.items() if not n[7].isdigit()})
        verdict = lambda x: {"code": x["code"], "verdict": "good" if x["reply"] == "Right." else "misleading", "why": "w"}
        for p in (self.home / "judge-100-a").glob("packet-*.json"):
            text = p.read_text(encoding="utf-8")
            for word in ("elsewhere", "anchor", "**", "layer", "deepseek", "star"):
                self.assertNotIn(word, text)
            self.assertTrue((self.home / "judge-100-a" / p.name.replace("packet", "key")).exists())
            save(self.home / "judge-100-a-clean" / p.name.replace("packet", "verdicts"), [verdict(x) for q in load(p) for x in q["answers"]])
        with self.assertRaisesRegex(SystemExit, "not through yet"):
            anchors.carry()
        code, path = next((c, x) for m in (self.home / "judge-map-100").glob("*.json") if m.stem.isdigit() for c, x in load(m).items() if "/Q003-" in x and "/raw/" not in x)
        clean = self.home / "judge-100-a-clean"
        for p in clean.glob("verdicts-rubric-*.json"):        # one of the two judges of a rubric question says something else about one answer, the third one decides
            back = load(self.home / "judge-map-100" / f"{p.stem[9:]}.json")
            save(p, [{**v, "verdict": "fair"} if back[v["code"]] == path else v for v in load(p)])
        save(clean / "third-map.json", {code: path})
        save(clean / "verdicts-third.json", [{"code": code, "verdict": "useless", "why": "third"}])
        quiet(anchors.carry)
        outside = self.home.parent.parent / "anchors"        # where tally.py puts them on Snowflake
        quiet(tally.main, ["--set", "hundred"])
        self.assertFalse(outside.exists())
        with open(self.home / "results-100/results.csv", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), len(SETUPS) * 4 * 3)        # the anchors are judged and not counted
        self.assertEqual([r["verdict"] for r in rows if r["path"] == path], ["useless"])
        self.assertEqual({r["place_of_the_opened"] for r in rows if r["setup"] == "raw_ontology"}, {"2"})
        self.assertIn("The same on good or not good: 66.7 percent", quiet(anchors.count))
        self.assertIn("may NOT be compared", (self.home / "results-100/anchors.md").read_text(encoding="utf-8"))

    def test_the_anchors_of_snowflake_are_never_written_from_here(self):
        """tally.py saves them for all platforms when its home is HERE."""
        self.assertNotEqual(common.HERE, self.old["home"])
        self.assertEqual(tally.anchor_file(self.old["home"]), self.old["home"] / "anchors.json")

    def test_the_views_of_round_4_differ_in_one_sentence(self):
        sys.path[:0] = [str(common.OURS / "views"), str(common.OURS / "layer")]
        import make_view
        import yaml
        for view in make_view.VIEWS:
            plain, note = (yaml.safe_load(make_view.write(view, kind)) for kind in ("plain", "note"))
            said = [f for f in note["fields"] if make_view.note() in f["comment"]]
            self.assertEqual([f["name"] for f in said], ["coverage_year_month"])
            said[0]["comment"] = said[0]["comment"].removesuffix(" " + make_view.note())
            self.assertEqual(note, plain)
        self.assertNotIn(make_view.NOTE, make_view.SCHEMAS.values())
        self.assertNotIn(make_view.NOTE, common.VIEWS)

    def test_the_setups_are_those_that_tally_counts(self):
        named = {s for pair in tally.STEPS_3 + tally.BESIDE_3 for s in pair}
        self.assertEqual(named, set(SETUPS))
        self.assertEqual(set(tally.PIECES), set(SETUPS))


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

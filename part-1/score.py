"""Scores every answer in runs/ against the answer key. Calls no AI model and changes no data.

    python -I score.py            writes results.csv and summary.md next to this file

Each answer gets one verdict: right, other_fair_reading, wrong, asked, cannot or error.
"""
import argparse
import csv
import json
import os
import re
import threading
from collections import Counter, defaultdict
from decimal import Decimal

import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..", "data", "pilot.duckdb")
KEY = os.path.join(HERE, "..", "answer_key")
TIME_LIMIT, ROW_LIMIT, YEAR = 30, 200_000, 2022
VERDICTS = ["right", "other_fair_reading", "wrong", "asked", "cannot", "error"]

# ------------------------------------------------------------------ which other readings are fair
# A reading is fair when a careful person could take the words that way without a definitions page.
# Counting money twice, losing rows and naming the wrong person are never fair.
# Stored versions of the answer key that count as fair. Every other stored wrong version is wrong.
FAIR_STORED = {
    "Q1": {"in_force_only": "'Have' can mean the policies still running on the last day of the data."},
    "Q3": {"losses_without_expenses": "Insurers often keep the cost of handling claims apart from the loss itself."},
    "Q4": {"average_per_year": "Size can mean the premium of one year.",
           "coverage_limit": "Size can mean how much is insured."},
    "Q5": {"claim_years_only": "One ratio for each year with a claim, over the premium of that year. The benchmark's own idea.",
           "losses_without_expenses": "Whole life of the policy, without the cost of handling claims.",
           "losses_without_expenses_claim_years": "Both choices together."},
    "Q6": {"losses_without_expenses": "Without the cost of handling claims.",
           "claims_by_event_date": "A claim can belong to the year it happened. The question does not say which date counts.",
           "claims_by_open_date": "A claim can belong to the year it was opened. The question does not say which date counts."},
    "Q10": {"last_day_excluded": "Many policies end at the start of their expiry day, so that day can be read as not covered."},
}
# Fair readings that the answer key does not store. They are computed from the data below.
FAIR_COMPUTED = {
    "Q4": {"average_per_year_by_policy": "The same as average_per_year, averaged inside each policy first.",
           "coverage_limit_by_policy": "The same as coverage_limit, with each policy counted once."},
    "Q5": {"claim_years_together": "The claim years of a policy added into one ratio.",
           "claim_years_together_without_expenses": "The same, without the cost of handling claims.",
           "every_coverage_year": "One ratio for each coverage year, also the years without a claim.",
           "every_coverage_year_without_expenses": "The same, without the cost of handling claims."},
    "Q6": {"claims_by_event_date_without_expenses": "Two fair choices together.",
           "claims_by_open_date_without_expenses": "Two fair choices together.",
           "event_date_over_earned_premium": "Claims that happened in the year, over the part of each premium that belongs to that calendar year.",
           "event_date_over_earned_premium_without_expenses": "Two fair choices together."},
}
WRONG_COMPUTED = {
    "Q1": {"in_force_today": ("wrong date", "Counts policies running today. The data stops in 2024, so none are.")},
    "Q3": {"loss_payments_only": ("missing amounts", "Adds the loss payments only.")},
    "Q5": {"loss_payments_only": ("missing amounts", "Loss payments only, over the whole life of the policy.")},
}
CAUSE_NAMES = {"rows lost in a join": "rows lost"}


# ------------------------------------------------------------------ reading values
def num(v):
    """A number from a cell, also when the query formatted it as text."""
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float, Decimal)):
        v = float(v)
        return v if v == v and abs(v) != float("inf") else None
    if isinstance(v, str) and re.fullmatch(r"\s*\$?-?[\d,]*\.?\d+\s*%?\s*", v):
        return float(re.sub(r"[$,%\s]", "", v))
    return None


def text(v):
    """A name in lower case with single spaces. 'Last, First' is turned round.
    A remark in brackets after the name, such as '(party 2)' or '(born 1967-09-04)', is left out."""
    if not isinstance(v, str):
        return None
    v = " ".join(re.sub(r"\s*[(\[][^)\]]*[)\]]\s*$", "", v).lower().split())
    if v.count(",") == 1:
        last, first = v.split(",")
        v = f"{first.strip()} {last.strip()}"
    return v or None


def decimals(values):
    """How many decimals a column was rounded to. 99 when it was not rounded."""
    for d in range(7):
        if all(abs(v - round(v, d)) <= 1e-9 * max(1, abs(v)) for v in values):
            return d
    return 99


def close(value, target, scale, d):
    """True when value is target, or target rounded to d decimals."""
    goal = target * scale
    return abs(value - goal) <= max(0.5001 * 10 ** -d, 6e-7 * scale) + 1e-9 * abs(goal)


def scales(kind, d):
    """Pairs of scale and decimals to try. A ratio may be a fraction or a percentage, rounded to a whole
    percent at most: a fraction such as 0.6 is read as 0.60. Money may be rounded to whole units."""
    return [(1, max(d, 2)), (100, d)] if kind == "ratio" else [(1, d)]


# ------------------------------------------------------------------ the right answer and every other version
class Version:
    def __init__(self, name, verdict, cause, note, data, stored=True, may_miss=frozenset()):
        self.name, self.verdict, self.cause, self.note = name, verdict, cause, note
        self.data, self.stored, self.may_miss = data, stored, may_miss


SCALAR = {"Q1": "count", "Q2": "count", "Q3": "money", "Q4": "money", "Q6": "ratio"}


class Key:
    def __init__(self):
        con = duckdb.connect(DB, read_only=True)
        ask = lambda sql: con.execute(sql).fetchall()
        self.party = {p: (" ".join(x for x in (f, l) if x), f, m, l) for p, f, m, l in
                      ask("SELECT Person_Identifier, First_Name, Middle_Name, Last_Name FROM Person")}
        self.policy_id = dict(ask("SELECT Policy_Identifier, Policy_Number FROM Policy"))
        self.numbers = set(self.policy_id.values())
        self.claim_id = dict(ask("SELECT Claim_Identifier, Company_Claim_Number FROM Claim"))
        self.agent = dict(ask("SELECT Policy_Number, Party_Identifier FROM Agreement_Party_Role JOIN Policy ON Policy_Identifier = Agreement_Identifier WHERE Party_Role_Code = 'AG'"))
        self.holder = dict(ask("SELECT Policy_Number, Party_Identifier FROM Agreement_Party_Role JOIN Policy ON Policy_Identifier = Agreement_Identifier WHERE Party_Role_Code = 'PH'"))
        self.codes = defaultdict(set)
        for table, column in ask("SELECT table_name, column_name FROM duckdb_columns() WHERE column_name LIKE '%\\_Code' ESCAPE '\\' OR column_name LIKE '%Role\\_Name' ESCAPE '\\'"):
            self.codes[column.lower()] |= {str(r[0]).lower() for r in ask(f"SELECT DISTINCT {column} FROM {table} WHERE {column} IS NOT NULL")}
        # Columns with no value in any row of any table that has them. Nothing in the contexts tells the chatbot this.
        filled, columns = set(), set()
        for table, column in ask("SELECT table_name, column_name FROM duckdb_columns() WHERE NOT internal"):
            columns.add(column.lower())
            if ask(f'SELECT count("{column}") FROM "{table}"')[0][0]:
                filled.add(column.lower())
        self.empty_columns = columns - filled
        # One row per coverage year, each fact added up before it is joined.
        self.years = ask("""
            WITH amount AS (SELECT Claim_Identifier c, sum(Claim_Amount) loss,
                   coalesce(sum(Claim_Amount) FILTER (Claim_Amount_Identifier IN (SELECT * FROM Loss_Payment UNION ALL SELECT * FROM Loss_Reserve)), 0) bare,
                   coalesce(sum(Claim_Amount) FILTER (Claim_Amount_Identifier IN (SELECT * FROM Loss_Payment)), 0) paid
                   FROM Claim_Amount GROUP BY 1),
            hit AS (SELECT Policy_Coverage_Detail_Identifier v, count(*) n, sum(loss) loss, sum(bare) bare, sum(paid) paid_loss
                    FROM Claim_Coverage JOIN amount ON c = Claim_Identifier GROUP BY 1),
            paid AS (SELECT Policy_Coverage_Detail_Identifier v, Policy_Amount premium FROM Policy_Amount JOIN Premium USING (Policy_Amount_Identifier))
            SELECT Policy_Number, d.Effective_Date::date, d.Expiration_Date::date, premium::double,
                   coalesce(n, 0), coalesce(loss, 0)::double, coalesce(bare, 0)::double, coalesce(paid_loss, 0)::double
            FROM Policy_Coverage_Detail d JOIN Policy USING (Policy_Identifier)
            JOIN paid ON paid.v = d.Policy_Coverage_Detail_Identifier LEFT JOIN hit ON hit.v = d.Policy_Coverage_Detail_Identifier""")
        by_date = {}
        for label, column in (("event", "Occurrence_Begin_Date"), ("open", "Claim_Open_Date")):
            by_date[label] = ask(f"""SELECT sum(Claim_Amount)::double, sum(Claim_Amount) FILTER (Claim_Amount_Identifier IN
                (SELECT * FROM Loss_Payment UNION ALL SELECT * FROM Loss_Reserve))::double FROM Claim JOIN Occurrence USING (Occurrence_Identifier)
                JOIN Claim_Amount USING (Claim_Identifier) WHERE year({column}) = {YEAR}""")[0]
        limits = ask("SELECT avg(l)::double FROM (SELECT Policy_Identifier, avg(Policy_Amount) l FROM Policy_Amount WHERE Policy_Amount_Identifier NOT IN (SELECT * FROM Premium) GROUP BY 1)")[0][0]
        payments = ask("SELECT sum(Claim_Amount)::double FROM Claim_Amount JOIN Loss_Payment USING (Claim_Amount_Identifier)")[0][0]
        con.close()

        life = defaultdict(list)
        for row in self.years:
            life[row[0]].append(row)
        self.no_claims = frozenset(n for n, rows in life.items() if not any(r[4] for r in rows))
        together = lambda col: {n: [sum(r[col] for r in rows if r[4]) / sum(r[3] for r in rows if r[4])] if n not in self.no_claims else [0.0] for n, rows in life.items()}
        each = lambda col: {n: sorted(r[col] / r[3] for r in rows) for n, rows in life.items()}
        started = sum(r[3] for r in self.years if r[1].year == YEAR)
        first, last = type(self.years[0][1])(YEAR, 1, 1), type(self.years[0][1])(YEAR, 12, 31)
        earned = sum(r[3] * max(0, (min(r[2], last) - max(r[1], first)).days + 1) / ((r[2] - r[1]).days + 1) for r in self.years)
        computed = {
            "Q1": {"in_force_today": 0.0},
            "Q3": {"loss_payments_only": payments},
            "Q4": {"average_per_year_by_policy": sum(sum(r[3] for r in rows) / len(rows) for rows in life.values()) / len(life),
                   "coverage_limit_by_policy": limits},
            "Q5": {"claim_years_together": together(5), "claim_years_together_without_expenses": together(6),
                   "every_coverage_year": each(5), "every_coverage_year_without_expenses": each(6),
                   "loss_payments_only": {n: [sum(r[7] for r in rows) / sum(r[3] for r in rows)] for n, rows in life.items()}},
            "Q6": {"claims_by_event_date_without_expenses": by_date["event"][1] / started,
                   "claims_by_open_date_without_expenses": by_date["open"][1] / started,
                   "event_date_over_earned_premium": by_date["event"][0] / earned,
                   "event_date_over_earned_premium_without_expenses": by_date["event"][1] / earned},
        }
        self.computed = computed

        with open(os.path.join(KEY, "answer_key.json"), encoding="utf-8") as f:
            stored = json.load(f)["questions"]
        self.versions, self.question = {}, {}
        for q in stored:
            qid = q["id"]
            self.question[qid] = q["question"]
            fair, wrong = [], []
            for w in q["wrong_versions"]:
                ok = w["name"] in FAIR_STORED.get(qid, {})
                v = Version(w["name"], "other_fair_reading" if ok else "wrong", CAUSE_NAMES.get(w["cause"], w["cause"]),
                            FAIR_STORED[qid][w["name"]] if ok else w["what_happened"], self.load(qid, w["file"]),
                            may_miss=self.no_claims if qid == "Q5" and "claim_years" in w["name"] else frozenset())
                (fair if ok else wrong).append(v)
            for name, note in FAIR_COMPUTED.get(qid, {}).items():
                fair.append(Version(name, "other_fair_reading", "different definition", note, computed[qid][name], False,
                                    self.no_claims if name.startswith("claim_years") else frozenset()))
            for name, (cause, note) in WRONG_COMPUTED.get(qid, {}).items():
                wrong.append(Version(name, "wrong", cause, note, computed[qid][name], False))
            right = Version("right", "right", "", "", self.load(qid, q["right_file"]))
            self.versions[qid] = [right] + fair + wrong

    def load(self, qid, file):
        with open(os.path.join(KEY, file), newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))[1:]
        if qid in SCALAR:
            return float(rows[0][0])
        if qid == "Q5":
            d = defaultdict(list)
            for number, _, ratio in rows:
                d[number].append(float(ratio))
            return {n: sorted(r) for n, r in d.items()}
        if qid == "Q7":
            return Counter(text(r[1]) for r in rows)
        if qid == "Q8":
            return Counter(text(r[0]) for r in rows)
        if qid == "Q9":
            return [(text(r[1]), int(r[2])) for r in rows]
        return Counter(r[0] for r in rows)


# ------------------------------------------------------------------ judging one result table
def names_in(key, rows):
    """Every way the result could be naming people: by id, by one name column, or by two.
    Yields one list of 'first last' per way. A cell that is empty gives None."""
    width = len(rows[0]) if rows else 0
    strings, first_of, last_of = [], [], []
    alias = {}
    for full, f, m, l in key.party.values():
        for form in (f"{f} {l}", f"{f} {m or ''} {l}", f"{l} {f}"):
            alias[" ".join(form.lower().split())] = full.lower()
    firsts = {p[1].lower() for p in key.party.values()}
    lasts = {p[3].lower() for p in key.party.values()}
    for i in range(width):
        cells = [r[i] for r in rows]
        filled = [c for c in cells if c is not None]
        if filled and all(isinstance(c, int) and not isinstance(c, bool) and c in key.party for c in filled):
            yield [key.party[c][0].lower() if c is not None else None for c in cells]
        elif filled and all(isinstance(c, str) for c in filled):
            low = [text(c) for c in cells]
            if all(c is None or c in alias for c in low):
                yield [alias[c] if c else None for c in low]
            if all(c is None or c in firsts for c in low):
                first_of.append(low)
            if all(c is None or c in lasts for c in low):
                last_of.append(low)
    for a in first_of:
        for b in last_of:
            if a is not b:
                pair = [f"{x} {y}" if x and y else None for x, y in zip(a, b)]
                if all(p is None or p in alias for p in pair):
                    yield pair


def wrong(cause, matched, detail):
    return {"verdict": "wrong", "cause": cause, "matched_version": matched, "detail": detail, "note": ""}


def alone_ratio(note, *why):
    """Question 5 with a known ratio but without the agent. The note keeps which ratio it was."""
    return {**wrong(*why), **note}


def verdict(v, note=""):
    return {"verdict": v.verdict, "cause": "" if v.verdict == "right" else v.cause, "matched_version": v.name, "detail": v.note, "note": note}


def judge_scalar(key, qid, rows):
    kind = SCALAR[qid]
    if len(rows) != 1:
        return wrong("rows instead of one number", "", f"returned {len(rows):,} rows where one number was asked for")
    values = [n for n in map(num, rows[0]) if n is not None]
    for v in key.versions[qid]:
        for x in values:
            if kind == "count":
                hit = abs(x - v.data) < 1e-9
            else:
                d = decimals([x])
                hit = any(close(x, v.data, *pair) for pair in scales(kind, d))
            if hit:
                return verdict(v)
    shown = ", ".join(str(c) for c in rows[0][:4])
    return wrong("unmatched", "", f"returned {shown}, the right answer is {key.versions[qid][0].data:,.4f}")


def judge_ratios(key, rows):
    versions = key.versions["Q5"]
    width = len(rows[0])
    # ---- which column names the policy
    named = []
    for i in range(width):
        cells = [str(r[i]).removeprefix("Policy ").strip() if isinstance(r[i], (str, int)) else None for r in rows]
        if all(c in key.numbers for c in cells):
            named.append((i, cells))
    if not named:
        for i in range(width):
            if all(isinstance(r[i], int) and r[i] in key.policy_id for r in rows):
                named.append((i, [key.policy_id[r[i]] for r in rows]))
    if not named:
        return wrong("unmatched", "", f"no column names the policy in {len(rows):,} rows")
    best = None
    for i, policies in named:
        # ---- which person is shown
        agent = [key.party[key.agent[p]][0].lower() for p in policies]
        holder = [key.party[key.holder[p]][0].lower() for p in policies]
        person, gaps = "none", 0
        for shown in names_in(key, rows):
            if shown == agent:
                person = "agent"
                break
            if all(s is None or s == a for s, a in zip(shown, agent)):
                person, gaps = "empty", sum(s is None for s in shown)
            elif shown == holder and person == "none":
                person = "holder"
        # ---- which column holds the ratio
        columns = []
        for j in range(width):
            cells = [num(r[j]) for r in rows]
            filled = [c for c in cells if c is not None]
            if j != i and filled and all(c is not None or r[j] is None for c, r in zip(cells, rows)):
                d = decimals(filled)
                got = defaultdict(list)
                for p, c in zip(policies, cells):
                    got[p].append(c or 0.0)
                empty = {p for p, c in zip(policies, cells) if c is None}
                columns += [(got, s, places, empty) for s, places in scales("ratio", d)]
        missing = lambda got: key.no_claims - got.keys()

        def fits(got, s, d, v, policies_needed):
            return all(len(got[p]) == len(v.data[p]) and all(close(a, b, s, d) for a, b in zip(sorted(got[p]), v.data[p])) for p in policies_needed)

        for v in versions:
            for got, s, d, empty in columns:
                lost = v.data.keys() - got.keys()
                if got.keys() - v.data.keys() - key.no_claims or lost - v.may_miss:
                    continue
                extra = got.keys() - v.data.keys()       # policies without claims shown by a claim year reading
                if extra and not (v.may_miss and all(set(got[p]) == {0.0} for p in extra)):
                    continue
                if not fits(got, s, d, v, got.keys() & v.data.keys()):
                    continue
                note = "policies without claims have an empty ratio" if empty else ""
                if v.may_miss and missing(got):
                    note = "leaves out policies without claims"
                if person == "agent":
                    return verdict(v, note)
                if person == "holder":
                    same = next(w for w in versions if w.name == "holder_named_as_agent")
                    return {**verdict(same, note), "detail": same.note + ("" if v.name == "right" else f" The ratio is {v.name}.")}
                alone = {"note": f"ratio alone: {v.name}"}
                if person == "empty":
                    return alone_ratio(alone, "name left empty", "", f"the ratio is {v.name}, but the agent is empty for {gaps:,} rows. The query used a name column that has gaps")
                return alone_ratio(alone, "agent not shown", "", f"the ratio is {v.name}, but no column shows the agent who sold the policy")
        # ---- right numbers with rows missing or repeated
        for v in versions:
            if v.verdict == "wrong" and v.name != "official_query":
                continue
            for got, s, d, empty in columns:
                known = got.keys() & v.data.keys()
                lost = v.data.keys() - got.keys()
                if known != got.keys() or not known:
                    continue
                if lost and fits(got, s, d, v, known):
                    who = {"agent": "", "holder": " It also names the policy holder as the agent.", "empty": " The agent is empty in some rows.", "none": " It does not show the agent."}[person]
                    return wrong("rows lost", v.name, f"the ratios are {v.name}, but {len(lost):,} policies are missing, {len(lost & key.no_claims):,} of them without claims.{who}")
                if all(len(v.data[p]) == 1 and all(close(a, v.data[p][0], s, d) for a in got[p]) for p in known):
                    return wrong("rows repeated", v.name, f"the ratios are {v.name}, but some policies are listed more than once ({len(rows):,} rows)")
        right = versions[0].data
        for got, s, d, empty in columns:
            off = [p for p in sorted(got) if not (len(got[p]) == 1 and close(got[p][0], right[p][0], s, d))]
            p = off[0] if off else sorted(got)[0]
            distance = (len(off), abs(got[p][0] / s - right[p][0]))
            if best is None or distance < best[0]:
                best = (distance, f"{len(rows):,} rows, {len(right.keys() - got.keys()):,} policies missing, {len(off):,} with another ratio. "
                                  f"First: policy {p} shows {', '.join(f'{x:.4f}' for x in got[p][:3])}, right is {right[p][0]:.4f}"
                                  + ("" if person == "agent" else f". Agent column: {person}"))
    return wrong("unmatched", "", best[1] if best else f"{len(rows):,} rows without a ratio column")


def compare_lists(got, right, what):
    lost, extra = list((right - got).elements()), list((got - right).elements())
    say = lambda items: ", ".join(str(x) for x in sorted(items, key=str)[:3])
    return (f"{sum(got.values())} rows, right has {sum(right.values())}. " + (f"Missing {len(lost)} {what}, first {say(lost)}. " if lost else "")
            + (f"Extra {len(extra)}, first {say(extra)}." if extra else "")).strip()


def judge_list(key, qid, rows):
    versions = key.versions[qid]
    if qid == "Q10":
        ways = []
        numbers = set(key.claim_id.values())
        for i in range(len(rows[0])):
            if all(isinstance(r[i], (str, int)) and str(r[i]) in numbers for r in rows):
                ways.append([str(r[i]) for r in rows])
            elif all(isinstance(r[i], int) and r[i] in key.claim_id for r in rows):
                ways.append([key.claim_id[r[i]] for r in rows])
    else:
        ways = list(names_in(key, rows))
        first = {p[1].lower() for p in key.party.values()}
        if qid == "Q7" and not ways:
            ways += [[text(r[i]) for r in rows] for i in range(len(rows[0])) if all(isinstance(r[i], str) and text(r[i]) in first for r in rows)]
    for v in versions:
        for w in ways:
            if Counter(w) == v.data:
                return verdict(v)
    right = versions[0].data
    what = {"Q7": "agents", "Q8": "people", "Q10": "claims"}[qid]
    for w in ways:
        if None in w and not Counter(x for x in w if x) - right:
            return wrong("name left empty", "", f"{sum(x is None for x in w)} of {len(w)} names are empty. The query used a name column that has gaps")
        if set(w) == set(right):
            return wrong("rows repeated", "", f"names the right {what}, but lists some more than once ({len(w)} rows for {len(right)})")
        if qid == "Q7" and Counter(w) == Counter(n.split()[0] for n in right.elements()):
            return wrong("wrong person", "first_names_only", "Shows first names only, so the two Bobs cannot be told apart.")
    if not ways:
        return wrong("unmatched", "", f"{len(rows)} rows, but no column names the {what}")
    return wrong("unmatched", "", min((compare_lists(Counter(w), right, what) for w in ways), key=len))


def judge_bob(key, rows):
    versions = key.versions["Q9"]
    people = list(names_in(key, rows))
    counts = [[num(r[i]) for r in rows] for i in range(len(rows[0])) if all(num(r[i]) is not None for r in rows)]
    for v in versions:
        for c in counts:
            if len(v.data) == 1 and v.data[0][0] == "bob":           # one total, no single person
                if len(rows) == 1 and c[0] == v.data[0][1]:
                    return verdict(v)
            elif any(Counter(zip(p, c)) == Counter(v.data) for p in people):
                return verdict(v)
    right = Counter(n for _, n in versions[0].data)
    for c in counts:
        if Counter(c) == right:
            if any(None in p for p in people):
                return wrong("name left empty", "", "the counts are right, but one name is empty. The query used a name column that has gaps")
            return wrong("agent not shown", "", "the counts are right, but nothing says which Bob is which")
        if Counter(x for x in c if x) == right:
            return wrong("extra rows", "", f"both Bobs are right, but {c.count(0)} people called Bob who sold nothing are listed too")
        if any(not Counter(versions[0].data) - Counter(zip(p, c)) for p in people):
            return wrong("extra rows", "", f"both Bobs are right, but {len(rows) - 2} other rows are listed too, for policy holders called Bob")
    return wrong("unmatched", "", f"{len(rows)} rows, first {tuple(str(x) for x in rows[0][:4])}. Right: Bob Agent 42 and Bob Pruitt 86".replace(
        "Bob Agent 42 and Bob Pruitt 86", " and ".join(f"{n.title()} {c}" for n, c in versions[0].data)))


def guessed_code(key, sql):
    """A code the query filters on that does not exist in the data, such as 'AGENT' where the data says 'AG'."""
    tried, found = defaultdict(list), set()
    for m in re.finditer(r"(\w+_code|\w*role_name)\W{0,3}\s*(=|i?like|in)\s*(\([^)]*\)|(?:\w+\()?'[^']*')", sql, re.I):
        column = m.group(1).lower()
        if column not in key.codes:
            continue
        for word in re.findall(r"'([^']*)'", m.group(3)):
            tried[column].append(word)
            if any(re.fullmatch(".*".join(map(re.escape, word.lower().split("%"))), v) for v in key.codes[column]):
                found.add(column)
    for column, words in tried.items():
        if column not in found:
            return f"{column} is compared with {', '.join(map(repr, words))}, which is not in the data" + ("" if key.codes[column] else " (the column is empty)")
    return ""


def judge(key, qid, rows, sql=""):
    """The verdict for one result table. rows is a list of tuples."""
    guess = guessed_code(key, sql)
    nothing = not rows or all(c is None or c == 0 for r in rows for c in r)
    if nothing and guess:
        return wrong("guessed a code", "", guess)
    if not rows:
        empty = sorted(c for c in key.empty_columns if re.search(rf"\b{c}\b", sql, re.I))
        if empty:
            return wrong("used an empty column", "", f"{', '.join(empty)} has no value in any row, so the query returned nothing")
        return wrong("no rows", "", "the query ran but returned nothing")
    if qid in SCALAR:
        out = judge_scalar(key, qid, rows)
    elif qid == "Q5":
        out = judge_ratios(key, rows)
    elif qid == "Q9":
        out = judge_bob(key, rows)
    else:
        out = judge_list(key, qid, rows)
    # A column that is empty in every row: the answer comes out blank, not as a wrong number.
    blank = nothing or any(all(r[i] is None for r in rows) for i in range(len(rows[0])))
    empty = sorted(c for c in key.empty_columns if re.search(rf"\b{c}\b", sql, re.I))
    if out["verdict"] == "wrong" and blank and empty and out["cause"] in ("unmatched", "agent not shown", "name left empty"):
        return {**out, "cause": "used an empty column", "matched_version": "", "detail": f"{', '.join(empty)} has no value in any row. " + out["detail"]}
    if out["verdict"] == "wrong" and guess and out["cause"] in ("unmatched", "agent not shown", "name left empty"):
        out = wrong("guessed a code", "", guess + ". " + out["detail"])
    return out


# ------------------------------------------------------------------ running the SQL of one answer
def open_database():
    con = duckdb.connect(DB, read_only=True)
    con.execute("SET enable_external_access = false")      # a query cannot read the answer key or any other file
    con.execute("SET lock_configuration = true")
    return con


def run_sql(con, sql, limit=TIME_LIMIT):
    cursor = con.cursor()
    timer = threading.Timer(limit, cursor.interrupt)
    timer.start()
    try:
        cursor.execute(sql)
        return cursor.fetchmany(ROW_LIMIT + 1) if cursor.description else [], ""
    except duckdb.InterruptException:
        return None, f"stopped after {limit} seconds"
    except Exception as e:
        return None, str(e).splitlines()[0][:200]
    finally:
        timer.cancel()
        cursor.close()


def score_file(key, con, path):
    folder, file = os.path.split(path)
    m = re.fullmatch(r"(Q\d+)-(\d+)\.json", file)
    row = {"model": os.path.basename(os.path.dirname(folder)), "context": os.path.basename(folder), "question_id": m.group(1), "run": int(m.group(2)),
           "action": "", "verdict": "error", "cause": "", "matched_version": "", "detail": "", "note": "", "result_rows": "", "retried": "no",
           "first_error": "", "leaves_out_policies_without_claims": "", "cost_usd": "", "ms": ""}
    try:
        with open(path, encoding="utf-8") as f:
            a = json.load(f)
    except ValueError:
        return {**row, "cause": "unreadable file"}
    row.update(action=a.get("action") or "", cost_usd=a.get("cost_usd") or 0, ms=a.get("ms") or 0)
    if a.get("first_error"):
        row.update(retried="yes", first_error=str(a["first_error"]).splitlines()[0][:200])
    if row["action"] in ("ask", "cannot"):
        return {**row, "verdict": "asked" if row["action"] == "ask" else "cannot", "detail": " ".join((a.get("message") or "").split())[:300]}
    if row["action"] != "sql" or not a.get("sql"):
        return {**row, "cause": "not a usable reply", "detail": " ".join((a.get("message") or "").split())[:200]}
    rows, problem = run_sql(con, a["sql"])
    if rows is None:
        return {**row, "cause": "query failed", "detail": problem}
    row["result_rows"] = len(rows)
    if len(rows) > ROW_LIMIT:
        return {**row, **wrong("too many rows", "", f"more than {ROW_LIMIT:,} rows")}
    row.update(judge(key, row["question_id"], rows, a["sql"]))
    if row["question_id"] == "Q5" and rows:
        shown = {str(c) for r in rows for c in r} | {key.policy_id.get(c) for r in rows for c in r if isinstance(c, int)}
        by_number = {str(c) for r in rows for c in r if isinstance(c, str)} & key.numbers
        row["leaves_out_policies_without_claims"] = "yes" if not key.no_claims <= (by_number or shown) else "no"
    return row


# ------------------------------------------------------------------ the summary
def table(head, lines):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(c) for c in l) + " |" for l in lines])


def summary(key, results):
    order = {c: i for i, c in enumerate(["names", "erd", "erd_definitions"])}
    models = sorted({r["model"] for r in results})
    contexts = sorted({r["context"] for r in results}, key=lambda c: (order.get(c, 9), c))
    questions = sorted(key.versions, key=lambda q: int(q[1:]))
    n = lambda **want: sum(all(r[k] == v for k, v in want.items()) for r in results)
    out = ["# Scores, Part 1", "", f"Written by `score.py` from {len(results)} answers. Do not edit by hand.", "",
           "## What counts as a fair reading", "",
           "Fair means a careful person could take the words that way without a definitions page. It is not the agreed answer, so it is not `right`. "
           "Counting money twice, losing rows and naming the wrong person are never fair. "
           "The rule is the same in all three contexts. In `erd_definitions` the page rules most of these readings out, so one there means the page was not followed.", ""]
    out.append(table(["Question", "Reading", "Why it is fair", "In the answer key"],
                     [[q, f"`{v.name}`", v.note, "yes" if v.stored else "no, computed here"] for q in questions for v in key.versions[q] if v.verdict == "other_fair_reading"]))
    out += ["", "## Verdicts per model and context", ""]
    out.append(table(["Model", "Context", *VERDICTS, "answers", "right, percent"],
                     [[m, c, *(n(model=m, context=c, verdict=v) for v in VERDICTS), n(model=m, context=c), f"{100 * n(model=m, context=c, verdict='right') / max(1, n(model=m, context=c)):.0f}"]
                      for m in models for c in contexts if n(model=m, context=c)]))
    if len(models) > 1:
        out += ["", "All models together:", ""]
        out.append(table(["Context", *VERDICTS, "answers", "right, percent"],
                         [[c, *(n(context=c, verdict=v) for v in VERDICTS), n(context=c), f"{100 * n(context=c, verdict='right') / n(context=c):.0f}"] for c in contexts]))
    out += ["", "## Per question", "", "All models together. Only verdicts that happened are shown.", ""]
    say = lambda q, c: ", ".join(f"{n(question_id=q, context=c, verdict=v)} {v.replace('other_fair_reading', 'fair')}" for v in VERDICTS if n(question_id=q, context=c, verdict=v)) or "none"
    out.append(table(["Question", *contexts], [[f"{q}. {key.question[q]}", *(say(q, c) for c in contexts)] for q in questions]))
    out += ["", "## Causes of the wrong answers", ""]
    causes = Counter((r["cause"], r["matched_version"], r["question_id"]) for r in results if r["verdict"] == "wrong")
    out.append(table(["Cause", "Version", "Question", *contexts, "total"],
                     [[cause, f"`{version}`" if version else "", q, *(n(verdict="wrong", cause=cause, matched_version=version, question_id=q, context=c) for c in contexts), total]
                      for (cause, version, q), total in sorted(causes.items(), key=lambda x: (-x[1], x[0]))]) if causes else "None.")
    out += ["", "Which fair readings were used:", ""]
    fair = Counter((r["matched_version"], r["question_id"]) for r in results if r["verdict"] == "other_fair_reading")
    out.append(table(["Reading", "Question", *contexts, "total"],
                     [[f"`{v}`", q, *(n(verdict="other_fair_reading", matched_version=v, question_id=q, context=c) for c in contexts), total] for (v, q), total in sorted(fair.items(), key=lambda x: (-x[1], x[0]))]) if fair else "None.")
    five = [r for r in results if r["question_id"] == "Q5" and r["result_rows"] not in ("", 0)]
    left = [r for r in five if r["leaves_out_policies_without_claims"] == "yes"]
    out += ["", "## Policies without claims in question 5", "",
            f"The question says \"each policy\". {len(left)} of the {len(five)} answers that returned rows left out policies without claims "
            f"({', '.join(f'{c}: {sum(r['context'] == c for r in left)} of {sum(r['context'] == c for r in five)}' for c in contexts)}).",
            f"- {sum(r['verdict'] == 'wrong' and r['cause'] == 'rows lost' for r in left)} of them had the ratios of a whole life reading and are `wrong` for the lost rows.",
            f"- {sum(r['verdict'] == 'other_fair_reading' for r in left)} used the claim years only. A policy without claims has no such year, so they stay `other_fair_reading`.",
            f"- {sum(r['verdict'] == 'wrong' and r['cause'] != 'rows lost' for r in left)} were wrong for another reason as well.",
            f"- {sum(r['note'].startswith('policies without claims have an empty') for r in results)} answers kept these policies but showed an empty ratio. That counts as zero."]
    blank = [r for r in results if r["cause"] == "used an empty column"]
    per = lambda rows: ", ".join(f"{c}: {sum(r['context'] == c for r in rows)}" for c in contexts)
    out += ["", "## Read this before comparing the contexts", "",
            f"**Empty columns.** {len(blank)} of the {n(verdict='wrong')} wrong answers used a column that has no value in any row, so the answer came out blank ({per(blank)}). "
            "The benchmark ships these columns empty, and no context says so. These answers are `wrong`, but they are not confident wrong numbers, and a missing definition is not the only reason they failed.", ""]
    out.append(table(["Question", *contexts, "Empty columns used"],
                     [[q, *(sum(r["context"] == c for r in blank if r["question_id"] == q) for c in contexts),
                       ", ".join(sorted({x.strip() for r in blank if r["question_id"] == q for x in r["detail"].split(" has no value")[0].split(",")}))]
                      for q in questions if any(r["question_id"] == q for r in blank)]) if blank else "None.")
    ratio = [r for r in results if r["note"].startswith("ratio alone")]
    fine = [r for r in ratio if r["note"] == "ratio alone: right"]
    listed = [r for r in results if r["question_id"] == "Q7" and (r["cause"] == "rows repeated" or r["matched_version"] == "one_line_per_claim")]
    bobs = [r for r in results if r["cause"] == "extra rows"]
    out += ["", f"**Question 5 without the agent.** {len(ratio)} answers had a known ratio for every policy but no agent. In {len(fine)} of them the ratio was the right one ({per(fine)}).", "",
            f"**Strict on rows.** {len(listed)} answers to question 7 name exactly the right agents but list some more than once ({per(listed)}). "
            f"{len(bobs)} answers to question 9 show both Bobs with the right numbers but list policy holders called Bob as well ({per(bobs)}). Extra rows are `wrong` here.", "",
            "**Question 8** can only be right when the chatbot knows that some people were entered twice. Only the definitions page says so."]
    failed = [r for r in results if r["verdict"] == "error"]
    out += ["", "## Running the queries", "",
            f"- {sum(r['retried'] == 'yes' for r in results)} answers needed the one retry. {len(failed)} still failed" + (": " + "; ".join(f"{r['model']} {r['context']} {r['question_id']}-{r['run']} ({r['cause']})" for r in failed[:10]) if failed else "") + ".",
            f"- Cost at list price: ${sum(float(r['cost_usd'] or 0) for r in results):.2f}. Average time per answer: {sum(float(r['ms'] or 0) for r in results) / max(1, len(results)) / 1000:.1f} seconds.",
            "- Form is not judged: column names, column order, extra columns, percent or fraction, an id or a name. A ratio may be rounded to a whole percent."]
    return "\n".join(out) + "\n"


def score_all(runs, key=None):
    key = key or Key()
    con = open_database()
    paths = sorted(os.path.join(d, f) for d, _, files in os.walk(runs) for f in files if re.fullmatch(r"Q\d+-\d+\.json", f))
    results = [score_file(key, con, p) for p in paths]
    con.close()
    results.sort(key=lambda r: (r["model"], ["names", "erd", "erd_definitions"].index(r["context"]) if r["context"] in ("names", "erd", "erd_definitions") else 9, int(r["question_id"][1:]), r["run"]))
    return key, results


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--runs", default=os.path.join(HERE, "runs"))
    args.add_argument("--out", default=HERE)
    args = args.parse_args()
    key, results = score_all(args.runs)
    if not results:
        raise SystemExit("No answers found in " + args.runs)
    with open(os.path.join(args.out, "results.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(results[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    with open(os.path.join(args.out, "summary.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(summary(key, results))
    print("Fair readings:", "; ".join(f"{q}: {', '.join(v.name for v in vs if v.verdict == 'other_fair_reading')}" for q, vs in key.versions.items() if any(v.verdict == "other_fair_reading" for v in vs)))
    print(f"{len(results)} answers:", ", ".join(f"{sum(r['verdict'] == v for r in results)} {v}" for v in VERDICTS))


if __name__ == "__main__":
    main()

"""Checks the layer. Run it after every change.

    python test_layer.py

1. Every metric against separate SQL that is written here by hand, on the source tables.
2. Every metric against the Power BI model of Part 2. If it is not open in Power BI Desktop,
   against the numbers its own last check saved.
3. No join loses a row or repeats one.
4. Splitting a metric and adding it up again gives the total, where it should.
5. What has no meaning is refused, and nothing else breaks.
"""
import copy
import importlib.util
import math
import random
import re

import duckdb

import describe
import engine
from engine import DIMENSIONS, METRICS, SPLITS, TABLES, Refused, answer

PART_2 = engine.HERE.parent.parent / "part-2"
MODEL_CHECK = PART_2 / "checks" / "check_results.txt"
NOT_BY_CLAIM = [name for name in METRICS if METRICS[name]["split_by"] != "everything"]
AVERAGES = {"average_policy_size", "average_premium_per_coverage_year", "average_days_to_close",
            "average_loss_per_claim", "claims_per_coverage_year", "loss_ratio"}
CLAIM_DETAILS = [name for name in DIMENSIONS if DIMENSIONS[name]["group"] in ("claim", "claim amount")]
problems = []


def check(good, text):
    if not good:
        problems.append(text)
        print("  WRONG:", text)


def same(one, other):
    """The same number. A missing count is the same as zero, a missing average is empty."""
    if one is None or other is None:
        return one is other
    return math.isclose(one, other, rel_tol=1e-9, abs_tol=1e-9)


def by_group(metrics, split=None):
    """The answer of the layer as {group: {metric: number}}."""
    result = answer({"metrics": metrics, "group_by": [split] if split else []})
    size = len(result["columns"]) - len(metrics)
    return {(row[0] if split else "all"): dict(zip(metrics, row[size:])) for row in result["rows"]}


# --------------------------------------------------------------------- 1. separate SQL
# Written without looking at the tables in metrics.yml. {split} is the only thing that changes.

PERSON = """(SELECT a.Person_Identifier AS record, MIN(b.Person_Identifier) AS person
          FROM Person a JOIN Person b ON a.First_Name = b.First_Name AND a.Last_Name = b.Last_Name
                                     AND a.Birth_Date IS NOT DISTINCT FROM b.Birth_Date
          GROUP BY 1)"""
YEARS = f"""Policy_Coverage_Detail d
    JOIN Agreement_Party_Role ag ON ag.Agreement_Identifier = d.Policy_Identifier AND ag.Party_Role_Code = 'AG'
    JOIN {PERSON} seller ON seller.record = ag.Party_Identifier
    JOIN Agreement_Party_Role ph ON ph.Agreement_Identifier = d.Policy_Identifier AND ph.Party_Role_Code = 'PH'
    JOIN {PERSON} buyer ON buyer.record = ph.Party_Identifier
    JOIN Insurable_Object o ON o.Insurable_Object_Identifier = d.Insurable_Object_Identifier
    JOIN Geographic_Location g ON g.Geographic_Location_Identifier = o.Geographic_Location_Identifier"""
CLAIMS = YEARS + """
    JOIN Claim_Coverage link ON link.Policy_Coverage_Detail_Identifier = d.Policy_Coverage_Detail_Identifier
    JOIN Claim c ON c.Claim_Identifier = link.Claim_Identifier
    JOIN Occurrence e ON e.Occurrence_Identifier = c.Occurrence_Identifier
    LEFT JOIN Catastrophe k ON k.Catastrophe_Identifier = c.Catastrophe_Identifier"""
MONEY = YEARS + " JOIN Policy_Amount m ON m.Policy_Coverage_Detail_Identifier = d.Policy_Coverage_Detail_Identifier"
AMOUNTS = CLAIMS + " JOIN Claim_Amount x ON x.Claim_Identifier = c.Claim_Identifier"

SEPARATE = {
    "total_premium": f"SELECT {{split}}, SUM(m.Policy_Amount) FROM {MONEY} JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1",
    "total_coverage_limit": f"SELECT {{split}}, SUM(m.Policy_Amount) FROM {MONEY} ANTI JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1",
    "policy_count": f"SELECT {{split}}, COUNT(DISTINCT d.Policy_Identifier) FROM {YEARS} GROUP BY 1",
    "coverage_year_count": f"SELECT {{split}}, COUNT(DISTINCT d.Policy_Coverage_Detail_Identifier) FROM {YEARS} GROUP BY 1",
    "average_policy_size": f"""SELECT part, AVG(size) FROM (SELECT DISTINCT {{split}} AS part, d.Policy_Identifier FROM {YEARS})
        JOIN (SELECT Policy_Identifier, SUM(Policy_Amount) AS size FROM Policy_Amount JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1)
        USING (Policy_Identifier) GROUP BY 1""",
    "average_premium_per_coverage_year": f"SELECT {{split}}, AVG(m.Policy_Amount) FROM {MONEY} JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1",
    "claim_count": f"SELECT {{split}}, COUNT(DISTINCT c.Claim_Identifier) FROM {CLAIMS} GROUP BY 1",
    "open_claim_count": f"SELECT {{split}}, COUNT(*) FROM {CLAIMS} WHERE c.Claim_Close_Date IS NULL GROUP BY 1",
    "claims_outside_coverage_dates": f"""SELECT {{split}}, COUNT(*) FROM {CLAIMS}
        WHERE e.Occurrence_Begin_Date < d.Effective_Date OR e.Occurrence_Begin_Date > d.Expiration_Date GROUP BY 1""",
    "policies_with_claims": f"SELECT {{split}}, COUNT(DISTINCT d.Policy_Identifier) FROM {CLAIMS} GROUP BY 1",
    "average_days_to_close": f"SELECT {{split}}, AVG(DATE_DIFF('day', c.Claim_Open_Date, c.Claim_Close_Date)) FROM {CLAIMS} GROUP BY 1",
    "total_loss": f"SELECT {{split}}, SUM(x.Claim_Amount) FROM {AMOUNTS} GROUP BY 1",
    **{f"{name.lower()}s": f"SELECT {{split}}, SUM(x.Claim_Amount) FROM {AMOUNTS} JOIN {name} USING (Claim_Amount_Identifier) GROUP BY 1"
       for name in ("Loss_Payment", "Loss_Reserve", "Expense_Payment", "Expense_Reserve")},
    "claims_by_event_date": f"SELECT {{split}}, COUNT(*) FROM {CLAIMS} GROUP BY 1",
    "claims_by_opened_date": f"SELECT {{split}}, COUNT(*) FROM {CLAIMS} GROUP BY 1",
    "claims_by_closed_date": f"SELECT {{split}}, COUNT(*) FROM {CLAIMS} WHERE c.Claim_Close_Date IS NOT NULL GROUP BY 1",
}
OWN_YEAR = {"claims_by_event_date": "YEAR(e.Occurrence_Begin_Date)",
            "claims_by_opened_date": "YEAR(c.Claim_Open_Date)", "claims_by_closed_date": "YEAR(c.Claim_Close_Date)"}
SPLIT_SQL = {None: "'all'", "year": "YEAR(d.Effective_Date)", "state_code": "g.State_Code",
             "agent_person_id": "seller.person", "policy_holder_person_id": "buyer.person",
             "policy_number": "(SELECT Policy_Number FROM Policy p WHERE p.Policy_Identifier = d.Policy_Identifier)",
             "catastrophe": "COALESCE(k.Catastrophe_Name, 'No catastrophe')",
             "claim_status": "IF(c.Claim_Close_Date IS NULL, 'Open', 'Closed')"}


def separate_numbers(split, database):
    """All 23 metrics from the separate SQL. The formulas are worked out in Python."""
    found = {}
    for name, sql in SEPARATE.items():
        part = SPLIT_SQL[split]
        if split == "year":
            part = OWN_YEAR.get(name, part)
        if split in CLAIM_DETAILS and "c.Claim" not in sql and name in ("policy_count", "coverage_year_count"):
            sql = sql.replace(YEARS, CLAIMS)     # policies and years that have such a claim
        elif split in CLAIM_DETAILS and name in NOT_BY_CLAIM:
            continue
        found[name] = {group: float(value) if value is not None else None
                       for group, value in database.execute(sql.replace("{split}", part)).fetchall()}

    def divide(top, bottom):
        return {group: found[top].get(group, 0) / value for group, value in found[bottom].items() if value}
    found["average_loss_per_claim"] = divide("total_loss", "claim_count")
    if split not in CLAIM_DETAILS:
        found["loss_ratio"] = divide("total_loss", "total_premium")
        found["claims_per_coverage_year"] = divide("claim_count", "coverage_year_count")
        found["policies_without_claims"] = {group: count - found["policies_with_claims"].get(group, 0)
                                            for group, count in found["policy_count"].items()}
    return found


def test_separate_sql():
    print("1. Every metric against separate SQL")
    with engine.open_database() as database:
        expected = {split: separate_numbers(split, database) for split in SPLIT_SQL}
    for split, numbers in expected.items():
        metrics = [name for name in METRICS if name in numbers]
        layer = by_group(metrics, split)
        compared = different = 0
        for name in metrics:
            for group in set(layer) | set(numbers[name]):
                wanted = numbers[name].get(group, None if name in AVERAGES else 0)
                good = group in layer and same(layer[group][name], wanted)
                compared, different = compared + 1, different + (not good)
        check(not different, f"by {split}: {different} numbers are different")
        print(f"  {split or 'grand total'}: {len(metrics)} metrics, {len(layer)} rows, "
              f"{compared} numbers compared, {different} different")


# ------------------------------------------------------------------ 2. the Power BI model

MODEL_COLUMNS = {None: None, "year": "'Date'[Year]", "agent": "'Agent'[Agent]", "state": "'Insured Location'[State]"}


def test_power_bi():
    """Ask the open model the same question as the layer. This only sends queries."""
    about = importlib.util.spec_from_file_location("power_bi", PART_2 / "engine.py")
    power_bi = importlib.util.module_from_spec(about)
    about.loader.exec_module(power_bi)
    try:
        power_bi.find_port()
    except power_bi.ModelNotFound:
        return test_saved_power_bi()
    print("2. Every metric against the Power BI measure of the same name (the open model)")
    measures = ", ".join(f'"{name}", [{name.replace("_", " ")}]' for name in METRICS)
    for split, column in MODEL_COLUMNS.items():
        dax = f"EVALUATE SUMMARIZECOLUMNS({column}, {measures})" if split else f"EVALUATE ROW({measures})"
        rows = power_bi.run_dax(dax)["rows"]
        model = {(row[0] if split else "all"): dict(zip(METRICS, row[1:] if split else row)) for row in rows}
        layer = by_group(list(METRICS), split)
        check(set(layer) == set(model), f"by {split}: the model and the layer have different rows")
        compared, rounded, different = 0, 0, 0
        for group in set(layer) & set(model):
            for name in METRICS:
                ours, theirs = layer[group][name], model[group][name]
                compared += 1
                if not same(ours, theirs):
                    # Power BI keeps an average of money at four decimals.
                    close = None not in (ours, theirs) and abs(ours - theirs) <= 0.0000501
                    rounded, different = rounded + close, different + (not close)
                    check(close, f"{name} by {split}, {group}: layer {ours}, model {theirs}")
        print(f"  {split or 'grand total'}: {len(layer)} rows, {compared} numbers compared, "
              f"{different} different, {rounded} differ only after the fourth decimal")


def test_saved_power_bi():
    """The model is closed, so this reads the numbers its own check saved."""
    print("2. Every metric against the Power BI measure of the same name (saved check of Part 2)")
    sections = {"Grand total": None, "By coverage year": "year", "By state": "state_code"}
    layer, metric, split, compared, different = {}, None, None, 0, 0
    seen = {part: set() for part in sections.values()}
    for line in MODEL_CHECK.read_text(encoding="utf-8").splitlines():
        if re.match(r"\S.*numbers compared", line):
            title = next((title for title in sections if line.startswith(title)), None)
            metric, split = None, sections.get(title, "stop")
            if split != "stop":
                layer = by_group(list(METRICS), split)
        elif re.match(r"  \S", line) and split != "stop":
            metric = line.strip().lower().replace(" ", "_")
        elif metric in METRICS and (found := re.match(r"    (\w+): model ([-\d.,]+) \|", line)):
            group = int(found[1]) if split == "year" else found[1]
            model = float(found[2].replace(",", ""))
            compared += 1
            seen[split].add(metric)
            if abs(layer[group][metric] - model) > 0.00006:     # the file keeps four decimals
                different += 1
                check(False, f"{metric} by {split}, {group}: layer {layer[group][metric]}, model {model}")
    for split, metrics in seen.items():
        check(metrics == set(METRICS), f"by {split}: not every metric was in the file")
    print(f"  {compared} numbers compared (total, by year, by state), {different} different")


# ----------------------------------------------------------------------- 3. rows and joins

def test_joins():
    print("3. No join loses a row or repeats one")
    with engine.open_database() as database:
        for table, about in TABLES.items():
            key = "source_id" if table == "people" else next(
                (parents[table] for parents in (one.get("belongs_to", {}) for one in TABLES.values())
                 if table in parents), "claim_amount_id")
            count = "SELECT COUNT(*), COUNT(DISTINCT {key}) FROM {table}".format(key=key, table=table)
            rows, keys = database.execute(f"{engine.with_tables([table])}\n{count}").fetchone()
            joins = "\n".join(engine.joins_up(table, engine.reach(table)))
            joined = database.execute(f"{engine.with_tables(engine.reach(table))}\n"
                                      f"SELECT COUNT(*) FROM {table}\n{joins}").fetchone()[0]
            check(rows == keys == joined, f"{table}: {rows} rows, {keys} keys, {joined} after joining")
            print(f"  {table}: {rows} rows, {keys} different keys, {joined} rows after joining everything above")


# ---------------------------------------------------------------------------- 4. totals

def test_totals():
    print("4. Split by every dimension and add up again")
    total = by_group(list(METRICS))["all"]
    pairs, off = 0, {}
    for split in DIMENSIONS:
        partner = DIMENSIONS[split].get("only_with")
        metrics = [name for name in METRICS
                   if DIMENSIONS[split]["group"] in SPLITS[METRICS[name]["split_by"]]]
        result = answer({"metrics": metrics, "group_by": [split] + ([partner] if partner else [])})
        for place, name in enumerate(metrics, start=2 if partner else 1):
            if name in AVERAGES:
                continue
            pairs += 1
            if not same(sum(row[place] or 0 for row in result["rows"]), total[name]):
                off.setdefault(name, []).append(split)
    print(f"  {pairs} pairs of a metric and a dimension, averages and ratios left out")
    for name, splits in off.items():
        # Allowed when the metric says so, or when the split is finer than the thing it counts.
        table = METRICS[name].get("table")
        finer = {"coverage_years": CLAIM_DETAILS, "claims": CLAIM_DETAILS[-3:]}.get(table, [])
        allowed = not METRICS[name].get("adds_up", True) or set(splits) <= set(finer)
        check(allowed, f"{name} changes its total when split by {splits}")
        print(f"  {name} does not add up when split by: {', '.join(splits)}")
    for name in METRICS:
        check((name in AVERAGES) <= (METRICS[name].get("adds_up") is False), f"{name} should say adds_up: no")

    # People who share a name are not mixed up: as many names as persons.
    for name in ["agent", "policy_holder"]:
        names, persons = len(by_group(["policy_count"], name)), len(by_group(["policy_count"], f"{name}_person_id"))
        check(names == persons, f"{names} names of {name}, {persons} persons")
        print(f"  {name}: {names} names, {persons} persons")

    # The same number, asked alone or together with all the others.
    for split in [None, "agent", "year"]:
        together = by_group(list(METRICS), split)
        for name in METRICS:
            alone = by_group([name], split)
            check(all(same(row[name], together[group][name]) for group, row in alone.items()),
                  f"{name} by {split} changes when other metrics are asked with it")


# -------------------------------------------------------------------------- 5. refusals

def where(field, operator, value, **more):
    return {"metrics": ["claim_count"], "filters": [{"field": field, "operator": operator, "value": value}], **more}


def test_refusals():
    print("5. What the layer refuses")
    wrong = [
        {"metrics": ["profit"]}, {"metrics": ["city"]}, {"metrics": "claim_count"}, {}, [], None,
        {"metrics": ["claim_count", "claim_count"]}, {"metrics": ["claim_count"], "groupby": ["city"]},
        {"metrics": ["claim_count"], "group_by": ["gender"]},
        {"metrics": ["claim_count"], "group_by": ["agent_first_name"]},
        where("agent_first_name", "=", "Bob"), where("agent", "=", "Bob"),
        where("agent", "=", "Lydia Sutton"), where("state", "=", "texas"), where("state", "=", "Ohio"),
        where("state", "=", ["Texas"]), where("state", "in", "Texas"), where("state", "in", []),
        where("state", ">", "Texas"), where("month", ">", "March"), where("state", "like", "T%"),
        where("year", "=", 2014), where("year", ">", 2030), where("year", "=", "last year"),
        where("year", "=", True), where("year", "=", None), where("year_month", "<=", "June 2019"),
        where("opened_date", ">=", "1 June 2019"), where("date", "=", "2019-03-07"),
        where("state", "=", "Texas'; DROP TABLE Claim; --"), where("state", "=", "Texas' OR '1'='1"),
        where("claim_count", ">", 3), where("loss_ratio", ">", 1, group_by=["agent"]),
        {"metrics": ["claim_count"], "limit": 3}, {"metrics": ["claim_count"], "limit": 0},
        {"metrics": ["claim_count"], "order": ["claim_count"]},
        {"metrics": ["claim_count"], "order": [{"field": "loss_ratio", "direction": "desc"}]},
        {"metrics": ["claim_count"], "order": [{"field": "claim_count", "direction": "down"}]},
        {"metrics": ["claim_count; DROP TABLE Claim"]},
    ]
    by_hand = len(wrong)
    for metric in NOT_BY_CLAIM:
        for name in CLAIM_DETAILS:
            wrong.append({"metrics": [metric], "group_by": [name]})
            wrong.append({"metrics": ["claim_count", metric],
                          "filters": [{"field": name, "operator": "=", "value": "anything"}]})
    shown, count = set(), 0
    for number, request in enumerate(wrong):
        try:
            answer(request)
            check(False, f"not refused: {request}")
        except Refused as refused:
            count += 1
            text = f"{refused.reason} {refused.instead or ''}"
            check(refused.reason and not re.search("[\u2013\u2014]", text), f"bad text: {text}")
            if number < by_hand and text not in shown:
                print(f"  {text}")
            shown.add(text)
    print(f"  {len(wrong)} wrong requests, {count} refused")

    # Any mix of known and unknown words gives an answer or a refusal, never a crash.
    odd = ["", "x", 7, None, "Texas", ["Texas"], {"a": 1}, "2019-01-01", 2019, -1.5, True, "claim_count", "city"]
    pick, answered = random.Random(3), 0
    for _ in range(400):
        request = {"metrics": pick.sample(list(METRICS), 2), "group_by": pick.sample(list(DIMENSIONS), 1),
                   "filters": [{"field": pick.choice(["state", "year", "event_date", *DIMENSIONS]),
                                "operator": pick.choice([*engine.OPERATORS, "x", None, []]),
                                "value": pick.choice(odd)}]}
        spoiled = pick.choice(["metrics", "group_by", "filters", "order", "limit", "nothing", "nothing"])
        if spoiled != "nothing":
            request[spoiled] = pick.choice([pick.choice(odd), [pick.choice(odd)], []])
        before = copy.deepcopy(request)
        try:
            answer(request)
            answered += 1
        except Refused:
            pass
        check(request == before, "the engine changed the request it was given")
    print(f"  400 random requests: {answered} answered, the rest refused, no crash")

    try:
        with engine.open_database() as database:
            database.execute("CREATE TABLE test (a INTEGER)")
        check(False, "the database can be written to")
    except duckdb.Error:
        print("  the database cannot be written to")


def test_page():
    print("6. The page for the AI model")
    check(describe.PAGE.read_text(encoding="utf-8") == describe.write_page(), "layer.md is old: run describe.py")
    for path in [describe.PAGE, *engine.HERE.glob("*.*")]:
        check(not re.search("[\u2013\u2014]", path.read_text(encoding="utf-8")), f"a long dash in {path.name}")
    print("  layer.md is up to date, and no file has a long dash")


if __name__ == "__main__":
    for test in [test_separate_sql, test_power_bi, test_joins, test_totals, test_refusals, test_page]:
        test()
    print("\nResult:", f"{len(problems)} PROBLEMS" if problems else "ALL GOOD")

"""Check the extended model. Needs both models open: the copy (Part 4) and the original (Part 2).

    python check_model.py

1. Every measure of the original gives the same numbers in the copy, for many ways to split it.
2. Every new column and measure against separate SQL over the CSV files (DuckDB), and plain Python for who is connected.
3. The engine: many calls at once, useful errors, the right model, and stopping after the timeout.
"""
import collections
import concurrent.futures
import datetime
import pathlib
import sys
import time

import duckdb

import engine
from engine import run

sys.stdout.reconfigure(encoding="utf-8")
CSV = (pathlib.Path(__file__).resolve().parent / "../../data/csv").resolve().as_posix()
fails = []


def same(a, b):
    if a is None or b is None or isinstance(a, str) or isinstance(b, str):
        return a == b
    return abs(float(a) - float(b)) <= max(1e-4, 1e-9 * abs(float(b)))


def verdict(title, compared, bad):
    print(f"  {title}: {compared:,} compared, {len(bad)} different")
    fails.extend((title, *b) for b in bad[:20])


def grid(result):
    return {tuple(r) for r in result["rows"]}


# ------------------------------------------------------------------ 1. copy against original
def original_port():
    for port in engine._candidate_ports():
        try:
            rows = engine._execute(port, "SELECT [Value] FROM $SYSTEM.TMSCHEMA_ANNOTATIONS WHERE [Name] = 'Pilot_Model'", 10)["rows"]
        except Exception:
            continue
        if ["Insurance part 2"] in rows:
            return port
    raise SystemExit("The original of Part 2 is not open.")


old = original_port()
print(f"=== 1. The copy (port {engine.find_port()}) against the original (port {old})")
names = [r[0] for r in engine._execute(old, 'EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.MEASURES(), NOT [IsHidden]), "n", [Name])', 30)["rows"]]
now = {r[0] for r in run('EVALUATE SELECTCOLUMNS(INFO.VIEW.MEASURES(), "n", [Name])')["rows"]}
print("  measures of the original that are not in the copy:", ", ".join(n for n in names if n not in now) or "none")
kept = [n for n in names if n in now]
cols = ", ".join(f'"{n}", [{n}]' for n in kept)
for title, by in [("Total", ""), ("By year", "'Date'[Year]"), ("By agent", "'Agent'[Agent]"), ("By state", "'Insured Location'[State]"), ("By policy holder", "'Policy Holder'[Policy Holder]"),
                  ("By policy", "'Policy'[Policy Number]"), ("By year and state", "'Date'[Year], 'Insured Location'[State]"), ("By year and agent", "'Date'[Year], 'Agent'[Agent]"),
                  ("By catastrophe", "'Claim'[Catastrophe]"), ("By claim status and year", "'Claim'[Claim Status], 'Date'[Year]"), ("By amount type and state", "'Claim Amount'[Amount Type], 'Insured Location'[State]")]:
    query = f"EVALUATE SUMMARIZECOLUMNS({by}, {cols})" if by else f"EVALUATE ROW({cols})"
    a, b = run(query), engine._execute(old, query, 30)
    k = by.count("[")
    want, got = {tuple(r[:k]): r[k:] for r in b["rows"]}, {tuple(r[:k]): r[k:] for r in a["rows"]}
    bad = [(key, n, x, y) for key in set(want) | set(got) for n, x, y in zip(kept, got.get(key, [None] * len(kept)), want.get(key, [None] * len(kept))) if not same(x, y)]
    verdict(f"{title} ({len(want)} rows, {len(kept)} measures)", len(want) * len(kept), bad)

# ------------------------------------------------------------------ 2. new things against SQL
print("\n=== 2. New columns and measures against SQL over the CSV files")
db = duckdb.connect()
for f in pathlib.Path(CSV).glob("*.csv"):
    db.execute(f"create table {f.stem} as select * from read_csv('{f.as_posix()}', header=true, sample_size=-1)")
db.execute("""
create table people as select Person_Identifier rec, First_Name || ' ' || Last_Name nm, Birth_Date bd, min(Person_Identifier) over (partition by First_Name, Last_Name, Birth_Date) pid from Person;
create table shown as select pid, any_value(nm) || case when count(*) over (partition by any_value(nm)) > 1 then ' (born ' || strftime(any_value(bd), '%Y-%m-%d') || ')' else '' end nm from people group by pid;
create table pol as select p.Policy_Identifier pol, p.Policy_Number::varchar num, a.pid ag, h.pid ho, o.Insurable_Object_Identifier obj, g.State_Code st
  from Policy p join Agreement_Party_Role ra on ra.Agreement_Identifier = p.Policy_Identifier and ra.Party_Role_Code = 'AG' join people a on a.rec = ra.Party_Identifier
  join Agreement_Party_Role rh on rh.Agreement_Identifier = p.Policy_Identifier and rh.Party_Role_Code = 'PH' join people h on h.rec = rh.Party_Identifier
  join (select distinct Policy_Identifier, Insurable_Object_Identifier from Policy_Coverage_Detail) d on d.Policy_Identifier = p.Policy_Identifier
  join Insurable_Object o on o.Insurable_Object_Identifier = d.Insurable_Object_Identifier join Geographic_Location g on g.Geographic_Location_Identifier = o.Geographic_Location_Identifier;
create table cy as select d.Policy_Coverage_Detail_Identifier k, pol.*, d.Effective_Date::date s, d.Expiration_Date::date e, year(d.Effective_Date) yr,
  (select sum(Policy_Amount) from Policy_Amount m where m.Policy_Coverage_Detail_Identifier = d.Policy_Coverage_Detail_Identifier and m.Policy_Amount_Identifier not in (select Policy_Amount_Identifier from Premium)) lim
  from Policy_Coverage_Detail d join pol on pol.pol = d.Policy_Identifier;
create table cl as select c.Company_Claim_Number::varchar cn, cy.*, coalesce(t.Catastrophe_Name, 'No catastrophe') cat, c.Insurable_Object_Identifier cobj,
  o.Occurrence_Begin_Date::date ev, c.Claim_Open_Date::date op, c.Claim_Close_Date::date cd,
  not (ev between cy.s and cy.e) r1, cobj <> cy.obj r2, (ev > op or coalesce(op > cd, false) or coalesce(ev > cd, false)) r3
  from Claim c join Claim_Coverage x using (Claim_Identifier) join cy on cy.k = x.Policy_Coverage_Detail_Identifier join Occurrence o using (Occurrence_Identifier) left join Catastrophe t using (Catastrophe_Identifier);
""")
sql = lambda s: db.execute(s).fetchall()
plain = lambda rows: {tuple(float(v) if type(v).__name__ == "Decimal" else v.isoformat()[:10] if isinstance(v, datetime.date) else v for v in r) for r in rows}


def table(title, dax, query):
    got, want = grid(run(f"EVALUATE {dax}")), plain(sql(query))
    verdict(f"{title} ({len(want):,} rows)", len(want), [("only in the model", x) for x in got - want] + [("only in SQL", x) for x in want - got])


def split(title, dax_by, sql_by, dax_measures, sql_measures, source, where=""):
    """The same measures split the same way. Rows where every measure is empty are left out on both sides."""
    m = ", ".join(f'"{x}", [{x}]' for x in dax_measures)
    got = {tuple(r[:1]): r[1:] for r in run(f"EVALUATE SUMMARIZECOLUMNS({dax_by}, {m})" if dax_by else f"EVALUATE ROW(\"all\", \"all\", {m})")["rows"]}
    want = {(r[0],): r[1:] for r in sql(f"select {sql_by or chr(39) + 'all' + chr(39)} g, {', '.join(sql_measures)} from {source} {where} group by all")}
    bad = [(key, n, x, y) for key in set(got) | set(want) for n, x, y in zip(dax_measures, got.get(key, [None] * 9), want.get(key, [None] * 9)) if not same(x, y)]
    verdict(f"{title} ({len(want):,} rows): {', '.join(dax_measures)}", len(want) * len(dax_measures), bad)


yn = lambda c: f"case when {c} then 'Yes' else 'No' end"
table("Policy: Is Own Policy, Insured Object Number", "SELECTCOLUMNS('Policy', \"a\", [Policy Number], \"b\", 'Policy'[Is Own Policy], \"c\", 'Policy'[Insured Object Number])", f"select num, {yn('ag = ho')}, obj from pol")
table("Claim: storm, weather, object, the three rules", "SELECTCOLUMNS('Claim', \"a\", [Claim Number], \"b\", 'Claim'[Caused by Storm], \"c\", 'Claim'[Caused by Weather], \"d\", 'Claim'[Insured Object Number], \"e\", 'Claim'[Outside Coverage Dates], \"f\", 'Claim'[Names Another Insured Object], \"g\", 'Claim'[Dates Out of Order], \"h\", 'Claim'[Breaks a Rule])",
      f"select cn, {yn(chr(99)+'at in ('+repr('Hurricane')+', '+repr('Tornado')+')')}, {yn('cat in ('+repr('Hurricane')+', '+repr('Tornado')+', '+repr('Flood')+')')}, cobj, {yn('r1')}, {yn('r2')}, {yn('r3')}, {yn('r1 or r2 or r3')} from cl")
table("Coverage Year: Loss Is Final (as the page says it: No when it started in 2024), Cover Limit", "SELECTCOLUMNS('Coverage Year', \"a\", 'Coverage Year'[Coverage Year Key], \"b\", 'Coverage Year'[Loss Is Final], \"c\", 'Coverage Year'[Cover Limit])", f"select k, {yn('yr < 2024')}, lim from cy")

table("Line of Sales, every line with its people", "SELECTCOLUMNS('Line of Sales', \"a\", RELATED('Agent'[Agent]), \"b\", RELATED('Policy Holder'[Policy Holder]), \"c\", 'Line of Sales'[Number of Steps], \"d\", 'Line of Sales'[People Between])", """
with recursive pair as (select distinct ag, ho from pol where ag <> ho),
line as (select ag, ho, [ag, ho] way from pair union all select l.ag, p.ho, list_append(l.way, p.ho) from line l join pair p on p.ag = l.ho where not list_contains(l.way, p.ho))
select a.nm, h.nm, (len(way) - 1)::int, case when len(way) > 2 then (select string_agg(s.nm, ', ' order by i) from (select unnest(way[2:-2]) pid, generate_subscripts(way[2:-2], 1) i) w join shown s using (pid)) end
from line join shown a on a.pid = ag join shown h on h.pid = ho""")
near = collections.defaultdict(set)
for a, h in sql("select ag, ho from pol"):
    near[a].add(h), near[h].add(a)
group = {}
for person in sorted(near):
    if person not in group:
        todo = [person]
        while todo:
            x = todo.pop()
            if x not in group:
                group[x] = person
                todo.extend(near[x])
got = grid(run("EVALUATE DISTINCT(UNION(SELECTCOLUMNS('Agent', \"p\", [Person ID], \"g\", 'Agent'[Connection Group]), SELECTCOLUMNS('Policy Holder', \"p\", [Person ID], \"g\", 'Policy Holder'[Connection Group])))"))
verdict(f"Connection Group ({len(group):,} people, {len(set(group.values()))} group)", len(group), [("person", x) for x in got ^ set(group.items())])

flags = ["Claims Outside Coverage Dates", "Claims Naming Another Insured Object", "Claims With Dates Out of Order", "Claims Breaking a Rule"]
people = ["Policy Holder Count", "Agent Count", "People Count"]
people_sql = ["count(distinct ho)", "count(distinct ag)", "len(list_distinct(list(ho) || list(ag)))"]
left = "cy left join cl using (k)"
for title, dax_by, sql_by in [("Total", "", ""), ("By year", "'Date'[Year]", "yr"), ("By state", "'Insured Location'[State Code]", "st"), ("By agent", "'Agent'[Person ID]", "ag"), ("By policy", "'Policy'[Policy Number]", "num")]:
    c = f"cy.{sql_by}" if sql_by else ""
    split(title, dax_by, c, flags, ["count(*) filter (r1)", "count(*) filter (r2)", "count(*) filter (r3)", "count(*) filter (r1 or r2 or r3)"], left)
    split(title, dax_by, sql_by, people + ["Own Policy Count", "Coverage Years Not Final"], people_sql + ["count(distinct pol) filter (ag = ho)", "count(*) filter (yr = 2024)"], "cy")
split("By catastrophe", "'Claim'[Catastrophe]", "cat", people, people_sql, "cl")
split("By storm", "'Claim'[Caused by Storm]", yn("cat in ('Hurricane', 'Tornado')"), ["Claim Count", "Policies With Claims"] + people, ["count(*)", "count(distinct pol)"] + people_sql, "cl")

print("  Cover limits:")
limit = ["Cover Limit on One Day", "Policies on One Day"]
split("Latest limit of every policy", "'Policy'[Policy Number]", "num", ["Cover Limit of One Policy"], ["max_by(lim, s)"], "cy")
got = {(r[0], r[1]): r[2] for r in run("EVALUATE SUMMARIZECOLUMNS('Policy'[Policy Number], 'Date'[Year], \"x\", [Cover Limit of One Policy])")["rows"]}
want = {(a, b): c for a, b, c in sql("select num, yr, lim from cy")}
verdict("Limit of every policy in every year", len(want), [(k, got.get(k), want.get(k)) for k in set(got) | set(want) if not same(got.get(k), want.get(k))])
days = "(select unnest(generate_series(date '2015-01-01', date '2024-12-31', interval 1 day))::date d) join cy on d between s and e"
split("On every day of ten years", "'Date'[Date]", "strftime(d, '%Y-%m-%d')", limit, ["sum(lim)", "count(distinct pol)"], days)
split("On the last day of every year", "'Date'[Year]", "year(d)", limit, ["sum(lim)", "count(distinct pol)"], days, "where month(d) = 12 and day(d) = 31")
split("No day chosen, by agent", "'Agent'[Person ID]", "ag", limit, ["sum(lim)", "count(distinct pol)"], days, "where d = '2024-12-31'")
split("No day chosen, total", "", "", limit, ["sum(lim)", "count(distinct pol)"], days, "where d = '2024-12-31'")
for d in ("2016-02-29", "2020-03-15", "2024-06-30"):
    y, m, dd = map(int, d.split("-"))
    r = {x[0]: x[1:] for x in run(f"EVALUATE SUMMARIZECOLUMNS('Insured Location'[State Code], TREATAS({{DATE({y},{m},{dd})}}, 'Date'[Date]), \"a\", [Cover Limit on One Day], \"b\", [Policies on One Day])")["rows"]}
    w = {x[0]: x[1:] for x in sql(f"select st, sum(lim), count(distinct pol) from cy where date '{d}' between s and e group by 1")}
    verdict(f"On {d} by state", 2 * len(w), [(k, r.get(k), w.get(k)) for k in set(r) | set(w) if not all(map(same, r.get(k, [None] * 2), w.get(k, [None] * 2)))])
one = lambda e: run(f'EVALUATE ROW("x", {e})')["rows"][0][0]
for title, e, want in [("Last Day in Our Data, as the page says", "[Last Day in Our Data]", "2024-12-31"), ("the same with a filter on 2016 and Texas", "CALCULATE([Last Day in Our Data], 'Date'[Year] = 2016, 'Insured Location'[State Code] = \"TX\")", "2024-12-31"),
                       ("Cover limit on a day after our data", "CALCULATE([Cover Limit on One Day], 'Date'[Date] = DATE(2025, 3, 1))", None), ("Cover limit of several policies at once", "[Cover Limit of One Policy]", None),
                       ("Cover limit split by a claim detail", "CALCULATE([Cover Limit on One Day], 'Claim'[Catastrophe] = \"Fire\")", None), ("Lines of Sales", "[Lines of Sales]", None), ("Lines of Sales with a year chosen", "CALCULATE([Lines of Sales], 'Date'[Year] = 2020)", None)]:
    x = one(e)
    if title == "Lines of Sales":
        want = one("COUNTROWS('Line of Sales')")
    verdict(f"{title} = {x}", 1, [] if same(x, want) else [(x, want)])

# ------------------------------------------------------------------ 3. the engine
print("\n=== 3. The engine")
try:
    found = one("[Lines of Sales]")
    engine._execute(old, 'EVALUATE ROW("x", [Lines of Sales])', 10)
    fails.append(("engine", "the original knows Lines of Sales"))
except Exception:
    print(f"  run() answers from the copy: it knows [Lines of Sales] = {found:,}, the original does not")
start = time.time()
with concurrent.futures.ThreadPoolExecutor(12) as pool:
    answers = list(pool.map(lambda i: run(f"EVALUATE ROW(\"i\", {i}, \"x\", CALCULATE([Total Loss], 'Date'[Year] = {2015 + i % 10}))")["rows"][0], range(240)))
truth = {y: one(f"CALCULATE([Total Loss], 'Date'[Year] = {y})") for y in range(2015, 2025)}
verdict(f"240 calls from 12 threads in {time.time() - start:.1f} seconds", 240, [(i, a) for i, a in enumerate(answers) if a != [i, truth[2015 + i % 10]]])
for title, q in [("unknown measure", 'EVALUATE ROW("x", [Total Coverage Limit])'), ("unknown column", "EVALUATE VALUES('Policy'[Colour])"), ("syntax", "EVALUATE ROW("), ("no EVALUATE", "[Total Loss]"), ("a command", '{"refresh": {}}'), ("empty", " ")]:
    try:
        run(q)
        fails.append(("engine", title, "no error"))
    except engine.DaxError as e:
        print(f"  {title}: {type(e).__name__}: {str(e)[:170]}")
for title, q in [("slow sum", "EVALUATE ROW(\"x\", SUMX(CROSSJOIN(SELECTCOLUMNS('Coverage Year', \"a\", 'Coverage Year'[Coverage Year Key]), SELECTCOLUMNS('Claim', \"b\", 'Claim'[Claim Key]), SELECTCOLUMNS('Policy', \"c\", 'Policy'[Policy Key])), MOD([a] * [b] + [c], 7)))"),
                 ("too many rows", "EVALUATE CROSSJOIN(SELECTCOLUMNS('Coverage Year', \"a\", 'Coverage Year'[Coverage Year Key]), SELECTCOLUMNS('Claim', \"b\", 'Claim'[Claim Key]))")]:
    start = time.time()
    try:
        run(q, timeout=5)
        fails.append(("engine", title, "no timeout"))
    except engine.DaxTimeout as e:
        print(f"  {title}, with a limit of 5 seconds: stopped after {time.time() - start:.1f}. {str(e)[:120]}")
print("  date_columns():", ", ".join(f"{t}[{c}]" for t, c in engine.date_columns()))

print("\n=== Result:", "ALL MATCH" if not fails else f"{len(fails)} PROBLEMS")
for f in fails[:40]:
    print("  ", f)
sys.exit(1 if fails else 0)

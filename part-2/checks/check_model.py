"""Compare the live Insurance model with separate SQL over the source CSV files.

    python checks/check_model.py

Prints every number it compares for the totals and the years, and a pass or fail count for the rest.
"""
import os
import sys

import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import run_dax  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
CSV = os.path.abspath(os.path.join(HERE, "..", "..", "data", "csv")).replace("\\", "/")
db = duckdb.connect()
for f in os.listdir(CSV):
    if f.endswith(".csv"):
        path = f"{CSV}/{f}".replace("'", "''")
        db.execute(f"create view src_{f[:-4]} as select * from read_csv('{path}', header=true, sample_size=-1)")
sql = lambda s: db.execute(s).fetchall()

fails = []


def same(a, b):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= max(1e-4, 1e-9 * abs(float(b)))


# ---------------------------------------------------------------- the source, shaped in SQL
db.execute("""
create table person as
  select Person_Identifier rec, First_Name fn, Last_Name ln, Birth_Date bd,
         min(Person_Identifier) over (partition by First_Name, Last_Name, Birth_Date) pid
  from src_Person;
create table cy as
  with prem as (select Policy_Coverage_Detail_Identifier k, sum(Policy_Amount) prem from src_Policy_Amount
                where Policy_Amount_Identifier in (select Policy_Amount_Identifier from src_Premium) group by 1),
       lim as (select Policy_Coverage_Detail_Identifier k, sum(Policy_Amount) lim from src_Policy_Amount
                where Policy_Amount_Identifier not in (select Policy_Amount_Identifier from src_Premium) group by 1),
       role as (select Agreement_Identifier pol, Party_Role_Code code, pid from src_Agreement_Party_Role join person on rec = Party_Identifier)
  select d.Policy_Coverage_Detail_Identifier k, d.Policy_Identifier pol, p.Policy_Number::varchar pnum,
         d.Effective_Date s, d.Expiration_Date e, year(d.Effective_Date) yr, monthname(d.Effective_Date) mon,
         prem, lim, ag.pid agent, ph.pid holder, coalesce(g.State_Code, '?') st,
         sum(prem) over (partition by d.Policy_Identifier) whole,
         row_number() over (partition by d.Policy_Identifier order by d.Effective_Date) nth
  from src_Policy_Coverage_Detail d
  join src_Policy p using (Policy_Identifier)
  left join prem on prem.k = d.Policy_Coverage_Detail_Identifier
  left join lim on lim.k = d.Policy_Coverage_Detail_Identifier
  left join role ag on ag.pol = d.Policy_Identifier and ag.code = 'AG'
  left join role ph on ph.pol = d.Policy_Identifier and ph.code = 'PH'
  left join src_Insurable_Object o on o.Insurable_Object_Identifier = d.Insurable_Object_Identifier
  left join src_Geographic_Location g on g.Geographic_Location_Identifier = o.Geographic_Location_Identifier;
create table amt as
  select Claim_Identifier c, Claim_Amount a, t from src_Claim_Amount join (
    select Claim_Amount_Identifier i, 'Loss Payment' t from src_Loss_Payment
    union all select Claim_Amount_Identifier, 'Loss Reserve' from src_Loss_Reserve
    union all select Claim_Amount_Identifier, 'Expense Payment' from src_Expense_Payment
    union all select Claim_Amount_Identifier, 'Expense Reserve' from src_Expense_Reserve) on i = Claim_Amount_Identifier;
create table cl as
  select c.Claim_Identifier c, cy.*, coalesce(k.Catastrophe_Name, 'No catastrophe') cat,
         o.Occurrence_Begin_Date ev, c.Claim_Open_Date op, c.Claim_Close_Date cd,
         case when c.Claim_Close_Date is null then 'Open' else 'Closed' end status,
         case when o.Occurrence_Begin_Date between cy.s and cy.e then 'No' else 'Yes' end outs,
         (select sum(a) from amt where amt.c = c.Claim_Identifier) loss,
         (select sum(a) from amt where amt.c = c.Claim_Identifier and t = 'Loss Payment') lp,
         (select sum(a) from amt where amt.c = c.Claim_Identifier and t = 'Loss Reserve') lr,
         (select sum(a) from amt where amt.c = c.Claim_Identifier and t = 'Expense Payment') ep,
         (select sum(a) from amt where amt.c = c.Claim_Identifier and t = 'Expense Reserve') er
  from src_Claim c join src_Claim_Coverage x using (Claim_Identifier)
  join cy on cy.k = x.Policy_Coverage_Detail_Identifier
  left join src_Occurrence o using (Occurrence_Identifier)
  left join src_Catastrophe k using (Catastrophe_Identifier);
""")

CY = {  # measures that live on policies and coverage years
    "Total Premium": "sum(prem)", "Policy Count": "count(distinct pol)", "Coverage Year Count": "count(*)",
    "Average Policy Size": None, "Average Premium per Coverage Year": "sum(prem) / count(*)",
    "Total Coverage Limit": "sum(lim)"}
CL = {  # measures that live on claims
    "Claim Count": "count(*)", "Open Claim Count": "count(*) filter (cd is null)",
    "Claims Outside Coverage Dates": "count(*) filter (ev < s or ev > e)",
    "Policies With Claims": "count(distinct pol)", "Average Days to Close": "avg(cd - op)",
    "Total Loss": "sum(loss)", "Loss Payments": "sum(lp)", "Loss Reserves": "sum(lr)",
    "Expense Payments": "sum(ep)", "Expense Reserves": "sum(er)", "Average Loss per Claim": "sum(loss) / count(*)"}
NOZERO = {"Average Days to Close", "Average Loss per Claim"}
DERIVED = ["Policies Without Claims", "Claims per Coverage Year", "Loss Ratio"]
DATED = {"Claims by Event Date": "ev", "Claims by Opened Date": "op", "Claims by Closed Date": "cd"}
MEASURES = list(CY) + list(CL) + DERIVED + list(DATED)


def expected(col):
    """SQL answer for a split by a column of the coverage year, policy, person or place."""
    g = col or "'all'"
    out = {}
    names = [n for n, e in CY.items() if e]
    for row in sql(f"select {g} g, {', '.join(CY[n] for n in names)} from cy group by 1"):
        out[row[0]] = dict(zip(names, row[1:]))
    for key, v in sql(f"select g, avg(whole) from (select distinct {g} g, pol, whole from cy) group by 1"):
        out[key]["Average Policy Size"] = v
    claims = {r[0]: r[1:] for r in sql(f"select {g} g, {', '.join(CL.values())} from cl group by 1")}
    for key, o in out.items():
        got = dict(zip(CL, claims.get(key, [None] * len(CL))))
        for n in CL:
            o[n] = got[n] if n in NOZERO or got[n] is not None else 0
        o["Policies Without Claims"] = o["Policy Count"] - o["Policies With Claims"]
        o["Claims per Coverage Year"] = o["Claim Count"] / o["Coverage Year Count"]
        o["Loss Ratio"] = float(o["Total Loss"]) / float(o["Total Premium"])
    for n, d in DATED.items():
        gd = f"year({d})" if col == "yr" else g
        for key, v in sql(f"select {gd} g, count(*) from cl where {d} is not null group by 1"):
            out[key][n] = v
    return out


def model(dax_col, names=MEASURES):
    cols = ", ".join(f'"{n}", [{n}]' for n in names)
    r = run_dax(f"EVALUATE SUMMARIZECOLUMNS({dax_col}, {cols})" if dax_col else f"EVALUATE ROW({cols})", 60)
    if not dax_col:
        return {"all": dict(zip(names, r["rows"][0]))}
    return {row[0]: dict(zip(names, row[1:])) for row in r["rows"]}


def compare(title, want, got, show=False):
    bad = n = 0
    for key in sorted(set(want) | set(got), key=str):
        for m in MEASURES:
            a, b = got.get(key, {}).get(m), want.get(key, {}).get(m)
            n += 1
            if not same(a, b):
                bad += 1
                fails.append((title, key, m, a, b))
    print(f"{title}: {len(want)} groups, {n} numbers compared, {bad} different")
    if show:
        keys = sorted(want, key=str)
        for m in MEASURES:
            print(f"  {m}")
            for key in keys:
                a, b = got.get(key, {}).get(m), want.get(key, {}).get(m)
                f = lambda v: "empty" if v is None else f"{float(v):,.4f}".rstrip("0").rstrip(".")
                print(f"    {key}: model {f(a)} | SQL {f(b)}")


print("=== 1. Row counts and base totals against the CSV files")
one = lambda e: run_dax(f'EVALUATE ROW("x", {e})')["rows"][0][0]
for name, e, s in [
    ("Policy rows", "COUNTROWS('Policy')", "select count(*) from src_Policy"),
    ("Coverage Year rows", "COUNTROWS('Coverage Year')", "select count(*) from src_Policy_Coverage_Detail"),
    ("Coverage Year premium", "SUM('Coverage Year'[Annual Premium])", "select sum(Policy_Amount) from src_Policy_Amount where Policy_Amount_Identifier in (select Policy_Amount_Identifier from src_Premium)"),
    ("Coverage Year limit", "SUM('Coverage Year'[Coverage Limit])", "select sum(Policy_Amount) from src_Policy_Amount where Policy_Amount_Identifier not in (select Policy_Amount_Identifier from src_Premium)"),
    ("Claim rows", "COUNTROWS('Claim')", "select count(*) from src_Claim"),
    ("Claim Amount rows", "COUNTROWS('Claim Amount')", "select count(*) from src_Claim_Amount"),
    ("Claim Amount total", "SUM('Claim Amount'[Amount])", "select sum(Claim_Amount) from src_Claim_Amount"),
    ("Insured Location rows", "COUNTROWS('Insured Location')", "select count(*) from src_Geographic_Location"),
    ("Policy Holder rows (people)", "COUNTROWS('Policy Holder')", "select count(distinct holder) from cy"),
    ("Agent rows (people)", "COUNTROWS('Agent')", "select count(distinct agent) from cy"),
    ("People in either role", "COUNTROWS(DISTINCT(UNION(VALUES('Agent'[Person ID]), VALUES('Policy Holder'[Person ID]))))", "select count(*) from (select distinct First_Name, Last_Name, Birth_Date from src_Person)"),
    ("People in both roles", "COUNTROWS(INTERSECT(VALUES('Agent'[Person ID]), VALUES('Policy Holder'[Person ID])))", "select count(*) from (select agent from cy intersect select holder from cy)"),
    ("Agents flagged as holders", "COUNTROWS(FILTER('Agent', 'Agent'[Is Also Policy Holder] = \"Yes\"))", "select count(*) from (select agent from cy intersect select holder from cy)"),
    ("Holders flagged as agents", "COUNTROWS(FILTER('Policy Holder', 'Policy Holder'[Is Also Agent] = \"Yes\"))", "select count(*) from (select agent from cy intersect select holder from cy)"),
    ("Different agent names", "COUNTROWS(VALUES('Agent'[Agent]))", "select count(distinct agent) from cy"),
    ("Different holder names", "COUNTROWS(VALUES('Policy Holder'[Policy Holder]))", "select count(distinct holder) from cy"),
    ("Sum of policy year numbers", "SUMX('Coverage Year', 'Coverage Year'[Policy Year Number])", "select sum(nth) from cy"),
    ("Sum of coverage years per policy", "SUMX('Policy', 'Policy'[Number of Coverage Years])", "select count(*) from cy"),
    ("Sum of all event dates", "SUMX('Claim', INT('Claim'[Event Date]) - INT(DATE(2015,1,1)))", "select sum(ev - date '2015-01-01') from cl"),
]:
    a, b = one(e), sql(s)[0][0]
    ok = same(a, b)
    if not ok:
        fails.append(("base", name, "", a, b))
    print(f"  {name}: model {a:,} | CSV {b:,} | {'ok' if ok else 'DIFFERENT'}")

print("\n=== 2. Every measure against SQL")
compare("Grand total", expected(None), model(None), show=True)
compare("By coverage year (Date[Year])", expected("yr"), model("'Date'[Year]"), show=True)
compare("By state", expected("st"), model("'Insured Location'[State Code]"), show="-v" in sys.argv)
compare("By agent", expected("agent"), model("'Agent'[Person ID]"))
compare("By policy holder", expected("holder"), model("'Policy Holder'[Person ID]"))
compare("By policy", expected("pnum"), model("'Policy'[Policy Number]"))
compare("By policy year number", expected("nth"), model("'Coverage Year'[Policy Year Number]"))

print("\n=== 3. Splits by details of a claim: claim measures match SQL, premium measures are empty")
EMPTY = {"Total Premium", "Average Policy Size", "Average Premium per Coverage Year", "Total Coverage Limit",
         "Policies Without Claims", "Claims per Coverage Year", "Loss Ratio"}
for title, dcol, g in [("Catastrophe", "'Claim'[Catastrophe]", "cat"), ("Claim Status", "'Claim'[Claim Status]", "status"), ("Outside Coverage Dates", "'Claim'[Outside Coverage Dates]", "outs")]:
    want = {}
    for r in sql(f"select {g}, {', '.join(CL.values())}, count(distinct k), count(cd) from cl group by 1"):
        o = {k: (None if v == 0 else v) for k, v in zip(CL, r[1:])}
        o.update({n: None for n in EMPTY})
        o["Policy Count"], o["Coverage Year Count"] = o["Policies With Claims"], r[-2]
        o["Claims by Event Date"] = o["Claims by Opened Date"] = o["Claim Count"]
        o["Claims by Closed Date"] = r[-1] or None
        want[r[0]] = o
    compare(f"By {title}", want, model(dcol))
got = model("'Claim Amount'[Amount Type]")
for t, total, claims in sql("select t, sum(a), count(distinct c) from amt group by 1"):
    ok = same(got[t]["Total Loss"], total) and same(got[t]["Claim Count"], claims) and all(got[t][n] is None for n in EMPTY)
    if not ok:
        fails.append(("amount type", t, "", got[t], (total, claims)))
    print(f"  {t}: model {got[t]['Total Loss']:,.0f} from {got[t]['Claim Count']:,} claims | SQL {total:,} from {claims:,} | {'ok' if ok else 'DIFFERENT'}")

print("\n=== 4. Relationships: keys without a match, and one side unique")
for r in run_dax("EVALUATE SELECTCOLUMNS(INFO.VIEW.RELATIONSHIPS(), \"a\", [FromTable], \"b\", [FromColumn], \"c\", [ToTable], \"d\", [ToColumn], \"e\", [IsActive])")["rows"]:
    a, b, c, d, act = r
    missing = one(f"COUNTROWS(EXCEPT(DISTINCT('{a}'[{b}]), DISTINCT('{c}'[{d}]))) + 0")
    blanks = one(f"COUNTROWS(FILTER('{a}', ISBLANK('{a}'[{b}]))) + 0")
    dup = one(f"COUNTROWS('{c}') - COUNTROWS(DISTINCT('{c}'[{d}]))")
    missing_real = missing - (1 if blanks else 0)
    ok = dup == 0 and missing_real == 0 and (blanks == 0 or b == "Closed Date")
    if not ok:
        fails.append(("relationship", f"{a}[{b}]", "", missing, blanks))
    print(f"  {a}[{b}] to {c}[{d}] {'active' if act else 'inactive'}: missing {missing_real}, empty {blanks}, duplicates on the one side {dup} | {'ok' if ok else 'PROBLEM'}")

print("\n=== 5. Does any measure repeat its total across the values of a visible column?")
cols = run_dax("EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.COLUMNS(), NOT [IsHidden]), \"t\", [Table], \"c\", [Name])")["rows"]
hidden = {r[0] for r in run_dax("EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.TABLES(), [IsHidden]), \"t\", [Name])")["rows"]}
total = model(None)["all"]
pairs = 0
for t, c in cols:
    if t in hidden:
        continue
    g = model(f"'{t}'[{c}]")
    for m in MEASURES:
        pairs += 1
        hits = [k for k, v in g.items() if v[m] is not None and total[m] and same(v[m], total[m])]
        if len(hits) > 1:
            print(f"  {m} by {t}[{c}]: {len(hits)} of {len(g)} values show the grand total: {hits[:4]}")
print(f"  {pairs} measure and column pairs tested")

print("\n=== Result:", "ALL MATCH" if not fails else f"{len(fails)} DIFFERENCES")
for f in fails[:40]:
    print("  ", f)
sys.exit(1 if fails else 0)

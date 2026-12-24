"""Count every hard case from the loaded data and write one example of each.

Nothing here comes from the generator's own bookkeeping: each case has a query.
"""
import csv
import os
import sys

import duckdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DATA, DB_PATH

BASE = """
CREATE TEMP VIEW yr AS          -- one row per coverage year, facts added up before joining
SELECT d.Policy_Coverage_Detail_Identifier cov, d.Policy_Identifier pol, p.Policy_Number num,
       d.Effective_Date s, d.Expiration_Date e, pr.premium, coalesce(cl.claims, 0) claims
FROM Policy_Coverage_Detail d
JOIN Policy p USING (Policy_Identifier)
JOIN (SELECT a.Policy_Coverage_Detail_Identifier cov, a.Policy_Amount premium
      FROM Policy_Amount a JOIN Premium USING (Policy_Amount_Identifier)) pr
  ON pr.cov = d.Policy_Coverage_Detail_Identifier
LEFT JOIN (SELECT Policy_Coverage_Detail_Identifier cov, count(*) claims FROM Claim_Coverage GROUP BY 1) cl
  ON cl.cov = d.Policy_Coverage_Detail_Identifier;
CREATE TEMP VIEW who AS         -- one row per party and role
SELECT DISTINCT r.Party_Identifier party, r.Party_Role_Code code, n.First_Name f, n.Last_Name l, n.Birth_Date b
FROM Agreement_Party_Role r JOIN Person n ON n.Person_Identifier = r.Party_Identifier;
CREATE TEMP VIEW ev AS          -- one row per claim with the dates that matter
SELECT c.Company_Claim_Number claim, y.*, o.Occurrence_Begin_Date happened, c.Claim_Open_Date opened,
       c.Claim_Identifier cid, p.Effective_Date ps, p.Expiration_Date pe
FROM Claim c JOIN Occurrence o USING (Occurrence_Identifier)
JOIN Claim_Coverage cc USING (Claim_Identifier) JOIN yr y ON y.cov = cc.Policy_Coverage_Detail_Identifier
JOIN Policy p ON p.Policy_Identifier = y.pol;
"""
SAME = """SELECT a.num, a.premium, a.claims > 0 AND b.claims > 0 both_claimed
          FROM yr a JOIN yr b ON a.pol = b.pol AND a.cov < b.cov AND a.premium = b.premium"""

# id, name, asked for in the brief, query for the count, query for one example, question it tests
CASES = [
    ("1", "Policies with claims in several coverage years", True,
     "SELECT count(*) FROM (SELECT pol FROM yr WHERE claims > 0 GROUP BY 1 HAVING count(*) > 1)",
     "SELECT 'policy ' || num FROM yr WHERE claims > 0 GROUP BY num HAVING count(*) > 1 ORDER BY count(*) DESC, num LIMIT 1", "Q5"),
    ("1b", "Coverage years with more than one claim", False,
     "SELECT count(*) FROM yr WHERE claims > 1",
     "SELECT 'policy ' || num || ', year starting ' || s::date FROM yr WHERE claims > 1 ORDER BY claims DESC, num LIMIT 1", "Q3, Q4, Q5, Q6"),
    ("2", "Policies with two coverage years at the same premium amount", True,
     f"SELECT count(DISTINCT num) FROM ({SAME})",
     f"SELECT 'policy ' || num || ', premium ' || premium::int FROM ({SAME}) ORDER BY num LIMIT 1", "Q5"),
    ("2b", "Of those, policies with a claim in both of the years", True,
     f"SELECT count(DISTINCT num) FROM ({SAME}) WHERE both_claimed",
     f"SELECT 'policy ' || num || ', premium ' || premium::int FROM ({SAME}) WHERE both_claimed ORDER BY num LIMIT 1", "Q5"),
    ("3", "Policies with no claims", True,
     "SELECT count(*) FROM (SELECT pol FROM yr GROUP BY 1 HAVING sum(claims) = 0)",
     "SELECT 'policy ' || num FROM yr GROUP BY num HAVING sum(claims) = 0 ORDER BY num LIMIT 1", "Q2, Q5"),
    ("4", "People who are both an agent and a policy holder", True,
     "SELECT count(DISTINCT (a.f, a.l, a.b)) FROM who a JOIN who h ON a.code='AG' AND h.code='PH' AND (a.party = h.party OR (a.f, a.l, a.b) = (h.f, h.l, h.b))",
     "SELECT a.f || ' ' || a.l FROM who a JOIN who h ON a.code='AG' AND h.code='PH' AND (a.party = h.party OR (a.f, a.l, a.b) = (h.f, h.l, h.b)) ORDER BY a.party LIMIT 1", "Q8"),
    ("4a", "Of those, recorded once and used in both roles", True,
     "SELECT count(*) FROM who a JOIN who h ON a.party = h.party AND a.code='AG' AND h.code='PH'",
     "SELECT a.f || ' ' || a.l || ', party ' || a.party FROM who a JOIN who h ON a.party = h.party AND a.code='AG' AND h.code='PH' ORDER BY a.party LIMIT 1", "Q8"),
    ("4b", "Of those, recorded twice under two party ids", True,
     "SELECT count(*) FROM who a JOIN who h ON a.party <> h.party AND a.code='AG' AND h.code='PH' AND (a.f, a.l, a.b) = (h.f, h.l, h.b)",
     "SELECT a.f || ' ' || a.l || ', parties ' || a.party || ' and ' || h.party FROM who a JOIN who h ON a.party <> h.party AND a.code='AG' AND h.code='PH' AND (a.f, a.l, a.b) = (h.f, h.l, h.b) ORDER BY a.party LIMIT 1", "Q8"),
    ("4c", "Not the same person: a policy holder with an agent's name but another birth date", False,
     "SELECT count(*) FROM who a JOIN who h ON a.code='AG' AND h.code='PH' AND a.f = h.f AND a.l = h.l AND a.b <> h.b",
     "SELECT a.f || ' ' || a.l || ', parties ' || a.party || ' and ' || h.party FROM who a JOIN who h ON a.code='AG' AND h.code='PH' AND a.f = h.f AND a.l = h.l AND a.b <> h.b ORDER BY a.party LIMIT 1", "Q8"),
    ("5", "Claims that happened outside the coverage year they are recorded against", True,
     "SELECT count(*) FROM ev WHERE happened < s OR happened > e",
     "SELECT 'claim ' || claim || ', happened ' || happened::date || ', covered ' || s::date || ' to ' || e::date FROM ev WHERE happened < s OR happened > e ORDER BY claim LIMIT 1", "Q10"),
    ("5a", "Of those, inside another year of the same policy", True,
     "SELECT count(*) FROM ev WHERE (happened < s OR happened > e) AND happened BETWEEN ps AND pe",
     "SELECT 'claim ' || claim FROM ev WHERE (happened < s OR happened > e) AND happened BETWEEN ps AND pe ORDER BY claim LIMIT 1", "Q10"),
    ("5b", "Of those, outside the whole policy", True,
     "SELECT count(*) FROM ev WHERE happened < ps OR happened > pe",
     "SELECT 'claim ' || claim FROM ev WHERE happened < ps OR happened > pe ORDER BY claim LIMIT 1", "Q10"),
    ("5c", "Claims that happened on the last covered day (inside, not outside)", False,
     "SELECT count(*) FROM ev WHERE happened = e",
     "SELECT 'claim ' || claim || ', ' || e::date FROM ev WHERE happened = e ORDER BY claim LIMIT 1", "Q10"),
    ("6", "First names shared by two agents", True,
     "SELECT count(*) FROM (SELECT f FROM who WHERE code='AG' GROUP BY 1 HAVING count(*) > 1)",
     "SELECT string_agg(f || ' ' || l || ', party ' || party, ' and ' ORDER BY party) FROM who WHERE code='AG' AND f IN (SELECT f FROM who WHERE code='AG' GROUP BY 1 HAVING count(*) > 1)", "Q7, Q9"),
    ("7", "Claims with one of the four amount types missing", False,
     "SELECT count(*) FROM Claim WHERE Claim_Identifier NOT IN (SELECT Claim_Identifier FROM Claim_Amount JOIN Loss_Payment USING (Claim_Amount_Identifier)) OR Claim_Identifier NOT IN (SELECT Claim_Identifier FROM Claim_Amount JOIN Expense_Payment USING (Claim_Amount_Identifier))",
     "SELECT 'claim ' || Company_Claim_Number FROM Claim WHERE Claim_Identifier NOT IN (SELECT Claim_Identifier FROM Claim_Amount JOIN Loss_Payment USING (Claim_Amount_Identifier)) ORDER BY 1 LIMIT 1", "Q3, Q5, Q6"),
    ("8", "Claims with two loss payments", False,
     "SELECT count(*) FROM (SELECT Claim_Identifier FROM Claim_Amount JOIN Loss_Payment USING (Claim_Amount_Identifier) GROUP BY 1 HAVING count(*) > 1)",
     "SELECT 'claim ' || Company_Claim_Number FROM Claim JOIN Claim_Amount USING (Claim_Identifier) JOIN Loss_Payment USING (Claim_Amount_Identifier) GROUP BY Company_Claim_Number HAVING count(*) > 1 ORDER BY 1 LIMIT 1", "Q3, Q5, Q6"),
    ("9", "Claims that happened in one calendar year and were opened in the next", False,
     "SELECT count(*) FROM ev WHERE year(opened) > year(happened)",
     "SELECT 'claim ' || claim || ', happened ' || happened::date || ', opened ' || opened::date FROM ev WHERE year(opened) > year(happened) ORDER BY claim LIMIT 1", "Q6"),
]

con = duckdb.connect(DB_PATH, read_only=True)
con.execute(BASE)
rows = []
for cid, name, asked, count_sql, example_sql, question in CASES:
    n = con.sql(count_sql).fetchone()[0]
    if not n:
        raise SystemExit(f"Hard case {cid} is missing from the data: {name}")
    rows.append([cid, name, "yes" if asked else "extra", n, con.sql(example_sql).fetchone()[0], question])
    print(f"  {cid:3} {n:>6,}  {name}  (e.g. {rows[-1][4]})")
with open(os.path.join(DATA, "hard_cases.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["case", "name", "asked_for", "count", "example", "tested_by"])
    w.writerows(rows)

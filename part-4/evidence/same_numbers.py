"""Do the setups mean the same? Totals by year, by agent and by state: separate SQL, the Power BI model, the ontology, the plain graph."""
import pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import runner as k
page, pbi, onto = k.Page(), k.PowerBI(), k.Graph()
SQL = """WITH y AS (SELECT d.Policy_Coverage_Detail_Identifier c, d.Policy_Identifier p, year(d.Effective_Date) yr, a.Policy_Amount prem FROM Policy_Coverage_Detail d JOIN Policy_Amount a ON a.Policy_Coverage_Detail_Identifier=d.Policy_Coverage_Detail_Identifier AND a.Effective_Date=d.Effective_Date JOIN Premium USING(Policy_Amount_Identifier)),
l AS (SELECT cc.Policy_Coverage_Detail_Identifier c, sum(ca.Claim_Amount) loss, count(DISTINCT cc.Claim_Identifier) n FROM Claim_Coverage cc JOIN Claim_Amount ca USING(Claim_Identifier) GROUP BY 1),
g AS (SELECT p.Policy_Identifier p, coalesce(g.State_Code, a.State_Code) st FROM Policy p JOIN (SELECT DISTINCT Policy_Identifier, Insurable_Object_Identifier FROM Policy_Coverage_Detail) d USING(Policy_Identifier) JOIN Insurable_Object i USING(Insurable_Object_Identifier) JOIN Geographic_Location g ON g.Geographic_Location_Identifier=i.Geographic_Location_Identifier LEFT JOIN Location_Address a ON a.Location_Address_Identifier=g.Location_Address_Identifier),
s AS (SELECT r.Agreement_Identifier p, q.First_Name||' '||q.Last_Name||' '||coalesce(cast(cast(q.Birth_Date AS DATE) AS VARCHAR),'') ag FROM Agreement_Party_Role r JOIN Person q ON q.Person_Identifier=r.Party_Identifier WHERE r.Party_Role_Code='AG')
SELECT cast({k} AS VARCHAR) k, sum(prem), sum(coalesce(loss,0)), sum(coalesce(n,0)) FROM y LEFT JOIN l USING(c) JOIN g USING(p) JOIN s USING(p) GROUP BY 1 ORDER BY 1"""
DAX = 'EVALUATE SUMMARIZECOLUMNS({k}, "a", [Total Premium], "b", [Total Loss], "c", [Claim Count])'
SPARQL = """SELECT {show} ?prem ?loss ?n WHERE {{ {{ SELECT {v} (SUM(?a) AS ?prem) WHERE {{ ?y :hasPremiumAmount/:premiumAmount ?a . {path} }} GROUP BY {v} }} OPTIONAL {{ SELECT {v} (SUM(?a) AS ?loss) WHERE {{ ?y :hasClaim/:hasClaimAmount/:claimAmount ?a . {path} }} GROUP BY {v} }} OPTIONAL {{ SELECT {v} (COUNT(DISTINCT ?c) AS ?n) WHERE {{ ?y :hasClaim ?c . {path} }} GROUP BY {v} }} {name} }}"""
cases = {"year": ("yr", "'Coverage Year'[Coverage Year]", dict(v="?k", show="?k", path="?y :calendarYear ?k", name="")),
         "state": ("st", "'Insured Location'[State Code]", dict(v="?s", show="?k", path="?y :hasInsuredObject/:locatedIn ?s . ?s a :State", name="?s :stateCode ?k")),
         "agent": ("ag", "'Agent'[First Name],'Agent'[Last Name],'Agent'[Birth Date]", dict(v="?s", show="?f ?l ?d", path="?y :hasPolicy/:soldByAgent ?s", name="?s :firstName ?f ; :lastName ?l . OPTIONAL { ?s :birthDate ?d }"))}
key = lambda row: " ".join("" if v is None else str(v)[:10] if "-" in str(v) else str(v) for v in row).strip()
bad = 0
for name, (a, b, c) in cases.items():
    want = {str(x[0]).strip(): [round(float(v or 0), 2) for v in x[1:]] for x in page.run(SQL.format(k=a))["rows"]}
    for label, rows in (("Power BI", pbi.run(DAX.format(k=b))["rows"]), ("ontology", onto.run(SPARQL.format(**c))["rows"])):
        got = {key(x[:-3]): [round(float(v or 0), 2) for v in x[-3:]] for x in rows}
        wrong = [k for k in want if got.get(k) != want[k]] + [k for k in got if k not in want]
        bad += len(wrong)
        print(f"by {name:6} {label:9} {len(got):3} rows, {len(wrong)} differ", wrong[:3], [got.get(w) for w in wrong[:2]], [want.get(w) for w in wrong[:2]])
print("ALL THE SAME" if not bad else f"{bad} DIFFER")

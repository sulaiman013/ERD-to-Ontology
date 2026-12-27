"""Can the checks fail? Each line breaks one thing and names the checks that have to notice."""
import re, yaml, duckdb
from star import F
D=__file__.replace("\\","/").rsplit("/",2)[0]+"/"
sql=re.sub(r"^--.*\n","",open(D+"checks.sql",encoding="utf8").read(),flags=re.M)
checks=[s for s in re.split(r";\s*\n",sql) if "AS check_id" in s]
H=yaml.safe_load(open(D+"model.yml",encoding="utf8"))["helper_tables"]
def base():
    c=duckdb.connect(":memory:"); c.execute(f"ATTACH '{F.as_posix()}' AS star (READ_ONLY)")
    for s in ("acme_raw","acme_clean","acme_star"):
        c.execute(f"CREATE SCHEMA {s}")
        for t, in c.execute(f"select table_name from duckdb_tables() where database_name='star' and schema_name='{s}'").fetchall(): c.execute(f"CREATE TABLE {s}.{t} AS SELECT * FROM star.{s}.{t}")
    c.execute("DETACH star"); c.execute("CREATE SCHEMA acme_things")
    for h in H: c.execute(f"CREATE TABLE {h['name']} AS {h['sql']}")
    return c
c=base(); seen=set()
def broken():
    out=set()
    for s in checks:
        r=c.execute(s).fetchone()
        if r[2]!=0: out.add(r[0])
    return out
assert broken()==set()
T="acme_things."
for what in [f"INSERT INTO {T}person SELECT * FROM {T}person LIMIT 1", f"INSERT INTO {T}policy SELECT * FROM {T}policy LIMIT 1", f"INSERT INTO {T}coverage_year SELECT * FROM {T}coverage_year LIMIT 1", f"INSERT INTO {T}claim SELECT * FROM {T}claim LIMIT 1",
  f"INSERT INTO {T}loss_payment SELECT * FROM {T}loss_payment LIMIT 1", f"INSERT INTO {T}loss_reserve SELECT * FROM {T}loss_reserve LIMIT 1", f"INSERT INTO {T}expense_payment SELECT * FROM {T}expense_payment LIMIT 1", f"INSERT INTO {T}expense_reserve SELECT * FROM {T}expense_reserve LIMIT 1",
  "INSERT INTO acme_star.dim_location SELECT * FROM acme_star.dim_location LIMIT 1", "INSERT INTO acme_star.dim_catastrophe VALUES (9,'Hail')",
  f"DELETE FROM {T}person WHERE person_number IN (SELECT agent_number FROM {T}policy LIMIT 1)", f"DELETE FROM {T}person WHERE person_number IN (SELECT policy_holder_number FROM {T}policy LIMIT 1)", f"DELETE FROM {T}coverage_year WHERE policy_number IN (SELECT policy_number FROM {T}policy LIMIT 1)",
  f"UPDATE {T}policy SET place_number=999 WHERE policy_number=(SELECT MIN(policy_number) FROM {T}policy)", f"UPDATE {T}claim SET coverage_year_number=-1 WHERE claim_number=(SELECT MIN(claim_number) FROM {T}claim)", f"UPDATE {T}claim SET catastrophe='Theft' WHERE claim_number=(SELECT MIN(claim_number) FROM {T}claim)",
  f"UPDATE {T}coverage_year SET cover_limit=cover_limit+1, premium=premium+1 WHERE policy_year_number=2", f"UPDATE {T}coverage_year SET start_year=start_year+1, policy_year_number=policy_year_number+1", f"UPDATE {T}policy SET number_of_coverage_years=1, policy_end_date='2020-01-01', policy_start_date='2014-01-01'",
  f"UPDATE {T}claim SET reported_date='2020-01-01', claim_status='Denied', days_to_close=5, opened_date='2025-02-01', event_date='2014-01-01', outside_coverage_dates=false", f"UPDATE {T}person SET first_name='Ann', last_name='Lee', full_name='Ann Lee', birth_date='1970-01-31'", f"UPDATE {T}policy SET agent_number=1", f"UPDATE {T}policy SET policy_holder_number=agent_number",
  f"UPDATE {T}coverage_year SET coverage_end_date='2024-12-30'", f"UPDATE {T}coverage_year SET coverage_end_date='2030-01-01'", f"UPDATE {T}coverage_year SET premium=0", f"UPDATE {T}loss_payment SET paid_amount=-1", f"UPDATE {T}loss_reserve SET reserved_amount=0", f"DELETE FROM {T}loss_reserve", f"DELETE FROM {T}expense_reserve", f"DELETE FROM {T}claim WHERE catastrophe='No catastrophe'", f"DELETE FROM {T}expense_payment", f"UPDATE {T}claim SET claim_status='Open', closed_date=NULL",
  "UPDATE acme_raw.Claim SET Claim_Description='x'", "UPDATE acme_raw.Person SET Gender_Code='F'", "UPDATE acme_raw.Occurrence SET Occurrence_Name='Harvey'", "INSERT INTO acme_raw.Policy SELECT * FROM acme_raw.Policy LIMIT 1", "UPDATE acme_clean.claim SET property_id=(SELECT y.property_id FROM acme_clean.coverage_year y WHERE y.coverage_year_id=claim.coverage_year_id)", "INSERT INTO acme_star.dim_catastrophe SELECT * FROM acme_star.dim_catastrophe LIMIT 1", f"UPDATE {T}policy SET agent_number=-agent_number", f"UPDATE {T}claim SET event_date=(SELECT y.coverage_start_date FROM {T}coverage_year y WHERE y.coverage_year_number=claim.coverage_year_number)", f"DELETE FROM {T}policy WHERE policy_number NOT IN (SELECT y.policy_number FROM {T}coverage_year y JOIN {T}claim c ON c.coverage_year_number=y.coverage_year_number)", "UPDATE acme_clean.coverage_year SET property_id=coverage_year_id",
  "UPDATE acme_star.dim_location SET street_address='x', state_code=city", "ALTER TABLE acme_star.fact_claim ADD COLUMN payment_date DATE", "ALTER TABLE acme_star.fact_claim ADD COLUMN lawyer_name INT", "ALTER TABLE acme_star.dim_location ADD COLUMN county INT", "ALTER TABLE acme_star.dim_agent ADD COLUMN commission INT", "ALTER TABLE acme_star.fact_claim_amount ADD COLUMN x INT; UPDATE acme_star.fact_claim_amount SET amount_type_key=1", "DELETE FROM acme_clean.person WHERE source_person_number<>person_number"]:
    c.execute("BEGIN"); c.execute(what); b=broken(); seen|=b; c.execute("ROLLBACK")
    if not b: print("NOBODY NOTICED:",what)
every={re.search(r"'(\w+)' AS check_id",s)[1] for s in checks}
print("checks",len(every),"that failed at least once",len(seen&every),"never:",sorted(every-seen))

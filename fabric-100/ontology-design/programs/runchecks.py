import re, sys, yaml, duckdb
from star import F, star
star().close()
D=__file__.replace("\\","/").rsplit("/",2)[0]+"/"
c=duckdb.connect(":memory:"); c.execute(f"ATTACH '{F.as_posix()}' AS star (READ_ONLY)")
for s in ("acme_raw","acme_clean","acme_star"):
    c.execute(f"CREATE SCHEMA {s}")
    for t, in c.execute(f"select table_name from duckdb_tables() where database_name='star' and schema_name='{s}'").fetchall(): c.execute(f"CREATE TABLE {s}.{t} AS SELECT * FROM star.{s}.{t}")
c.execute("DETACH star"); c.execute("CREATE SCHEMA acme_things")
for h in yaml.safe_load(open(D+"model.yml",encoding="utf8"))["helper_tables"]:
    c.execute(f"CREATE TABLE {h['name']} AS {h['sql']}"); print(h["name"], c.execute(f"select count(*) from {h['name']}").fetchone()[0])
text=re.sub(r"^--.*\n","",open(D+"checks.sql",encoding="utf8").read(),flags=re.M)
bad=n=q=0
for s in re.split(r";\s*\n",text):
    if not s.strip(): continue
    try: r=c.execute(s); head=[d[0] for d in r.description]; rows=r.fetchall()
    except Exception as e: print("FAILS",s[:60],str(e)[:300]); bad+=1; continue
    if head[0]=="check_id":
        n+=1
        if rows[0][2]!=0 or len(rows)!=1: print("WRONG",rows); bad+=1
    else:
        q+=1; print(head[1:],len(rows),"rows", "" if "-v" not in sys.argv else rows[:3])
print("checks",n,"questions",q,"bad",bad)

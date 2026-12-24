"""Writes context/names.md and context/erd.md from the database itself."""
import duckdb, pathlib
here = pathlib.Path(__file__).parent; c = duckdb.connect(str(here / "../data/pilot.duckdb"), read_only=True)
tables = [r[0] for r in c.execute("select table_name from duckdb_tables() order by table_oid").fetchall()]
cols = {t: c.execute("select column_name, data_type from duckdb_columns() where table_name=? order by column_index", [t]).fetchall() for t in tables}
cons = c.execute("select table_name, constraint_type, constraint_column_names, referenced_table, referenced_column_names from duckdb_constraints()").fetchall()
pk = {t: k for t, kind, k, _, _ in cons if kind == "PRIMARY KEY"}
fk = [(t, k, r, rk) for t, kind, k, r, rk in cons if kind == "FOREIGN KEY"]
short = lambda d: d.replace("DECIMAL(15,2)", "decimal").lower()
def block(keys):
    out = []
    for t in tables:
        mine = {x for a, k, _, _ in fk if a == t for x in k}
        out.append(f"{t}\n" + "\n".join(f"  {n} {short(d)}" + ((" PK" if n in pk.get(t, []) else "") + (" FK" if n in mine else "") if keys else "") for n, d in cols[t]))
    return "\n\n".join(out)
lines = []
for t, k, r, rk in fk:
    one = set(k) == set(pk.get(t, []))
    lines.append(f"- One {r} has {'at most one' if one else 'zero, one or many'} {t}: " + ", ".join(f"{t}.{a} = {r}.{b}" for a, b in zip(k, rk)))
(here / "context/names.md").write_text("# Tables and columns\n\n" + block(False) + "\n", encoding="utf-8")
(here / "context/erd.md").write_text("# Entity relationship diagram, as text\n\nPK is a primary key, FK is a foreign key.\n\n" + block(True) + "\n\n# Relationships\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
print("tables", len(tables), "relationships", len(lines))

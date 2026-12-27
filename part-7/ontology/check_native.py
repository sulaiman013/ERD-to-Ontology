"""Has Snowflake switched on its own Business Ontology in this account? Changes nothing that stays.

    python check_native.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import snow

there = []
for what, statement in (("reading", "SELECT SYSTEM$GET_GLOSSARY_TERM_LIST('ZZ_CHECK', 'TERM')"), ("creating a domain", "CREATE ONTOLOGY DOMAIN \"ZZ_CHECK\" COMMENT = 'check'")):
    try:
        snow.run(statement)
        there.append(what)
        print(f"{what}: works")
    except snow.SnowError as error:
        # Switched on but not allowed is another answer than not switched on.
        missing = "Unsupported feature" in str(error) or "syntax error" in str(error)
        print(f"{what}: {'not switched on' if missing else 'known, but it said no'} ({' '.join(str(error).split())[:120]})")
        if not missing:
            there.append(what)
if "creating a domain" in there:
    try:
        snow.run('DROP ONTOLOGY DOMAIN "ZZ_CHECK"')
    except snow.SnowError:
        print("If it said no: an ACCOUNTADMIN runs GRANT CREATE ONTOLOGY DOMAIN ON ACCOUNT TO ROLE BLOG_ROLE;")
print("Snowflake's Business Ontology is " + ("there." if there else "not there yet. Our ontology stays in tables."))
sys.exit(0 if there else 4)

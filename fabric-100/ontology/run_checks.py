"""Runs ../ontology-design/checks.sql on Fabric: 75 checks that have to give 0, and the SQL of the 24 practice questions.

    python ontology/run_checks.py
"""
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fabric


def catalog_first(statement):
    """Fabric does not ask its catalog and our tables in one query. So a count from the catalog is asked alone, and its number is put in."""
    begin = "(SELECT COUNT(*) FROM INFORMATION_SCHEMA"
    while (at := statement.find(begin)) >= 0:
        depth, end = 0, at
        while True:
            depth += {"(": 1, ")": -1}.get(statement[end], 0)
            end += 1
            if depth == 0:
                break
        number = fabric.run(statement[at + 1:end - 1])["rows"][0][0]
        statement = f"{statement[:at]}{number}{statement[end:]}"
    return statement


def one(statement):
    try:
        return statement, fabric.run(catalog_first(statement)), None
    except fabric.FabricError as error:
        return statement, None, str(error)[:300]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    text = re.sub(r"^--.*\n", "", (HERE.parent / "ontology-design" / "checks.sql").read_text(encoding="utf-8"), flags=re.M)
    statements, checks, questions, wrong = [s.strip() for s in re.split(r";\s*(?:\n|$)", text) if s.strip()], 0, 0, []
    fabric.item(fabric.LAKEHOUSE, "SQLEndpoint")
    with ThreadPoolExecutor(4) as pool:
        for statement, found, error in pool.map(one, statements):
            if error:
                wrong.append((statement[:90], error))
            elif found["columns"][0] == "check_id":
                checks += 1
                if len(found["rows"]) != 1 or found["rows"][0][2] != 0:
                    wrong.append(found["rows"][:2])
            else:
                questions += 1
    for x in wrong[:12]:
        print("WRONG", x)
    print(f"{checks} checks and {questions} practice questions on Fabric: {'all right' if not wrong else f'{len(wrong)} wrong'}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())

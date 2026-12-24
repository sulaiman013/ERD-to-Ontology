"""The fifth setup: plain graph and the page of text. Uses the frozen runner and changes nothing in it.

    ../.venv/Scripts/python run5.py --models haiku --round 1 --runs 2 --seconds 80
"""
import pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner as k

def prompt(setup, old=k.system_prompt):
    if setup != "plain_page":
        return old(setup)
    c1 = k.PILOT / "part-1/context"
    return old("plain") + "\n\n# What the business words mean\n\n" + k.read(c1 / "independent.md") + "\n" + k.read(k.HERE / "context/extra.md")

k.system_prompt = prompt
k.SETUPS = ("plain_page",)
k.ACTION["plain_page"] = "sparql"
k.ENGINE["plain_page"] = k.Plain
for w in k.r.WROTE.values():
    w["plain_page"] = w["sql"]
if "--setups" not in sys.argv:
    sys.argv += ["--setups", "plain_page"]
k.main()

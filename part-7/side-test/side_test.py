"""A small side test, apart from the 100 questions: one more sentence in the view's instructions.

The view with its extras leaves a policy without claims out of a list, without a word, as soon as somebody asks for claims by policy (../RESULTS.md).
Does this sentence help, does it help beyond Oscar, and does it do harm?

    "When you list policies, always ask for the number of policies as well."

Five questions that ask for a list: the one about Oscar Norris, and four made up for this test after the count. DeepSeek 10 times with and 10 times without the sentence, Opus 5 times each.
No AI judges. A program looks whether every name that belongs in the list stands in the reply.

    python side_test.py --run         asks (goes on where it stopped)
    python side_test.py               counts
"""
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART7 = Path(sys.argv[sys.argv.index("--part-7") + 1]) if "--part-7" in sys.argv else HERE.parent
sys.path.insert(0, str(PART7 / "runner"))
import common
import door
import runner
from common import DEEPSEEK, OPUS, load, save

SENTENCE = " When you list policies, always ask for the number of policies as well."
SETUP, TIMES = "view_from_extras", {DEEPSEEK: 10, OPUS: 5}
QUESTIONS = {
    "oscar": "oscar norris on the line. which policies w us, whos the agent for each n is any claim still open",
    "policies": "list charles flores policies w start date n how many claims on each",
    "customers": "new policies gloria foster sold in 2021: who bought them n how many claims did each one have",
    "agents": "which agents sold new policies in oklahoma city in 2024, n how many claims on those so far, per agent",
    "places": "flood claims per city for cov yr 2019, all the cities we insure in pls",
}
# What belongs in the list, asked from the star without any view.
KEY = {
    "oscar": "SELECT DISTINCT p.policy_number FROM acme_star.fact_coverage_year f JOIN acme_star.dim_policy p USING (policy_key) JOIN acme_star.dim_policy_holder h USING (policy_holder_key) WHERE h.full_name = 'Oscar Norris'",
    "policies": "SELECT DISTINCT p.policy_number FROM acme_star.fact_coverage_year f JOIN acme_star.dim_policy p USING (policy_key) JOIN acme_star.dim_policy_holder h USING (policy_holder_key) WHERE h.full_name = 'Charles Flores'",
    "customers": "SELECT DISTINCT h.full_name FROM acme_star.fact_coverage_year f JOIN acme_star.dim_policy_holder h USING (policy_holder_key) JOIN acme_star.dim_agent a USING (agent_key) WHERE a.full_name = 'Gloria Foster' AND f.policy_year_number = 1 AND YEAR(f.coverage_start_date) = 2021",
    "agents": "SELECT DISTINCT a.full_name FROM acme_star.fact_coverage_year f JOIN acme_star.dim_agent a USING (agent_key) JOIN acme_star.dim_location l USING (location_key) WHERE l.city = 'Oklahoma City' AND f.policy_year_number = 1 AND YEAR(f.coverage_start_date) = 2024",
    "places": "SELECT DISTINCT city FROM acme_star.dim_location",
}


def with_sentence(text):
    """The same prompt, with the sentence at the end of the instructions in the view's definition."""
    m = re.search(r"(ai_sql_generation '(?:[^']|'')*)(')", text)
    return text[:m.end(1)] + SENTENCE + text[m.end(1):]


def ask():
    asked = {q: {"question": t, "history": None} for q, t in QUESTIONS.items()}
    sql = door.Sql()
    bench = runner.Bench(sql, door.Ontology(sql))
    for name in ("without", "with"):
        r = runner.Runner(asked, HERE / "answers" / name, bench, [SETUP], {DEEPSEEK: 99, OPUS: 999})
        if name == "with":
            before = r.system[SETUP]
            r.system[SETUP] = with_sentence(before)
            assert r.system[SETUP].replace(SENTENCE, "") == before != r.system[SETUP]
            r.sha[SETUP] = common.digest(r.system[SETUP])
        jobs = [(m, SETUP, q, n) for m in TIMES for q in QUESTIONS for n in range(1, TIMES[m] + 1)]
        random.Random(7).shuffle(jobs)
        print(name, *r.run(jobs))


def count():
    sys.path.insert(0, str(PART7))
    import snow
    key = {q: [row[0] for row in snow.run(s)["rows"]] for q, s in KEY.items()}
    lines, cost = defaultdict(dict), 0
    for p in sorted((HERE / "answers").glob("*/*/*/*.json")):
        a, side = load(p), p.parts[-4]
        cost += a["cost_usd"] if a["model"] == DEEPSEEK else 0
        said = re.sub(r"[*`]", "", a["message"] or "").lower()
        there = sum(k.lower() in said or (k.isdigit() and k[-5:] in said) for k in key[a["question_id"]])
        lines[a["model"], a["question_id"]].setdefault(side, []).append((there, len(key[a["question_id"]])))
    full = lambda x: f"{sum(t == n for t, n in x)} of {len(x)}"
    out = ["| AI | List | belongs in it | complete without the sentence | complete with it |", "|---|---|---|---|---|"]
    for (m, q), v in sorted(lines.items(), key=lambda x: (x[0][0] != DEEPSEEK, list(QUESTIONS).index(x[0][1]))):
        out.append(f"| {'DeepSeek' if m == DEEPSEEK else 'Opus'} | {q} | {len(key[q])} | {full(v.get('without', []))} | {full(v.get('with', []))} |")
    out.append(f"\nDeepSeek cost {cost:.3f} dollars.")
    save(HERE / "result.md", "\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ask() if "--run" in sys.argv else count()

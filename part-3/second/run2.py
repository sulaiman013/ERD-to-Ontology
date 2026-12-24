"""The second run: the layer with a calculator. Same runner, same words, one more setup. The frozen files are used, not changed.

    python second/run2.py --check
    python second/run2.py --models deepseek,haiku --round 1 --runs 3 [--seconds 50] [--questions H5]
    python second/run2.py --mix 150        puts old answers of the first run next to the new ones, for the judges
"""
import importlib.util
import json
import pathlib
import random
import shutil
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
FIRST = HERE.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


r = load("part3_run", FIRST / "run.py")
if (FIRST / "FROZEN.txt").read_text(encoding="utf-8") != r.fingerprint():
    raise SystemExit("A frozen file of the first run has changed.")

OLD = '"limit": <number or null>, "message"'
NEW = '"limit": <number or null>, "then": "<one SELECT on the table result, or null>", "message"'
NO_CODE = "You do not write code. You send a request, and the layer turns it into a query. If it cannot, it refuses and says why."
SOME = "You do not write code against the data. You send a request, and the layer turns it into a query. If it cannot, it refuses and says why. For a last step on the rows that come back you may add one SELECT, under \"then\"."
assert OLD in r.LAYER_PROMPT and NO_CODE in r.LAYER_PROMPT
r.LAYER_PROMPT = r.LAYER_PROMPT.replace(OLD, NEW).replace(NO_CODE, SOME)
r.PLACES.update(home=HERE, layer_engine=FIRST / "layer2/calculator.py", layer_context=FIRST / "context/layer2.md", sealed=HERE / "questions/SEALED.json", open=FIRST / "questions/open.json")


def mix(n):
    """Old answers from the first run go in as well, so the judges cannot tell which ones are new."""
    old = [p for p in FIRST.glob("runs-*/*/*/*.json")]
    for p in random.Random(11).sample(sorted(old), n):
        to = HERE / f"runs-old-{p.relative_to(FIRST).parts[0][-1]}" / p.relative_to(FIRST / p.relative_to(FIRST).parts[0])
        to.parent.mkdir(parents=True, exist_ok=True)
        a = json.loads(p.read_text(encoding="utf-8"))
        to.write_text(json.dumps(a, ensure_ascii=False), encoding="utf-8")
    print(n, "old answers added")


def main(argv):
    if argv[:1] == ["--mix"]:
        return mix(int(argv[1]))
    if argv[:1] == ["--check"]:
        layer = r.Layer()
        layer.ready()
        print("the layer with a calculator answers and refuses.", len(r.system_prompt("layer")), "characters for the AI")
        return
    import argparse, concurrent.futures as cf, time
    a = argparse.ArgumentParser()
    for name, kind, default in (("models", str, "deepseek,haiku"), ("round", int, 1), ("runs", int, 3), ("set", str, "sealed"), ("questions", str, ""), ("workers", int, 10), ("seconds", int, 0)):
        a.add_argument("--" + name, type=kind, default=default)
    a = a.parse_args(argv)
    questions = r.load_questions(a.set)
    out = HERE / (f"runs-{a.round}" if a.set == "sealed" else "tryout")
    runner = r.Runner(questions, out, {"claude": 2.0, "openrouter": 0.2}, ("layer",))
    asked = a.questions.split(",") if a.questions else list(questions)
    jobs = [(r.MODELS[m], "layer", q, n) for m in a.models.split(",") for q in asked for n in range(1, a.runs + 1)]
    random.Random(7).shuffle(jobs)
    t, count = time.time(), {}
    runner.until = t + a.seconds if a.seconds else None
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for x in pool.map(runner.one, jobs):
            word = x.split()[0].lower()
            count[word] = count.get(word, 0) + 1
            if word == "failed" or (word == "stopped" and count[word] == 1):
                print(x)
    print(count, f"OpenRouter ${runner.ledger.used['openrouter']:.3f}, Claude at list price ${runner.ledger.used['claude']:.2f}, {time.time() - t:.0f} s")


if __name__ == "__main__":
    main(sys.argv[1:])

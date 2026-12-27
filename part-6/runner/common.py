"""Places, small helpers and the one exception that ends a run."""
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
PART6 = HERE.parent
PILOT = PART6.parent
CATALOG, RAW, STAR = "workspace", "acme_raw", "acme_star"
SETUPS = ("raw", "star", "star_described", "layer", "layer_ontology", "layer_text")
DEEPSEEK, OPUS = "deepseek/deepseek-v4.1-flash-1214", "claude-opus-5-6"
MODELS = {"deepseek": DEEPSEEK, "opus": OPUS}

# Every place that is read or written. The tests put stand-ins here.
PLACES = {
    "layer": PART6 / "layer",
    "descriptions": PART6 / "descriptions/descriptions.json",
    "pages": PART6 / "ontology/pages.json",
    "published": PART6 / "ontology/published.json",
    "schema": HERE / "context/schema.json",
    "open": PART6 / "questions-open",
    "sealed": PART6 / "questions-SEALED",
    "home": HERE,
}
STANDINS = {"layer": HERE / "standins/layer", "descriptions": HERE / "standins/descriptions.json", "pages": HERE / "standins/pages.json", "open": HERE / "standins/questions-open"}


class Stop(BaseException):
    """The run cannot go on: a limit is reached, a budget is used, a service is gone. Nothing is saved as an answer.
    Not an Exception on purpose, so that no 'except Exception' on the way swallows it."""


def read(path):
    return pathlib.Path(path).read_text(encoding="utf-8")


def load(path):
    return json.loads(read(path))


def save(path, data):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(path.suffix + ".part")
    part.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    part.replace(path)


def digest(data):
    return hashlib.sha256(data if isinstance(data, bytes) else str(data).encode("utf-8")).hexdigest()


def module(name, path):
    path = pathlib.Path(path)
    if str(path.parent) not in sys.path:
        sys.path.append(str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    found = importlib.util.module_from_spec(spec)
    sys.modules[name] = found
    spec.loader.exec_module(found)
    return found


def question_file(folder):
    """The one JSON file with questions in the folder."""
    folder = pathlib.Path(folder)
    fits = []
    for path in sorted(folder.glob("*.json")):
        try:
            given = load(path)
        except ValueError:
            continue
        given = given.get("questions") if isinstance(given, dict) else given
        if isinstance(given, list) and given and all(isinstance(q, dict) and "id" in q and ("question" in q or "text" in q) for q in given):
            fits.append((path, given))
    if len(fits) != 1:
        raise SystemExit(f"{folder.name}: expected one file with questions, found {len(fits)}.")
    return fits[0]


def questions(name):
    """Id, question and history. Everything else in the file is dropped here."""
    _, given = question_file(PLACES[name])
    kept = {str(q["id"]): {"question": q.get("question") or q.get("text"), "history": q.get("history") or None} for q in given}
    if len(kept) != len(given) or not all(re.fullmatch(r"[\w-]+", i) for i in kept):
        raise SystemExit(f"{name}: ids are double or cannot be file names.")
    if not all(isinstance(q["question"], str) and q["question"].strip() and isinstance(q["history"], (str, type(None))) for q in kept.values()):
        raise SystemExit(f"{name}: a question or a history is not text.")
    return kept

"""Places, names, small helpers and the one exception that ends a run."""
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HOME = pathlib.Path(__file__).resolve().parent
OURS, PILOT = HOME.parent, HOME.parent.parent
RAW, CLEAN, STAR, VIEW, EXTRAS, VIEW_NOTE = "acme_raw", "acme_clean", "acme_star", "acme_model", "acme_model_extras", "acme_model_note"
VIEWS = (VIEW, EXTRAS, VIEW_NOTE)        # three semantic models of Power BI, asked in DAX
# The setups that every platform gets, with the names and in the order of ../../four-platforms-version.json. "view_from" is what the platform brings along: here a semantic model of Power BI.
ROUND_1 = ("raw", "clean", "star", "star_described", "layer", "raw_ontology", "star_ontology", "layer_ontology", "layer_text")
ROUND_2 = ("view_from", "view_from_extras", "view_from_ontology")
SETUPS = TWELVE = ROUND_1 + ROUND_2
ROUND_4 = ("star_note", "layer_note", "view_note")        # a round of its own after the twelve: star, layer and view_from with the sentence that says where the data ends
WITHOUT_LAYER = ("raw_ontology", "star_ontology")        # when they open a page, the field names of the layer that they do not have are taken out: ../ontology/plain.py
# Two names that the shared files packets.py and tally.py ask for. PART7 is the folder of the platform they stand in.
# tally.py writes the anchors for all platforms to ../../anchors/ when its home is HERE. The anchors come from Snowflake and from nowhere else, so that is never true here.
PART7, HERE = OURS, None
DEEPSEEK, OPUS = "deepseek/deepseek-v4.1-flash-1214", "claude-opus-5-6"
MODELS = {"deepseek": DEEPSEEK, "opus": OPUS}
RUNS = {DEEPSEEK: 3, OPUS: 1}

# Every place that is read or written. The tests put others here.
PLACES = {"layer": OURS / "layer", "pages": OURS / "ontology/pages.json", "context": HOME / "context.json", "open": PILOT / "part-8/questions-open", "hundred": PILOT / "questions-100", "home": HOME,
          "live": OURS / "ontology/live.json"}        # the words of Fabric's ontology as Fabric gave them back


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
    fits = []
    for path in sorted(pathlib.Path(folder).glob("*.json")):
        try:
            given = load(path)
        except ValueError:
            continue
        given = given.get("questions") if isinstance(given, dict) else given
        if isinstance(given, list) and given and all(isinstance(q, dict) and "id" in q and "text" in q for q in given):
            fits.append((path, given))
    if len(fits) > 1:        # questions.json is the whole set, a file beside it can hold a part of it
        fits = [f for f in fits if f[0].name == "questions.json"]
    if len(fits) != 1:
        raise SystemExit(f"{pathlib.Path(folder).name}: expected one file with questions, found {len(fits)}.")
    return fits[0]


def questions(name):
    """Id, question and history. Everything else in the file is dropped here and reaches no chatbot."""
    _, given = question_file(PLACES[name])
    kept = {str(q["id"]): {"question": q["text"], "history": q.get("history") or None} for q in given}
    if len(kept) != len(given) or not all(re.fullmatch(r"[\w-]+", i) for i in kept):
        raise SystemExit(f"{name}: ids are double or cannot be file names.")
    if not all(isinstance(q["question"], str) and q["question"].strip() and isinstance(q["history"], (str, type(None))) for q in kept.values()):
        raise SystemExit(f"{name}: a question or a history is not text.")
    return kept

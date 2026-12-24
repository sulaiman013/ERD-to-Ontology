"""Write what the AI reads, from the model of Part 4 that is open in Power BI Desktop. Nobody edits the result by hand.

    python build_context.py

Writes model.json (what the engine reports about itself) and ../context/powerbi.md.
The text is made by the functions of Part 2, so its form is the same as in ../../part-2/context/model_measures.md:
every table, column and relationship, every description, every measure, and the columns that hold no values.
Hidden columns are in it too and are not marked. Measure code is not shown.
"""
import importlib.util
import json
import pathlib
import sys

sys.dont_write_bytecode = True
import engine

HERE = pathlib.Path(__file__).resolve().parent
PART2 = HERE / "../../part-2"


def part2(name, run_dax):
    """A script of Part 2, with the queries going to the model of Part 4."""
    sys.modules["engine"] = engine          # describe_model.py asks for a module with this name
    spec = importlib.util.spec_from_file_location("part2_" + name, PART2 / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if hasattr(module, "run_dax"):
        module.run_dax = run_dax
    return module


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    described = part2("describe_model", engine.run).describe()
    saved = HERE / "model.json"
    saved.write_text(json.dumps(described, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    form = part2("build_context", engine.run)
    model = form.load_model(saved)
    text = form.build(model, form.find_empty(model, engine.run))["model_measures"]
    if shown := form.code_shown(model, {"powerbi": text}):
        raise SystemExit("Measure code can be read in the text: " + "; ".join(shown))
    if bad := [c for c in text if c in "\u2013\u2014"]:
        raise SystemExit(f"{len(bad)} em or en dashes in the text.")
    out = HERE / "../context/powerbi.md"
    out.write_text(text, encoding="utf-8", newline="\n")
    visible, columns = form.offered(model)
    print(f"{out.resolve()}: {len(text):,} characters")
    print(f"tables {len(model['tables'])}, columns {sum(len(t['columns']) for t in model['tables'])}, relationships {len(model['relationships'])}, "
          f"measures {len(model['measures'])} ({len(model['measures']) - len(visible)} hidden)")
    print("without a description:", ", ".join([m["name"] for m in model["measures"] if not m["description"]]
          + [f"{t['name']}[{c['name']}]" for t in model["tables"] for c in t["columns"] if not c["description"]]
          + [t["name"] for t in model["tables"] if not t["description"]]) or "none")
    print("left out, made by Power BI itself:", ", ".join(model["dropped"]) or "none")


if __name__ == "__main__":
    main()

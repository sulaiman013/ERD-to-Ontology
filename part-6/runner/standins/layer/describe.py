import pathlib


def describe():
    return (pathlib.Path(__file__).resolve().parents[4] / "part-3/context/layer2.md").read_text(encoding="utf-8")

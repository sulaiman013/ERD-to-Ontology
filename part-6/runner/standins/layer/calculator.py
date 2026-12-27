"""Stand-in until the layer for Databricks is there: the layer of Part 3 on the local file, behind the new interface."""
import importlib.util
import pathlib
import sys

PART3 = pathlib.Path(__file__).resolve().parents[4] / "part-3"
sys.path.insert(0, str(PART3 / "layer"))
spec = importlib.util.spec_from_file_location("part3_calculator", PART3 / "layer2/calculator.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
Refused = old.Refused


def answer(request, run_sql):
    return old.answer(request)

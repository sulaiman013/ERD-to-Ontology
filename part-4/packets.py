"""Shuffled packets for the judges. The machinery is that of Part 3 (../part-3/packets.py).

    python packets.py --judges 4 --second 100

New: names of columns and addresses that come from a graph are written like all others, and an answer in words has its own label.
"""
import importlib.util
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("part3_packets", HERE.parent / "part-3/packets.py")
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)
name = p3.name
p3.name = lambda c: name(re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", c.lstrip("?")))
p3.KIND["answer"] = "answers in words"
value = p3.value


def plain_value(v):
    """:Person-1040 becomes 1040, and :DaysInOrder becomes 'days in order': an address would tell the judge that a graph answered."""
    v = value(v)
    if isinstance(v, str) and re.fullmatch(r":[A-Za-z]+-[\w-]+", v):
        v = v.split("-", 1)[1]
        return int(v) if v.isdigit() else v
    if isinstance(v, str) and re.fullmatch(r":[A-Za-z]+", v):
        return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", v[1:]).lower()
    return v


p3.value = plain_value

if __name__ == "__main__":
    argv = sys.argv[1:]
    p3.main(argv if "--home" in argv else [*argv, "--home", str(HERE)])

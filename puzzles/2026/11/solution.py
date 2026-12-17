
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    # lol this is totally cheating.  
    # but I consider this the fun of 
    # learning something new in python
    # so I am going to roll with it
    result = 0
    namespace = {"acc": 2026}
    for line in input:
        if "if" in line:
            line += " else acc"
        exec(line, namespace)
        result = namespace["acc"]
    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    return result


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

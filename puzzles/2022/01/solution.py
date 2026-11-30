
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    c = 0
    h = 0
    for line in input:
        if line.isdigit():
            c += int(line)
            if (c > h): 
                h = c
        else:
            c = 0

    result = h
    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    c = 0
    l = []
    for line in input:
        if line.isdigit():
            c += int(line)
        else:
            l.append(c)
            c = 0

    if (c > 0):
        l.append(c)

    top = sorted(l, reverse=True)
    result = sum(top[0:3])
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

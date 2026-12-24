
import hashlib
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    for i in range(0, 10000000):
        line = input[0] + str(i)
        next = hashlib.md5(line.encode("utf-8")).hexdigest()
        if next.startswith("00000"):
            return i
        
    return None


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    for i in range(0, 100000000):
        line = input[0] + str(i)
        next = hashlib.md5(line.encode("utf-8")).hexdigest()
        if next.startswith("000000"):
            return i


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

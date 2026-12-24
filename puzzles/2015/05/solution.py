
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

def has_vowel(line: str):
    vcount = 0
    for v in 'aeiou':
        vcount += line.count(v)
        if vcount >= 3:
            return True
    return False

def has_double(line: str):
    for l in 'abcdefghijklmnopqrstuvwxyz':
        if l+l in line:
            return True
    return False

def has_forbidden(line: str):
    for x in ['ab', 'cd', 'pq', 'xy']:
        if x in line:
            return True

def has_double_no_overlap(line: str):
    ls = 'abcdefghijklmnopqrstuvwxyz'
    for x in ls:
        for y in ls:
            if line.count(x + y) >= 2:
                return True

    return False

def has_repeat(line: str):
    for i in range(2, len(line)):
        if line[i] == line[i - 2]:
            return True

    return False



@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    for line in input:
        if has_double(line) and has_vowel(line) and not has_forbidden(line):
            result += 1

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    for line in input:
        if has_repeat(line) and has_double_no_overlap(line):
            result += 1
    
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

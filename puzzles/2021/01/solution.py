
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    count = 0
    m = []
    for line in input:
        d = int(line)
        if (count > 0 and d > int(m[count - 1])):
            result += 1    

        m.append(d)
        count += 1
        

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0
    count = 0
    m = []
    for line in input:
        d = int(line)
        if (count > 0):
            m[count - 1] += d
        if (count > 1):
            m[count - 2] += d
        count += 1
        m.append(d)
    count = 0

    #print(m)
    ws = []
    for w in m[0:len(m) - 2]:
        #print(w)
        if (count > 0 and w > int(ws[count - 1])):
            result += 1    

        ws.append(w)
        count += 1
        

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

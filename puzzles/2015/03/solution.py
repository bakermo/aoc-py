
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


dirMap = {
    '>': utils.Direction.RIGHT,
    '<': utils.Direction.LEFT,
    '^': utils.Direction.UP,
    'v': utils.Direction.DOWN
}


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    current = (0, 0)
    seen = set()
    seen.add(current)
    for d in input[0]:
        r, c = current
        n = utils.get_next_pos(r, c, dirMap[d])
        seen.add(n)
        current = n
    result = len(seen)

    return result

def process(line: str, startIndex: int):
    current = (0, 0)
    seen = set()
    seen.add(current)
    for i in range(startIndex, len(line), 2):
        d = line[i]
        r, c = current
        n = utils.get_next_pos(r, c, dirMap[d])
        seen.add(n)
        current = n
    return seen


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    line = input[0]
    seen = process(line, 0)
    seen2 = process(line, 1)
    result = len(seen | seen2)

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

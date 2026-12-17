
from collections import deque
import math
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


def process_bot(grid: Sequence[Sequence[str]], startRow: int, startCol: int):
    # currentRow = startRow
    # currentCol = startCol

    q = deque()
    q.append((startRow, startCol, 0))
    seen = set()

    while q:

        current = q.pop()
        row, col, count = current
        seen.add((row, col))

        if grid[row][col] == 'S':
            return count

        for d in [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.RIGHT, utils.Direction.LEFT]:
            r, c = utils.get_next_pos(row, col, d)
            #print(r, c, grid[r][c], d)
            if utils.is_in_bounds(grid, r, c) and grid[r][c] != '#' and (r, c) not in seen:
                q.append((r, c, count + 1))

    return None


def process_region(grid: Sequence[Sequence[str]]):
    bots = []
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '@':
                bots.append((row, col))

    print(f"bots: {len(bots)}")
    results = []
    for b in bots:
        r, c = b
        x = process_bot(grid, r, c)
        results.append(x)
        
    print(results)
    return sum(results)


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 1

    regions = utils.get_multiple_grids(input)

    for r in regions:
        utils.print_grid(r)
        result *= process_region(r)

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

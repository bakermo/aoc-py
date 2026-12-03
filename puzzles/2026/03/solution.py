
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence



@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    grid = utils.get_grid(input)
    #utils.print_grid(grid)
    result = 0

    for row in range(0, len(grid)):
        for column in range(0, len(grid[0])):
            if grid[row][column] == "#":
                for nextCol in range(column + 1, len(grid[0])):
                    if not utils.is_in_bounds(grid, row, nextCol):
                        break;
                    if grid[row][nextCol] == "#":
                        # we found a potential corner
                        dist = nextCol - column
                        nextRow = row + dist
                       
                        if (utils.is_in_bounds(grid, nextRow, column) 
                            and utils.is_in_bounds(grid, nextRow, nextCol) 
                            and grid[nextRow][column] == '#'
                            and grid[nextRow][nextCol] == '#'):
                            # then we have a square
                            result += 1
    return result

def match_found(grid, row, col):
    return utils.is_in_bounds(grid, row, col) and grid[row][col] == '#'

@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    grid = utils.get_grid(input)
    #utils.print_grid(grid)
    result = 0

    # this is very inefficient...probably O(n^4)? 
    # will come back later and study a more optimal solution
    for row in range(0, len(grid)):
        for column in range(0, len(grid[0])):
            if grid[row][column] == "#":
                # we still follow strategy of working down and to the right
                for nextRow in range(row, len(grid)):
                    for nextCol in range(column + 1, len(grid[0])):
                        if not utils.is_in_bounds(grid, nextRow, nextCol):
                            break;
                        if match_found(grid, nextRow, nextCol):
                            run = nextCol - column
                            rise = nextRow - row

                            # because we rotate now, to find the 
                            # next row/column we actually flip
                            # the rise and the run to calculate the 
                            # next possible corner
                            rightRow = nextRow + run
                            rightCol = nextCol - rise
                            leftRow = row + run
                            leftCol = column - rise

                            if (match_found(grid, rightRow, rightCol) and
                                match_found(grid, leftRow, leftCol)):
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

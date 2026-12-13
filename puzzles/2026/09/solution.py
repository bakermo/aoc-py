
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence
from enum import Enum

def estimate_time(grid: Sequence[Sequence[str]]):
    time = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            factor = (1 + row) + (1000 * col)
            pos = grid[row][col]
            shape = 0
            match pos:
                case '|':
                    shape = 2
                case '-':
                    shape = 3
                case 'F':
                    shape = 5
                case '7':
                    shape = 7
                case 'L':
                    shape = 11
                case 'J':
                    shape = 13
                
            time += (shape * factor)
    return time

def dead_end(grid: Sequence[Sequence[str]], row: int, col: int):
    return not utils.is_in_bounds(grid, row, col) or grid[row][col] == '#'

def makes_connection(grid:Sequence[Sequence[str]], currentRow: int, currentCol: int, direction: utils.Direction, shape: str):
    nextRow, nextCol = get_adjacent(grid, currentRow, currentCol, direction);

    if dead_end(grid, nextRow, nextCol):
        return ()

    return grid[nextRow][nextCol] in connects_with(direction, shape)

def could_fit(grid:Sequence[Sequence[str]], currentRow: int, currentCol: int, direction: utils.Direction, shape: str):
    nextRow, nextCol = get_adjacent(grid, currentRow, currentCol, direction);
    return (not dead_end(grid, nextRow, nextCol) and
        (makes_connection(grid, currentRow, currentCol, direction, shape) or grid[nextRow][nextCol] == '.'))

def get_adjacent(grid:Sequence[Sequence[str]], currentRow: int, currentCol: int, direction: utils.Direction):
    nextRow = currentRow
    nextCol = currentCol
    if direction == utils.Direction.UP:
        nextRow = nextRow - 1
    elif direction == utils.Direction.DOWN:
        nextRow = nextRow + 1
    elif direction == utils.Direction.LEFT:
        nextCol = nextCol - 1
    elif direction == utils.Direction.RIGHT:
        nextCol = nextCol + 1

    return(nextRow, nextCol)

def connects_with(direction: utils.Direction, shape: str):
    # these are shapes we can connect to 
    # if they are below us
    if direction == utils.Direction.DOWN:
       if shape in {'F', '|', '7'}:
           return set(['L', '|', 'J'])

    # these are shapes we can connect to 
    # if they are above us
    if direction == utils.Direction.UP:
        if shape in {'L', '|', 'J'}:
            return set(['F', '|', '7'])

    # these are shapes we can connect to 
    # if they are right of us
    if direction == utils.Direction.RIGHT:
        if shape in {'F', '-', 'L'}:
            return set(['J', '-', '7'])

    # these are shapes we can connect to 
    # if they are lef    of us
    if direction == utils.Direction.LEFT:
        if shape in {'J', '-', '7'}:
            return set(['F', '-', 'L'])

    return set()

def deduce(grid: Sequence[Sequence[str]], row: int, col: int):
    if grid[row][col] != '.':
        return grid[row][col] # we can't do anything with this

    shapes = {
        'F': (utils.Direction.RIGHT, utils.Direction.DOWN),
        '-': (utils.Direction.LEFT, utils.Direction.RIGHT),
        '7': (utils.Direction.LEFT, utils.Direction.DOWN),
        'L': (utils.Direction.UP, utils.Direction.RIGHT),
        '|': (utils.Direction.UP, utils.Direction.DOWN),
        'J': (utils.Direction.UP, utils.Direction.LEFT)
    }

    deduced = False
    possibilities = set()
    for shape in shapes.keys():
        dirA = shapes[shape][0]
        dirB = shapes[shape][1]
        a_connects = makes_connection(grid, row, col, dirA, shape)
        b_connects = makes_connection(grid, row, col, dirB, shape)
        a_could_fit = could_fit(grid, row, col, dirA, shape)
        b_could_fit = could_fit(grid, row, col, dirB, shape)
        if a_connects and b_connects:
            deduced = True
            grid[row][col] = shape
            break;
        elif a_connects and b_could_fit:
            possibilities.add(shape)
        elif b_connects and a_could_fit:
            possibilities.add(shape)
        elif a_could_fit and b_could_fit:
            possibilities.add(shape)
 
    if len(possibilities) == 1 and not deduced:
        grid[row][col] = next(iter(possibilities))

    # we can't deduce anything so return what is there
    return grid[row][col]

                
@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    grid = utils.get_grid(input)
    utils.print_grid(grid)

    undetermined = set()
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '.':
                undetermined.add((row, col))

    iterations = 0
    while True:
        iterations += 1
        current_estimate = estimate_time(grid)
        determined = set()
        for row, col in undetermined:
            d = deduce(grid, row, col)
            grid[row][col] = d
            if d != '.':
                determined.add((row, col))

        last_estimate = estimate_time(grid)
        undetermined -= determined
        if current_estimate == last_estimate:
            break;



    utils.print_grid(grid)

    result = estimate_time(grid)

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

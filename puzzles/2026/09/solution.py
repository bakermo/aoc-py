
import builtins
from collections import deque
import copy
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

shapes = {
    'F': (utils.Direction.RIGHT, utils.Direction.DOWN),
    '-': (utils.Direction.LEFT, utils.Direction.RIGHT),
    '7': (utils.Direction.LEFT, utils.Direction.DOWN),
    'L': (utils.Direction.UP, utils.Direction.RIGHT),
    '|': (utils.Direction.UP, utils.Direction.DOWN),
    'J': (utils.Direction.UP, utils.Direction.LEFT)
}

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
    nextRow, nextCol = get_adjacent(grid, currentRow, currentCol, direction)

    if dead_end(grid, nextRow, nextCol):
        return False

    return grid[nextRow][nextCol] in connects_with(direction, shape)

def makes_block(grid:Sequence[Sequence[str]], currentRow: int, currentCol: int, shape: str):
    directions = [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.LEFT, utils.Direction.RIGHT]
    for dir in directions:
        nextRow, nextCol = get_adjacent(grid, currentRow, currentCol, dir)
        if dead_end(grid, nextRow, nextCol):
            continue

        if grid[nextRow][nextCol] in blocks_shape(dir, shape):
            return True

    return False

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

def connects_with(direction: utils.Direction, ourshape: str):
    # if they are below us
    if direction == utils.Direction.DOWN:
       if ourshape in {'F', '|', '7'}:
           # these are shapes we can connect to
           return set(['L', '|', 'J'])

    # if they are above us
    if direction == utils.Direction.UP:
        if ourshape in {'L', '|', 'J'}:
            # these are shapes we can connect to
            return set(['F', '|', '7'])

    # if they are right of us
    if direction == utils.Direction.RIGHT:
        if ourshape in {'F', '-', 'L'}:
            # these are shapes we can connect to
            return set(['J', '-', '7'])

    # if they are left of us
    if direction == utils.Direction.LEFT:
        if ourshape in {'J', '-', '7'}:
            # these are shapes we can connect to
            return set(['F', '-', 'L'])

    return set()

def blocks_shape(direction: utils.Direction, ourshape: str):
    # if they are below us
    if direction == utils.Direction.DOWN:
        if ourshape in {'L', '-', 'J'}:
            # these are the shapes that we block
            return set(['L', '|', 'J'])

    # if they are above us
    if direction == utils.Direction.UP:
        if ourshape in {'F', '-', '7'}:
            # these are the shapes that we block
            return set(['F', '|', '7'])

    # if they are right of us
    if direction == utils.Direction.RIGHT:
        if ourshape in {'7', '|', 'J'}:
            # these are the shapes that we block
            return set(['7', '-', 'J'])

    # if they are left of us
    if direction == utils.Direction.LEFT:
        if ourshape in {'F', '|', 'L'}:
            # these are the shapes that we block
            return set(['F', '-', 'L'])

    return set()


def deduce(grid: Sequence[Sequence[str]], row: int, col: int):
    if grid[row][col] != '.':
        return (False, [])# we can't do anything with this

    #deduced = False
    possibilities = []
    for shape in shapes.keys():
        if makes_block(grid, row, col, shape):
            continue

        dirA = shapes[shape][0]
        dirB = shapes[shape][1]
        a_connects = makes_connection(grid, row, col, dirA, shape)
        b_connects = makes_connection(grid, row, col, dirB, shape)
        a_could_fit = could_fit(grid, row, col, dirA, shape)
        b_could_fit = could_fit(grid, row, col, dirB, shape)

        if a_connects and b_connects:
            #deduced = True
            return (True, [shape]) #grid[row][col] = shape
            #break;
        elif a_connects and b_could_fit:
            possibilities.append(shape)
        elif b_connects and a_could_fit:
            possibilities.append(shape)
        elif a_could_fit and b_could_fit:
            possibilities.append(shape)

    if len(possibilities) == 1:
        return (True, possibilities)

    if len(possibilities) > 1:
        return (False, possibilities)

    # we can't deduce anything so return what is there
    return (False, [])

def eliminated(grid: Sequence[Sequence[str]], row: int, col:int, shape: str, validPathLength: int):
    dirA, dirB = shapes[shape]
    xa = get_adjacent(grid, row, col, dirA)
    xb = get_adjacent(grid, row, col, dirB)
    if dead_end(grid, xa[0], xa[1]) or dead_end(grid, xb[0], xb[1]):
        # we shouldn't get to this case
        # but if either direction would dead-end us
        # then it can't create a valid circuit
        return True
    else:
        clone = copy.deepcopy(grid)
        clone[row][col] = shape
        #print("cloned")
        for n in [xa, xb]:
            r, c = n
            #if n in undetermined:
            if clone[r][c] == '.':
                # we look forward one node in the next direction
                d, s  = deduce(clone, r, c)
                if d:
                    # if that look ahead node has exactly 1 option,
                    # meaning our last choice here would force the next one,
                    # then we should check if this creates an invalid 
                    # smaller loop
                    clone[r][c] = s[0]
                    #print(f"deduced {n}")
                    p, isLoop = walkpath(clone, row, col, dirB)
                    # utils.print_grid(clone)
                    #builtins.input("continue...")
                    if isLoop and p < validPathLength:
                        # this is NOT a possibility, so it MUST be the other one
                        #print("this case hit!")
                        return True
    return False

def build_deduced_grid_V2(input:Sequence[str]):
    grid = utils.get_grid(input)
    #utils.print_grid(grid)
    undetermined = set()
    obstacleCount = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '.':
                undetermined.add((row, col))
            if grid[row][col] == '#':
                obstacleCount += 1

    expectedPathLength = (len(grid) * len(grid[0])) - obstacleCount
    print(f"v2, expected path length: {expectedPathLength}")

    # For speed, we want to only check things that 
    # we know only have a single valid choice off the bat
    onlySureChoices = True
    while True:
        current_estimate = estimate_time(grid)
        determined = set()
        for row, col in undetermined:
            deduced, possibilities = deduce(grid, row, col)
            if deduced:
                grid[row][col] = possibilities[0]
                determined.add((row, col))
            elif len(possibilities) == 2 and not onlySureChoices:
                # we only want to consider cases that have 2 possibilities,
                # with the hope that if we can eliminate one, then the
                # other one MUST be it.
                # anything more than 2 is better trying to prune on further iterations
                x, y = possibilities
                if eliminated(grid, row, col, x, expectedPathLength):
                    grid[row][col] = y
                    determined.add((row, col))
                    #onlySureChoices = True 
                elif eliminated(grid, row, col, y, expectedPathLength):
                    grid[row][col] = x
                    determined.add((row, col))
                    #onlySureChoices = True

        last_estimate = estimate_time(grid)
        undetermined -= determined
        if current_estimate == last_estimate:
            print(onlySureChoices)
            if onlySureChoices:
                # we've ran out of single valid choices
                # we can determine, so now we can process 
                # more possibilities
                onlySureChoices = False
            else:
                break;

    return grid

def build_deduced_grid(input:Sequence[str]):
    grid = utils.get_grid(input)
    #utils.print_grid(grid)

    undetermined = set()
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '.':
                undetermined.add((row, col))

    while True:
        current_estimate = estimate_time(grid)
        determined = set()
        for row, col in undetermined:
            deduced, possibilities = deduce(grid, row, col)
            if deduced:
                grid[row][col] = possibilities[0]
                #if d != '.':
                determined.add((row, col))

        last_estimate = estimate_time(grid)
        undetermined -= determined
        if current_estimate == last_estimate:
            break;

    return grid

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):

    grid = build_deduced_grid(input)
    utils.print_grid(grid)

    result = estimate_time(grid)

    return result

def get_start(grid: Sequence[Sequence[str]]):
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] in shapes.keys():
                return (row, col)

def reorient(direction: utils.Direction):
    # if the last direction was...
    # ...then on next move, we "came from"
    # TODO: change this to math/modulo and put in utils
    match direction:
        case utils.Direction.RIGHT:
            return utils.Direction.LEFT
        case utils.Direction.LEFT:
            return utils.Direction.RIGHT
        case utils.Direction.UP:
            return utils.Direction.DOWN
        case utils.Direction.DOWN:
            return utils.Direction.UP

def walkpath(grid: Sequence[Sequence[str]], startRow: int, startCol: int, startDir: utils.Direction):
    seen = set()
    currentDir = startDir
    currentRow = startRow
    currentCol = startCol
    while True:
        seen.add((currentRow, currentCol, grid[currentRow][currentCol]))
        nextRow, nextCol = get_adjacent(grid, currentRow, currentCol, currentDir)

        if dead_end(grid, nextRow, nextCol) or grid[nextRow][nextCol] == '.':
            #print(seen)
            return (len(seen), False)

        if (nextRow, nextCol, grid[nextRow][nextCol]) in seen:
            #print(seen)
            return (len(seen), True)

        currentRow = nextRow
        currentCol = nextCol
        dirA, dirB = shapes[grid[nextRow][nextCol]]
        currentDir = dirB if currentDir == reorient(dirA) else dirA


def part_two_dfs(input: Sequence[str]):
    result = 0

    grid = build_deduced_grid(input)
    # it doesn't really matter where we start,
    # so long as its not an '#' or '.'
    # I bet most start at (0, 0) making this moot

    damaged_count = 0
    for r in range(0, len(grid)):
        for c in range(0, len(grid[0])):
            if grid[r][c] == '.':
                damaged_count += 1

    startrow, startcol = get_start(grid)
    starting_grid = grid
    startShape = grid[startrow][startcol]

    utils.print_grid(grid)
    stack = deque()
    visited = set()
    start_estimate = estimate_time(grid)
    stack.append((startrow, startcol, startShape, shapes[startShape][0], starting_grid, start_estimate))


    gridSize = len(grid) * len(grid[0])
    obstacleCount = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '#':
                obstacleCount += 1

    expectedPathSize = gridSize - obstacleCount

    print(f"expected path size: {expectedPathSize}")

    excluded = set()
    while stack:
        next = stack.pop()

        row, col, shape, last_dir, current_grid, estimated = next
        visited.add((row, col, shape, last_dir, estimated))
        #print(shape)
        pathLength, isLoop = walkpath(current_grid, row, col, shapes[shape][0])
        if isLoop and pathLength < expectedPathSize:
            print("hit")
            excluded.add((row, col, shape))
            continue

        print(f"PL: {pathLength} expected: {expectedPathSize}")

        #print(len(excluded))
        # if isLoop:
        #     print(f"pathLength {pathLength} isLoop: {isLoop}")
        #     continue

        #memo[(row, col, shape)] = estimated
        #print(f"visited row {row} col {col} shape {shape} last_dir {last_dir} repaired {repaired_count} pathL: {len(path)} visited: {len(visited)} estimated {estimated}\n")
        #utils.print_grid(current_grid)
        #builtins.input("wait ...")

        if pathLength == expectedPathSize and isLoop:
            utils.print_grid(current_grid)
            return estimate_time(current_grid)

        # ex: if we "moved right" last move
        # then we "came from" the left on this one
        reoriented = reorient(last_dir)

        dirA, dirB = shapes[shape]
        nextDir = dirB if dirA == reoriented else dirA
        nextRow, nextCol = get_adjacent(current_grid, row, col, nextDir)
        if not dead_end(current_grid, nextRow, nextCol):
            if current_grid[nextRow][nextCol] == '.':
                for nextShape in shapes.keys():
                    if (nextRow, nextCol, shape) in excluded:
                        continue
                    # we have to make a connection, or its not a possibility
                    # if our directions matched, then we made a connection
                    if (makes_connection(current_grid, nextRow, nextCol, reorient(nextDir), nextShape)
                        and could_fit(current_grid, nextRow, nextCol, shapes[nextShape][0], nextShape)
                        and could_fit(current_grid, nextRow, nextCol, shapes[nextShape][1], nextShape)
                        and not makes_block(current_grid, nextRow, nextCol, nextShape)
                        ):
                        #print(f"could fit: nextRow {nextRow}, nextCol {nextCol} shape {nextShape} came from: {reoriented} dirs: {shapes[nextShape][0]}{shapes[nextShape][1]}")

                        clone_grid = copy.deepcopy(current_grid)
                        clone_grid[nextRow][nextCol] = nextShape
                        estimated = estimate_time(clone_grid)
                        if (nextRow, nextCol, nextShape, nextDir, estimated) not in visited:
                            stack.append((nextRow, nextCol, nextShape, nextDir, clone_grid, estimated))
            else:
                nextShape = current_grid[nextRow][nextCol]
                clone_grid = copy.deepcopy(current_grid)
                estimated = estimate_time(clone_grid)
                next = (nextRow, nextCol, nextShape, nextDir, clone_grid, estimated)
                if (nextRow, nextCol, nextShape, nextDir, estimated) not in visited:
                    stack.append(next)
    return result



@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
   # this solution takes about 6 seconds. 
   # it's shitty, but more efficient than DFS
#    grid = build_deduced_grid_V2(input)

#    utils.print_grid(grid)

#    result = estimate_time(grid)
#    return result

   # I originally attempted a DFS and it got uglier the more days I spent trying to
   # tweak it. Its another one of those heat death of the universe problems.
   # I may come back and see if there is a clever way to memoize it, or prune branches
   # that I know are dead. I couldn't get there though
   return part_two_dfs(input)


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

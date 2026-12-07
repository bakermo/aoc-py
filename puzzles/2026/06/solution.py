
import math
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence
from collections import defaultdict, deque


def find_center(input: Sequence[str]):
    lights = defaultdict(set)
    for line in input:
        (light, wire) = line.split('-')
        connections = wire.split(',')
        for c in connections:
            lights[light].add(c)
            lights[c].add(light)

    #print(lights)

    q = deque()
    while len(lights) > 1:
        for light, connections in ((l, c) for l, c in lights.items() if len(c) > 0 and len(c) < 4):
            q.append(light)

        while q:
            light = q.popleft()
            remove_light(lights, light)

    #print(lights)
    return next(iter(lights))

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    return find_center(input)

def remove_light(lights: defaultdict[set], a: str):
    for c in lights[a]:
        lights[c].remove(a)

    del[lights[a]]

def build_grid(lights: defaultdict[set]):
    square = math.sqrt(len(lights))
    row = "." * int(square)
    rows = []
    for c in range(0, int(square)):
        rows.append(row)

    return utils.get_grid(rows)

def find_center_coordinate(lights: defaultdict[set]):
    square = int(math.sqrt(len(lights)))
    return (square // 2, square // 2)

def find_target(key: str, grid: Sequence[Sequence[str]]):
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == key:
                return (row, col)

@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    lights = defaultdict(set)
    for line in input:
        (light, wire) = line.split('-')
        connections = wire.split(',')
        for c in connections:
            lights[light].add(c)
            lights[c].add(light)

    grid = build_grid(lights)

    corners = {l: c for l, c in lights.items() if len(c) == 2}
    edges = {l: c for l, c in lights.items() if len(c) == 3}

    # pick any corner to start with
    currentId = next(iter(corners))
    currentPos = utils.Position(0, 0)
    direction = utils.Direction.UP
    seen = set()

    while currentId not in seen:
        # fill edges and corners first
        grid[currentPos.row][currentPos.col] = currentId
        seen.add(currentId)

        currentLight = lights[currentId]
        
        if len(currentLight) == 2:
            # this is a corner
            direction = utils.turn_right(direction)
            for c in lights[currentId]:
                # grab either of the 2
                # that we haven't already placed
                if c not in seen:
                    currentId = c
                    break

        elif len(currentLight) == 3:
            # this is an edge
            for c in lights[currentId]:
                if c not in seen:
                    # grab only a corner or edge
                    # that we haven't seen
                    # skip interiors
                    if c in corners or c in edges:
                        currentId = c
                        break
                
        currentPos = utils.get_next_pos(currentPos.row, currentPos.col, direction)

    for row in range(1, len(grid) - 1):
        for col in range(1, len(grid[0]) - 1):
            # now we fill in the middle
            up = grid[row - 1][col]
            left = grid[row][col - 1]
            common = lights[up] & lights[left]
            # there will only be 2 in common between 
            # the on above and left of us
            # up and left diagonally will be the one
            # we've already seen. the only remaining is the one we place
            a, b = common
            if a not in seen:
                grid[row][col] = a
                seen.add(a)
            else:
                grid[row][col] = b
                seen.add(b)

    #utils.print_grid(grid)

    intendedTargets = dict()
    intendedTargets['1'] = (11, 20) if is_test else (47, 30)
    intendedTargets['2'] = (10, 22) if is_test else (29, 59)
    intendedTargets['3'] = (12, 20) if is_test else (56, 35)

    print(intendedTargets)
    count = 0
    found = False   
    while not found and count <= 16:
        count += 1
        # print(count)
        # print(f"intended: {intendedTargets['1']} actual: {find_target('1', grid)}")
        # print(f"intended: {intendedTargets['2']} actual: {find_target('2', grid)}")
        # print(f"intended: {intendedTargets['3']} actual: {find_target('3', grid)}")

        ax, ay = intendedTargets['1'];
        bx, by = intendedTargets['2'];
        cx, cy = intendedTargets['3'];

        a2x, a2y = find_target('1', grid)
        b2x, b2y = find_target('2', grid)
        c2x, c2y = find_target('3', grid)

        if (a2x - b2x == ax - bx and
            a2y - b2y == ay - by and
            b2x - c2x == bx - cx and
            b2y - c2y == by - cy and
            a2x - c2x == ax - cx and
            a2y - c2y == ay - cy):
            # this is dumb as hell. but apparently
            # this input isn't just rotated, its shifted too
            # so comparing the distances gets us the direction. 
            # if we are facing the same direciton, we still need
            # an offset to shift it x and y
            found = True
            xOffset = ax - a2x
            yOffset = ay - a2y
            targetx, targety = find_target('7' if is_test else '2026', grid)
            result = (targetx + xOffset, targety + yOffset)
        else:
            if count == 4:
                grid = utils.flip_up_down(grid)
            else:
                grid = utils.rotate_cw(grid)
    #utils.print_grid(grid)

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

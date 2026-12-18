
from collections import deque
import heapq
import math
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


def calc_dist(grid: Sequence[Sequence[str]], startRow: int, startCol: int, cache):
    if (startRow, startCol) in cache:
        return cache[startRow][startCol]
    q = deque()
    path = [(startRow, startCol)]
    q.append((startRow, startCol, 0, tuple(path)))
    seen = set()

    while q:

        current = q.pop()
        row, col, count, path = current
        seen.add((row, col))

        if grid[row][col] == 'S':
            for i in range(count, 0):
                r, c = path[i]
                cache[(r, c)] = i
            #print(path)
            return count

        for d in [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.RIGHT, utils.Direction.LEFT]:
            r, c = utils.get_next_pos(row, col, d)
            #print(r, c, grid[r][c], d)
            if utils.is_in_bounds(grid, r, c) and grid[r][c] != '#' and (r, c) not in seen:
                q.append((r, c, count + 1, tuple(path + (row, col))))

    return 0

def navigate(grid: Sequence[Sequence[str]]):
    seen = set()
    bots = []
    targets = []

    dist_cache = dict()

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == '@':
                bots.append((row, col))
                dist_cache[(row, col)] = calc_dist(grid, row, col, dist_cache)
            if grid[row][col] == 'S':
                targets.append((row, col))
            if grid[row][col] == '.':
                dist_cache[(row, col)] = calc_dist(grid, row, col, dist_cache)
                #seen.add((row, col, None))
    ds = []
    for b in bots:
        # dist = calc_dist(grid, b[0], b[1])
        # dist_cache[(b[0], b[1])] = dist
        dist = dist_cache[(b[0], b[1])]
        ds.append(dist)

    pq = []
    heapq.heappush(pq, (max(ds), 0, tuple(bots), ''))
    seen.add(tuple(bots))

    dirsMap = {
        'R': utils.Direction.RIGHT,
        'L': utils.Direction.LEFT,
        'U': utils.Direction.UP,
        'D': utils.Direction.DOWN
    }
    
    while pq:
        currentCost, moves, bots, path = heapq.heappop(pq)
        
        found = True
        for b in bots:
            if b not in targets:
                found = False
        if found:
            print(path)
            return moves
        
        for d in dirsMap.keys(): 
            distances = []
            newBots = []
            for b in range(len(bots)):
                r, c = bots[b]
                npr, npc = utils.get_next_pos(r, c, dirsMap[d])
                
                x, y = (npr, npc) if utils.is_in_bounds(grid, npr, npc) and grid[npr][npc] != '#' else (r, c)
                if (x, y) not in dist_cache:
                    dist_cache[(x, y)] = calc_dist(grid, x, y, dist_cache)

                dist = dist_cache[(x, y)]
                distances.append(dist)
                newBots.append((x, y))
            newCost = max(distances)
            nextState = tuple(newBots)
            if nextState not in seen:
                seen.add(nextState)
                nextMoves = moves + 1
                heapq.heappush(pq, (nextMoves + newCost, nextMoves, nextState, path + d))

    return moves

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
        x = calc_dist(grid, r, c)
        results.append(x)
        
    print(results)
    return sum(results)

def simulate_board(grid: Sequence[Sequence[str]], instructions: str):
    bots = []
    shelters = []
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '@':
                bots.append((row, col))
            elif grid[row][col] == 'S':
                shelters.append((row, col))

    print(bots)
    print(shelters)

    dirsMap = {
        'R': utils.Direction.RIGHT,
        'L': utils.Direction.LEFT,
        'U': utils.Direction.UP,
        'D': utils.Direction.DOWN
    }

    distances = []
    for b in range(len(bots)):
        r, c = bots[b]
        distances.append(calc_dist(grid, r, c))

    print(f"starting distances: {distances} sum: {sum(distances)} max: {max(distances)} avg: {sum(distances) / len(distances)}")
    utils.print_grid_color(grid)
    __builtins__.input("continue?")


    moves = 0;
    for i in instructions:
        moves += 1
        distances = []

        for b in range(len(bots)):
            r, c = bots[b]

            nr, nc = utils.get_next_pos(r, c, dirsMap[i])
            if utils.is_in_bounds(grid, nr, nc) and grid[nr][nc] != '#':
                grid[nr][nc] = '@'
                grid[r][c] = '.'
                bots[b] = (nr, nc)

            br, bc = bots[b]
            distances.append(calc_dist(grid, br, bc))

        print(f"distances after instruction '{i}' : {distances} sum: {sum(distances)} max: {max(distances)} avg: {sum(distances) / len(distances)} moves: {moves}")
        utils.print_grid_color(grid)
        __builtins__.input("continue?")
    print(instructions)

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 1

    regions = utils.get_multiple_grids(input)

    # this is just a BFS, but I was proud to be 
    # able to recognize the problem as a BFS and 
    # muddle my way through one in about 30 mins 
    # from memory
    for r in regions:
        utils.print_grid_color(r)
        result *= process_region(r)

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 1

    regions = utils.get_multiple_grids(input)
    # simulate_board(regions[0], "RRRRDLLLLDDDDRRUURRDD")
    # simulate_board(regions[1], "DDRRRRDDLLDRDRRR")
    # simulate_board(regions[2], "RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD")

    # this is a bit slow, takes 7 to 8 seconds even with caching
    # on the actual input. this is acceptable but I'd like to come 
    # back and see if I can do better

    # I had to brush up on my A* for this and get some hints
    # on what was wrong with my algorithm
    for r in regions:
        #r = regions[1]
        rr = navigate(r)
        print(f"board cost: {rr}")
        result *= rr


    return result


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

#part_one(input)

part_two(input)

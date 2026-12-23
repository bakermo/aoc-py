
from collections import deque
import copy
import heapq
from itertools import groupby
import math
import re
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

def get_room_boards(lines: Sequence[str]) -> dict[str, tuple[Grid, Grid]]:
    blocks = [
        [row.strip() for row in group]
        for has_content, group in groupby(lines, key=lambda line: bool(line.strip()))
        if has_content
    ]
    
    rooms = {}
    for i in range(0, len(blocks), 3):
        label = blocks[i][0]
        match = re.search(r'"([^"]*)"', label)
        room_key = match.group(1) if match else label.rstrip(':')
        
        recursive = [list(row) for row in blocks[i + 1]]
        mundane = [list(row) for row in blocks[i + 2]]
        
        rooms[room_key] = (recursive, mundane)
        
    return rooms

def calc_path(grid: Sequence[Sequence[str]], startRow: int, startCol: int, targetRow: int, targetCol: int):
    q = deque()
    q.append((startRow, startCol, 0, [(startRow, startCol)]))
    seen = set()

    while q:

        current = q.popleft()
        row, col, count, path = current
        seen.add((row, col))

        if row == targetRow and col == targetCol:
            return count + 1, path

        for d in [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.RIGHT, utils.Direction.LEFT]:
            r, c = utils.get_next_pos(row, col, d)
            #print(r, c, grid[r][c], d)
            if utils.is_in_bounds(grid, r, c) and grid[r][c] != '#' and (r, c) not in seen:
                q.append((r, c, count + 1, path + [(r, c)]))

    return 0, []

def dijkstra_recursive_map(rgrid: Sequence[Sequence[str]], startDir, targetDir, mundane_costs, key):
    rows = len(rgrid)
    cols = len(rgrid[0])
    #nodes = [(0, cols // 2), (rows - 1, cols // 2), (rows // 2, 0), (rows // 2, cols - 1)]
    # for row in range(rows):
    #     for col in range(cols):
    #         dist[(row, col)] = math.inf
    
    #LEFT, RIGHT, DOWN, UP
    # it can't be all of these
    # if we start from the top, it can't be the top again
    dirsMap = {
        utils.Direction.LEFT: (rows // 2, 0),
        utils.Direction.RIGHT: (rows // 2, cols - 1),
        utils.Direction.UP: (0, cols // 2),
        utils.Direction.DOWN: (rows - 1, cols // 2)
    }

    start = dirsMap[startDir]
    target = dirsMap[targetDir]

    dist = {(start, startDir): 0}


    pq = [(0, start, startDir, [start, 0])]

    while pq:
        cost, u, d, path = heapq.heappop(pq)
        r, c = u
        if (r, c) == target:
        #if (r, c) in targets:

            #print(f"recursive path for map {key} ({startDir.name}, {targetDir.name}): {path} cost {cost}")
            return (cost, path)# + 1
            #return cost

        if cost > dist.get((u, d), math.inf):
            continue

        directions = [utils.Direction.DOWN, utils.Direction.UP, utils.Direction.LEFT, utils.Direction.RIGHT]
        for dir in directions:
            v = utils.get_next_pos(r, c, dir)
            nr, nc = v
            if utils.is_in_bounds(rgrid, nr, nc): #and grid[nr][nc] != '#':# and grid[nr][nc] != '9':
                nkey = rgrid[r][c] # TODO: handle ones we KNOW have 0 paths
                map = mundane_costs[nkey]
                if (d, dir) in map:
                    #new_cost = cost + 1
                    next_cost = map[(d, dir)][0] + 1
                    new_cost = cost + next_cost
                    next_incoming = reorient(dir)
                    state = (v, next_incoming)
                    if new_cost < dist.get(state, math.inf):
                        dist[state] = new_cost
                        heapq.heappush(pq, (new_cost, v, next_incoming, path + [(nr, nc), next_cost]))

    return math.inf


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

def recursive_dijkstra(rooms: dict[str, tuple], key, startDir, targetDir, depth, maxDepth, mundane_dist_map, recursive_dist_map, cache):
    recursive_grid = rooms[key][0]
    mundane_grid = rooms[key][1]
    rows = len(recursive_grid)
    cols = len(recursive_grid[0])

    dirsMap = {
        utils.Direction.LEFT: (rows // 2, 0),
        utils.Direction.RIGHT: (rows // 2, cols - 1),
        utils.Direction.UP: (0, cols // 2),
        utils.Direction.DOWN: (rows - 1, cols // 2)
    }

    start = dirsMap[startDir]
    target = dirsMap[targetDir]
    

    if depth == maxDepth:
        #return dijkstra(grid, target, distMap)
        #return dijkstra(mundane_grid, startDir, distMap, key)
        # if (startDir, targetDir) not in mundane_dist_map[key]:
        #     return math.inf
        # return mundane_dist_map[key][(startDir, targetDir)]
            if (startDir, targetDir) in recursive_dist_map[key]:
                cost, path = recursive_dist_map[key][(startDir, targetDir)]
                cache[(key, startDir, targetDir, depth)] = cost
                return (cost, path)
         
            # if (startDir, targetDir) not in recursive_dist_map[key]:
            #     cost = math.inf
            #     cache[(key, startDir, targetDir, depth)] = cost
            #     return (math.inf, [])
            # cost, path = recursive_dist_map[key][(startDir, targetDir)]
            # cache[(key, startDir, targetDir, depth)] = cost
            # return (cost, path)
    # start = (rows // 2, 0)
    # target = (rows // 2, cols - 1)
    dist = {(start, startDir): 0}


    pq = [(0, start, startDir, [(start, 0)], '')]
    # pq = []
    directions = [utils.Direction.DOWN, utils.Direction.UP, utils.Direction.LEFT, utils.Direction.RIGHT]
    # for pDir in directions:
    #     if (startDir, pDir) in recursive_dist_map[key]:
    #         startCost = recursive_dist_map[key][(startDir, targetDir)]
    #         pq.append((startCost, start, pDir, [(start, startCost)], ''))

    while pq:
        cost, u, d, path, keys = heapq.heappop(pq)
        #print(keys)

        r, c = u
        if (r, c) == target:
            tKey = recursive_grid[r][c]
            keys += tKey
            #print(f"{keys} {path}")
            if (d, targetDir) in recursive_dist_map[tKey]:
                #cost += recursive_dist_map[tKey][(d, targetDir)][0]
                cost += recursive_dijkstra(rooms, tKey, d, targetDir, depth + 1, maxDepth, mundane_dist_map, recursive_dist_map, cache)[0]# map[(d, dir)] + 1
            else:
                cost = math.inf
            cache[(key, startDir, targetDir, depth)] = cost

            #return (cost + recursive_dist_map[key][(startDir, targetDir)][0], path)
            return (cost, path)
            #[(2, 0), (2, 1), (2, 2), (3, 2), (3, 3), (2, 3), (2, 4)])


        if cost > dist.get((u, d), math.inf):
            continue

        for dir in directions:
            v = utils.get_next_pos(r, c, dir)
            nr, nc = v
            if utils.is_in_bounds(recursive_grid, nr, nc): # and recursive_grid[nr][nc] != '#':# and grid[nr][nc] != '9':
                nKey = recursive_grid[r][c] # TODO: handle ones we KNOW have 0 paths
                map = recursive_dist_map[nKey]
                if (d, dir) in map:

                    #new_cost = cost + recursive_dijkstra(rooms, key, target, depth + 1, maxDepth, distMap, cache) # map[(d, dir)] + 1
                    #cache[(key, depth)] = new_cost
                    cacheKey = (nKey, d, dir, depth + 1)
                    new_cost = math.inf
                    next_cost = math.inf
                    if cacheKey in cache:
                        next_cost = cache[cacheKey] + 1
                        new_cost = cost + next_cost
                    else:
                        #new_cost = cost + recursive_dijkstra(rooms, nKey, d, dir, depth + 1, maxDepth, mundane_dist_map, recursive_dist_map, cache) + 1# map[(d, dir)] + 1
                        next_cost = recursive_dijkstra(rooms, nKey, d, dir, depth + 1, maxDepth, mundane_dist_map, recursive_dist_map, cache)[0] + 1# map[(d, dir)] + 1
                        new_cost = cost + next_cost


                    next_incoming = reorient(dir)
                    state = (v, next_incoming)
                    if new_cost < dist.get(state, math.inf):
                        dist[state] = new_cost
                        heapq.heappush(pq, (new_cost, v, next_incoming, path + [(nr, nc, next_cost)], keys + nKey))

     #TTtt2T is the secret sauce for map T for left to right
     # T left to right +40
     # T left to right +40
     # t left to down  +24
     # t left to down  +24
     # 2 down to right +24
     # 2 down to right +24
     # T left to right +40
     
     # that adds up to 216. the correct answer is 222 from reddit. so off by 4 there somehow
     # however my current calculation is 182 which means
     #  I am off by 40 from true and 34 from what my code would expect the total to be here
     # so somehow I am missing something

     # the middle of the map after expanding recursive T one more time should be:
     # TTt2TTTt2Tt9t9t222t2TTt2T
     # TTTtt22 [(2, 0), (2, 1), (2, 2), (3, 2), (3, 3), (2, 3), (2, 4)] is my outut right now
     # but I don't think the last T is captured either in the log or just in general
     # also what's weird is there are 3 T in the beginning when it should be 2 with one at the end
     # ok I started adding + 1s to things plus at the end I added this
      #return cost + recursive_dist_map[key][(startDir, targetDir)]
      # I got to 222 that way but at recursion 3 (0, 2) it doesn't add up
      # pretty sure whatever I did to get to 222 was coincidence


        #   directions = [utils.Direction.DOWN, utils.Direction.UP, utils.Direction.LEFT, utils.Direction.RIGHT]
        #         for dir in directions:
        #             v = utils.get_next_pos(r, c, dir)
        #             nr, nc = v
        #             if utils.is_in_bounds(rgrid, nr, nc): #and grid[nr][nc] != '#':# and grid[nr][nc] != '9':
        #                 nkey = rgrid[r][c] # TODO: handle ones we KNOW have 0 paths
        #                 map = mundane_costs[nkey]
        #                 if (d, dir) in map:
        #                     #new_cost = cost + 1
        #                     new_cost = cost + map[(d, dir)] + 1
        #                     next_incoming = reorient(dir)
        #                     state = (v, next_incoming)
        #                     if new_cost < dist.get(state, math.inf):
        #                         dist[state] = new_cost
        #                         heapq.heappush(pq, (new_cost, v, next_incoming, path + [(nr, nc)]))

    return (math.inf, [])


def get_rooms_and_mundane_costs(input: Sequence[str]):
    costMap = {}
    
    rooms = get_room_boards(input)
    for key, value in rooms.items():
        recursive, mundane = value

        grid = mundane
        rows = len(grid)
        cols = len(grid[0])
        nodes = [(0, cols // 2), (rows - 1, cols // 2), (rows // 2, 0), (rows // 2, cols - 1)]

        for n in nodes:
            r, c = n
            grid[r][c] = 'S'

        #utils.print_grid_color(grid)
        paths = []
        seen = set()

        dirs = [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.LEFT, utils.Direction.RIGHT]
        dirsNodeMap = {
            utils.Direction.UP: nodes[0],
            utils.Direction.DOWN: nodes[1],
            utils.Direction.LEFT: nodes[2],
            utils.Direction.RIGHT: nodes[3]
        }

        dists = { }
        counts = []
        for s in dirs:
            sr, sc = dirsNodeMap[s]
            for e in dirs:
                if s == e or (s, e) in seen or (e, s) in seen:
                    #print(f"skipping {s}, {e}")
                    continue
                er, ec = dirsNodeMap[e]
                count, path = calc_path(grid, sr, sc, er, ec)
                seen.add((s, e))

                if count > 0 or len(path) > 0:
                    dists[(s, e)] = (count, path)
                    dists[(e, s)] = (count, list(reversed(path)))
                    cgrid = copy.deepcopy(grid)
                    for p in path:
                        x, y = p
                        cgrid[x][y] = 'O'
                    #print(key)
                    #utils.print_grid_color(cgrid)
                    counts.append(count)
                    paths.append(path)
        costMap[key] = dists
    return rooms, costMap


def get_recursive_costs(boards: dict[str, tuple], mundane_costs: dict):

    recursive_costs = {}
    for b in boards:
        seen = {}
        recursive, mundane = boards[b]
        costs = { }
        dirs = [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.LEFT, utils.Direction.RIGHT]
        for d1 in dirs:
            for d2 in dirs:
                if d1 == d2 or (d1, d2) in seen or (d2, d1) in seen:
                    continue
                rresult = dijkstra_recursive_map(recursive, d1, d2, mundane_costs, b)
                if rresult is not math.inf:
                    costs[(d1, d2)] = rresult
                    costs[(d2, d1)] = rresult
                    #print(rresult)
        recursive_costs[b] = costs
    return recursive_costs

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    boards, mundane_costs = get_rooms_and_mundane_costs(input)
    recursive_costs = get_recursive_costs(boards, mundane_costs)
    for b in boards:
        print(f"mundane costs for board {b}")
        for m in mundane_costs[b].items():
            print(m)
        print(f"recursive costs for board {b}")
        for r in recursive_costs[b].items():
            print(r)
        print('\n')

    for i in range(0, 9):
        cache = {}
        cost, path = recursive_dijkstra(boards, 'T', utils.Direction.LEFT, utils.Direction.RIGHT, 0, i, mundane_costs, recursive_costs, cache)
        #print((cost, path))
        print(cost)

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    return result


is_test = False

# sample - got these all correct!
# 40
# 222
# 1168
# 6006
# 30520
# 154062
# 774688
# 3886566
# 19472200

# input 
# 1224
# 36618
# 1120816
# 34071434
# 1035899912
# 31494413220
# 957543970582
# 29112774939002
# 885133243505282 <- too low

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

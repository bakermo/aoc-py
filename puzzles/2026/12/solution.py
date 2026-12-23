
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
            return count, path

        for d in [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.RIGHT, utils.Direction.LEFT]:
            r, c = utils.get_next_pos(row, col, d)
            #print(r, c, grid[r][c], d)
            if utils.is_in_bounds(grid, r, c) and grid[r][c] != '#' and (r, c) not in seen:
                q.append((r, c, count + 1, path + [(r, c)]))

    return 0, []

def dijkstra_recursive_map(rgrid: Sequence[Sequence[str]], startDir, targetDir, mundane_costs, key):
    rows = len(rgrid)
    cols = len(rgrid[0])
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

        if cost > dist.get((u, d), math.inf):
            continue

        directions = [utils.Direction.DOWN, utils.Direction.UP, utils.Direction.LEFT, utils.Direction.RIGHT]
        nkey = rgrid[r][c]
        for dir in directions:
            if (r, c) == target and dir == targetDir:
                cost += mundane_costs[nkey][(d, dir)][0]
                #print(f"recursive path for map {key} ({startDir.name}, {targetDir.name}): {path} cost {cost}")
                return (cost, path)
    
            v = utils.get_next_pos(r, c, dir)
            nr, nc = v
            if utils.is_in_bounds(rgrid, nr, nc):
                map = mundane_costs[nkey]
                if (d, dir) in map:
                    #new_cost = cost + 1
                    next_cost = map[(d, dir)][0] + 1
                    new_cost = cost + next_cost 
                    next_incoming = utils.reorient(dir)
                    state = (v, next_incoming)
                    if new_cost < dist.get(state, math.inf):
                        dist[state] = new_cost
                        heapq.heappush(pq, (new_cost, v, next_incoming, path + [(nr, nc), next_cost]))

    return math.inf



def recursive_dijkstra(rooms: dict[str, tuple], key, startDir, targetDir, depth, maxDepth, mundane_dist_map, recursive_dist_map, cache):
    recursive_grid = rooms[key][0]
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
    

    if depth == maxDepth and (startDir, targetDir) in recursive_dist_map[key]:
        cost, path = recursive_dist_map[key][(startDir, targetDir)]
        cache[(key, startDir, targetDir, depth)] = cost
        return (cost, path)
         
    dist = {(start, startDir): 0}

    pq = [(0, start, startDir, [(start, 0)])]
    directions = [utils.Direction.DOWN, utils.Direction.UP, utils.Direction.LEFT, utils.Direction.RIGHT]

    while pq:
        cost, u, d, path = heapq.heappop(pq)

        r, c = u
        nKey = recursive_grid[r][c]
        map = recursive_dist_map[nKey]
        if (r, c) == target and (d, targetDir) in map:
            cache_key = (nKey, d, targetDir, depth + 1)
            if cache_key in cache:
                last_cost = cache[cache_key]
            else:
                last_cost = recursive_dijkstra(rooms, nKey, d, targetDir, depth + 1, maxDepth, mundane_dist_map, recursive_dist_map, cache)[0]
                cache[cache_key] = last_cost

            cost += last_cost
            cache[(key, startDir, targetDir, depth)] = cost

            return (cost, path)

        if cost > dist.get((u, d), math.inf):
            continue

        for dir in directions:
            v = utils.get_next_pos(r, c, dir)
            nr, nc = v
            if utils.is_in_bounds(recursive_grid, nr, nc):
                if (d, dir) in map:
                    cacheKey = (nKey, d, dir, depth + 1)
                    new_cost = math.inf
                    next_cost = math.inf
                    if cacheKey in cache:
                        next_cost = cache[cacheKey] + 1
                        new_cost = cost + next_cost
                    else:
                        next_cost = recursive_dijkstra(rooms, nKey, d, dir, depth + 1, maxDepth, mundane_dist_map, recursive_dist_map, cache)[0] + 1
                        new_cost = cost + next_cost

                    next_incoming = utils.reorient(dir)
                    state = (v, next_incoming)
                    if new_cost < dist.get(state, math.inf):
                        dist[state] = new_cost
                        heapq.heappush(pq, (new_cost, v, next_incoming, path + [(nr, nc, next_cost)]))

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
                    continue
                er, ec = dirsNodeMap[e]
                count, path = calc_path(grid, sr, sc, er, ec)
                seen.add((s, e))
                seen.add((e, s))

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
        seen = set()
        recursive, mundane = boards[b]
        costs = { }
        dirs = [utils.Direction.UP, utils.Direction.DOWN, utils.Direction.LEFT, utils.Direction.RIGHT]
        for d1 in dirs:
            for d2 in dirs:
                if d1 == d2 or (d1, d2) in seen or (d2, d1) in seen:
                    continue

                seen.add((d1, d2))
                seen.add((d2, d1))
                rresult = dijkstra_recursive_map(recursive, d1, d2, mundane_costs, b)
                if rresult is not math.inf:
                    costs[(d1, d2)] = rresult
                    costs[(d2, d1)] = rresult
                    #print(rresult)
        recursive_costs[b] = costs
    return recursive_costs

 # Man, this one was a doozy. Ok, so here is what I figured out on my own:
    # 1. Some of the maps (like # 9 in the sample) have no way through them, in any direction,
    #   so for all intents and purposes, these are obstacles, or their "cost" to cross
    #   them can be considered infinity.
    # 2. Some of the maps (like # t in the sample) can only enter and exit certain doors. Not
    #    all of them can go from left to right
    # 3. We can calculate the number of steps out of a mundane map with a simple BFS. However,
    #   we must note in the example given that the starting position is not counted as a step.
    #   So its really the number of dots from entrance to exit, minus one. However, once we piece
    #   these together against other mundane maps, we have to count entering the next start square on
    #   the next map square when we transition between those map borders. That, or we count all of 
    #   the starts as "steps" from the beginning, but we have to remember to subtract the first step
    #   of the very first map on the highest recursion level at the end for the final answer. 
    #   This same problem applies to the recursive versions and crossing the borders between them too. 
    #   This was a real pain in the ass to sort out. I was adding + 1 to every calculated cost discovered
    #   during Dijkstra's, but any time I was off by 1 anywhere that cascades exponentially throughout.
    # 4. The entrances/exits are always in the middle of one of the edges. We don't have to consider all
    #    of the possible ways to enter the left edge and exit the right. Just consider north, south, east, west.
    #    (Reddit gave that hint here but I think I deduced as well.)
    # 5. Given that there are multiple ways out of some mundane maps, we have to calculate from one possible entrance
    #   to any possible exits (keeping in mind #4 above). So, BFS needs to be ran on north to south, east to west, north 
    #   to east, etc as applicable for each mundane map.
    # 6. Once we have those sorted out, we now have "costs" that can be assigned for crossing a given recursive mode tile.
    #   Given a recursive mode map, we can look up the costs we calculated prior for possible directions for each given
    #   tile and use them as the costs in a Dijkstra's pass to determine the shortest path through a recursive mode map.
    #   Of course, had ask Google's AI to show me Dijkstra's psuedocode again even though A* was used in Day 10. Was just 
    #   psuedocode and no one does Dijkstra's every day, so sue me. 
    # 7. Once we have the costs for a recursive mode map, for any applicable directions across it, I figured that we could
    #   somehow recursively keep calculating over and over...just...getting there and getting my head around it took forever.
    #   To be honest, I still don't really grasp the levels of inception involved. I just know you can't represent 
    #   the entire expanded grid.
    # 8. I did deduce early on that memoization would be necessary and figured out how to pass along a cache to speed it up.
    # 9. After much toiling I had something sort of working but the numbers were all wrong. Reddit gave me the expected
    #   recursion values at each level to base off of.
    # 10. After much more toiling I figured out one of my problems was I was calculating the cost to GET to the last node,
    #   but wasn't considering the cost to CROSS that last node.
    # 11. At this point I'd been stumped for days and very reluctantly tagged copilot for help which pointed out I needed 
    #    to do the same recursion song and dance on the very last node itself to get it's final cost.
    #   (Previously I was just using the calculated cost of a given tile from the earlier steps and not considering recursion depth.)
    # 11. So I implement that myself and finally, after playing around with +1 everywhere and counting steps between maps and getting 
    #    it wrong over and over, (See #3), I finally have the expected answer for the sample input!
    # 12. Annnnnnnnd the answer for my input is TOO LOW. What the FUCK.
    # 13. Leaned on copilot and gemini again to just point out flaws in my logic but not implement anything for me. It deduced
    #    that my exit conditions always assumed it would be RIGHT -> LEFT as the sample input does, but that doesn't hold on 
    #    the real input. Some back and forth, and I finally got it.
    #
    # I am saddened to have to have needed AI to review my code towards the end after having figured out so much myself,
    # but sometimes you just need a second set of eyes. It is what it is. I got it 90% there and learned a lot.
    
    
@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    boards, mundane_costs = get_rooms_and_mundane_costs(input)
    recursive_costs = get_recursive_costs(boards, mundane_costs)
    # for b in boards:
    #     print(f"mundane costs for board {b}")
    #     for m in mundane_costs[b].items():
    #         print(m)
    #     print(f"recursive costs for board {b}")
    #     for r in recursive_costs[b].items():
    #         print(r)
    #     print('\n')

    # this loop is great for debugging each recursion level
    # for i in range(0, 9):
    #     cache = {}
    #     cost, path = recursive_dijkstra(boards, 'T', utils.Direction.LEFT, utils.Direction.RIGHT, 0, i, mundane_costs, recursive_costs, cache)
    #     #print((cost, path))
    #     print(cost)

    # sample values at each level, as per Reddit: https://www.reddit.com/r/adventofcode/comments/1yk7y5z/2026_day_12_part_1_what_are_the_values_for_lower/
    # 40
    # 222
    # 1168
    # 6006
    # 30520
    # 154062
    # 774688
    # 3886566
    # 19472200

    # actual input 
    # 1224
    # 36618
    # 1120816
    # 34071434
    # 1035899912
    # 31494413220
    # 957543970582
    # 29112774939002
    # 885133243505282 <- too low

    # 885133243506282 a guess -> too low
    # 885165143843762 incorrect as well
    # 885149132442878 incorreect as well

    # 900676207871750 someone else's on reddit
    # my order of magnitude looks correct at least

    # 886941768387303 and manually subtracting 1 from it before submitting is correct!
    # 886941768387302 correct after fixing off by 1 issue!
    cache = {}
    cost, path = recursive_dijkstra(boards, 'T', utils.Direction.LEFT, utils.Direction.RIGHT, 0, 8, mundane_costs, recursive_costs, cache)
    result = cost
    return result

is_test = False


file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

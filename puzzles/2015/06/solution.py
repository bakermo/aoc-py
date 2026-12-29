
from collections import defaultdict
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

# These solutions are slow because of and iterating over a million
# lights over and over. There is an opportunity to optimize this
@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    lights = defaultdict(bool)
    for line in input:
        parts = line.split('through')
        start = parts[0].split()[-1]
        sr, sc = map(int, start.strip().split(','))
        end = parts[-1]
        er, ec = map(int, end.strip().split(','))
        #print(sr, sc, er, ec)
        
        for r in range(sr, er + 1):
            for c in range(sc, ec + 1):
                if 'turn on' in parts[0]:
                    if lights[r, c] == False:
                        lights[r, c] = True
                        result += 1
                elif 'turn off' in parts[0]:
                    if lights[r, c] == True:
                        lights[r, c] = False
                        result -= 1
                else:
                    if lights[r, c] == True:
                        lights[r, c] = False
                        result -= 1
                    else:
                        lights[r, c] = True
                        result += 1

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0
    
    lights = defaultdict(int)
    for line in input:
        parts = line.split('through')
        start = parts[0].split()[-1]
        sr, sc = map(int, start.strip().split(','))
        end = parts[-1]
        er, ec = map(int, end.strip().split(','))
        for r in range(sr, er + 1):
            for c in range(sc, ec + 1):
                if 'turn on' in parts[0]:
                    lights[r, c] += 1
                    result += 1
                elif 'turn off' in parts[0]:
                    if lights[r, c] > 0:
                        lights[r, c] -= 1
                        result -= 1
                else:
                    lights[r, c] += 2
                    result += 2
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

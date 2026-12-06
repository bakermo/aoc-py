
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence
from collections import defaultdict, deque


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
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
    result = next(iter(lights))

    return result

def remove_light(lights: defaultdict[set], a: str):
    for c in lights[a]:
        lights[c].remove(a)

    del[lights[a]]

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

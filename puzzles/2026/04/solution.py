
from collections import deque
import heapq
import sys
from typing import List
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

def compare_barcode(repaired: str, scrambled: str):
    while len(repaired) < len(scrambled):
        repaired = repaired + repaired
    #print(f"repaired {repaired} scrambled {scrambled}")
    for i in range(0, len(scrambled)):
        if scrambled[i] == '?':
            continue
        if not scrambled[i] == repaired[i]:
            return False

    return True;

def test_barcode(barcode: str):
    for step in range(1, len(barcode)):
        chunks = dict()
        for startingIndex in range(0, step):
            chunks[startingIndex] = set()
            for j in range(startingIndex, len(barcode), step):
                if (barcode[j]) != '?':
                    chunks[startingIndex].add(barcode[j])

        # assume we are going to find it
        found = True
        for v in chunks.values():
            if (len(v)) > 1:
                # all the keys from this nth index
                # aren't all the same or a '?'
                # so we didn't find it
                found = False
                break;
        
        if found:
            return len(chunks)

    # if we couldn't do it with less instructions than
    # the length of the input, then the minimum instructions
    # IS the length of the input
    return len(barcode)

def part_one_bfs(input: Sequence[str]):
     # this is clever and uses BFS but isn't very efficient
    # it takes about 18 seconds on my input.
    # this won't work on part 2 at all so will change up the strat
    result = 0
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    for b in input:
        q = deque();
        for c in colors:
            q.append(c);

        #print(q)
        while q:
            test = q.popleft()
            if compare_barcode(test, b):
                result += len(test)
                break;
            
            for c in colors:
                nText = test + c;
                if len(nText) <= len(b):
                    # might need a better exit condition
                    q.append(test + c)

    return result


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    for barcode in input:
        result += test_barcode(barcode)
    # print("old way:")
    # print(part_one_bfs(input))

    return result

@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    barcode = "".join(input).replace('\n', '')

    result = test_barcode(barcode)
    return result;


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)


from collections import deque
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

def test_barcode(repaired: str, scrambled: str):
    while len(repaired) < len(scrambled):
        repaired = repaired + repaired
    #print(f"repaired {repaired} scrambled {scrambled}")
    for i in range(0, len(scrambled)):
        if scrambled[i] == '?':
            continue
        if not scrambled[i] == repaired[i]:
            return False

    return True;


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    # this is clever and uses BFS but isn't very efficient
    # it takes about 18 seconds on my input.
    # this won't work on part 2 at all so will change up the strat
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    for b in input:
        q = deque();
        for c in colors:
            q.append(c);

        #print(q)
        while q:
            test = q.popleft()
            if test_barcode(test, b):
                result += len(test)
                break;
            
            for c in colors:
                nText = test + c;
                if len(nText) <= len(b):
                    # might need a better exit condition
                    q.append(test + c)
                    #break;
            #print(test)
        
        #print(b)

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    barcode = "".join(input)
    #print(barcode)
    colors = ['r', 'o', 'y', 'g', 'b', 'v']

    q = deque();
    for c in colors:
        q.append(c);

    # so this isn't efficient enough
    #print(q)
    # while q:
    #     test = q.popleft()
    #     if test_barcode(test, barcode):
    #         result += len(test)
    #         break;
        
    #     for c in colors:
    #         nText = test + c;
    #         if len(nText) <= len(barcode):
    #             # might need a better exit condition
    #             q.append(test + c)
    #             #break;
        #print(test)
    
    #print(b)
    
       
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


import sys
import math
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0
    d = dict();
    # This block is what I did initially:
    # for x in input:
    #     if x in d:
    #         d[x] += 1
    #     else:
    #         d[x] = 1

    # But after solving, I learned the more pythonic way
    # d.get(x, 0) looks up the key, returns count if it exists.
    # otherwise, defaults to 0 instead of throwing KeyError
    # We can then add 1 and assign it back
    for x in input:
        d[x] = d.get(x, 0) + 1
  
    # print(d)
    blah = [int(k) for k in sorted(d, key=d.get, reverse=True)[:3]]
    # print(blah)
    
    # I was in a hurry and lost so much time. This is what I did to solve:
    #
    # result = blah[0] * blah[1] * blah[2]
    #
    # but a better way would be to import math and do
    #
    # result = math.prod(blah)
    #
    # or better yet, to do it without math:
    result = 1
    for n in blah:
         result *= n

    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0
    d = dict();
    # initial solution, same as part 1:
    # for x in input:
    #    if x in d:
    #        d[x] += 1
    #    else:
    #        d[x] = 1

    # cleaner:
    for x in input:
            d[x] = d.get(x, 0) + 1
    
    #print(d)
    # the only difference from part 1 is we don't reverse the sort
    blah = [int(k) for k in sorted(d, key=d.get, reverse=False)[:3]]
    #print(blah)
    # initial solution, same as part 1:
    # result = blah[0] * blah[1] * blah[2]
    # cleaner:
    result = math.prod(blah)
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

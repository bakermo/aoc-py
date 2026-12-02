
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


def count_robot_distance(program: str):
    result = 0
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    #print(pattern)
    current = 0
    for i in program:
        #print(i)
        count = 0
        while True:
            current = (current + 1) % 6
            count += 1
            if pattern[current] == i:
                #print(f"found: {i} {count}")
                result += count
                break;

    return result

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
   return count_robot_distance(input[0])


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    # since we start at r always, the highest distance
    # will always be r, if there are no r's, the next highest
    # will always be v and so on.
    # 
    # Or more generally, start at pattern index 0 and work 
    # backwards(wrapping of course). the next prefered will 
    # always be the current point the robot is on, or index - 1
    preference = ['r', 'v', 'b', 'g', 'y', 'o'] 

    # what we find is that we are just creating a custom sort order.
    # so instead of moving the robot and evaluating the next highest 
    # distance each time...
    # its easier to just do the sort first and then count everything
    # like we were doing in part 1
    program = sorted(input[0], key=lambda x: preference.index(x))
    return count_robot_distance(program)
   

is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

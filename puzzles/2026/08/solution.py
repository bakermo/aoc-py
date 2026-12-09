
import math
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence



@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0
    seed = input[0].split(':')[1].strip()
    start = int(input[1].split(':')[1].strip())
    password_length = int(input[2].split(':')[1].strip())

    n = 1
    while len(seed) <= start + password_length:
        slice = seed[n - 1:2 * n - 1]
        seed = seed + slice[::-1]
        n += 1

    result = seed[start - 1:start - 1 + password_length]
    return result



@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = ""

    seed = input[0].split(':')[1].strip()
    start = int(input[1].split(':')[1].strip()) + 100000000000000
    password_length = int(input[2].split(':')[1].strip())

    # I don't understand this formula at all
    # I stole it from Reddit and I'm not going to be sorry for it
    for index in range(start - 1, start + password_length - 1):
        i = index
        while i > len(seed) - 1:
            original_i = i
            n = (1 + math.isqrt(8 * (i - len(seed)) + 1)) // 2
            k = (i - len(seed) - (n * (n - 1)) // 2)
            j = (2 * n) - 2 - k
            i = j
            #print(f"oi:{original_i} i:{i} n:{n} j:{j} k:{k}")
        
        result = result + seed[i]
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

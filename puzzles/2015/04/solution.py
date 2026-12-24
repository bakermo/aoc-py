
import hashlib
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


# My first thought after solving was "There surely is a better way to do this. 
# I'll have to go read up on how md5 works, because I am sure there is a trick to it.
# But for now this is entirely brute forceable in under a half second."

# Then after looking at the old thread from 2015 and thinking about it...a hash
# function can't be practical to reverse. That's the point of a hash function. 
# If you could reverse it or infer something from what inputs create certain outputs,
# it wouldn't be a hash function. So you HAVE to brute force this, and in 2015 hardware 
# that  actually took a little bit longer. Some reported it taking a few seconds, 
# or using parallelization tricks to try to speed it up. Today this is done in half 
# a second at most. Just was an interesting tidbit in to history then.

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    for i in range(0, 10000000):
        line = input[0] + str(i)
        next = hashlib.md5(line.encode("utf-8")).hexdigest()
        if next.startswith("00000"):
            return i
        
    return None


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    for i in range(0, 100000000):
        line = input[0] + str(i)
        next = hashlib.md5(line.encode("utf-8")).hexdigest()
        if next.startswith("000000"):
            return i


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

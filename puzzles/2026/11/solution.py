
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    # lol this is totally cheating.  
    # but I consider this the fun of 
    # learning something new in python
    # so I am going to roll with it
    result = 0
    namespace = {"acc": 2026}
    for line in input:
        if "if" in line:
            line += " else acc"
        exec(line, namespace)
        result = namespace["acc"]
    return result


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    count = 0
    for i in range(-10000000, 0):
        namespace = {"acc": i}
        for line in input:
            if "if" in line:
                line += " else acc"
            exec(line, namespace)
            result = namespace["acc"]
        if result == 2026:
            count += 1
            print(i)
    print(f"count {count}")
    return 


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)


# acc = acc + 48 if acc < 460
#   negative infinity to 459
#   459 + 48
#   507

# acc = 1538 - acc
    # 1538

# acc = 2109 - acc if acc > 1055
    # 2109 - 1056
    # 1053


# acc = acc + 513
    # 513


# acc = acc + -8 if acc > 1554
    #  1555 - 8
    #  1547

# acc = 3937 - acc
    # 3937

# acc = 4773 - acc if acc > 2385
    #  4773 - 2386
    #  2387

# acc = acc + 1 if acc > 2380
    # 2381 + 1
    # 2382

# acc = 4765 - acc if acc < 2382
    # 4765 - 2381
    # 2384

# acc = acc + -1 if acc < 2384
    # 2383 - 1
    # 2382

# acc = 4769 - acc if acc < 2385
    # 4769 - 2384
    # 2385

# 2385 - 359 gives us 2026
# acc = acc + -359

from collections import deque
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence
from itertools import product

def divide(display: str, divideby: int):
    return str(int(display) // divideby)

def multiply(display: str, multiplyby: int):
    return str(int(display) * multiplyby)

def replace(display: str, a: str, b: str):
    return display.replace(a, b)

def backspace(display: str):
    if len(display) == 1:
        return '0'
    else:
        return display [0:len(display) - 1]

def append(display: str, toappend: str):
    if display == '0':
        return toappend
    
    return display + toappend

def octal(display: str):
    return format(int(display), "o")

def process_with_safety(b: str, display: str):
    temp = process(b, display)
    if len(temp) > 4:
        return display

    return temp

def process(b: str, display: str):
    if '/' in b:
        return divide(display, int(b[-1]))
    if '*' in b:
        return multiply(display, int(b[-1]))
    if '->' in b:
        return replace(display, b[0], b[-1])
    if 'oct' == b:
        return octal(display)
    if 'bksp' == b:
        return backspace(display)

    
    return append(display, b)

@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    result = 0

    displays = set()
    buttons = input[0].replace('[', "").replace(']', "").split()
    for combo in product(buttons, repeat=3):
        display = "0"
        for button in combo:
            display = process(button, display)

        displays.add(display)

    nums = [int(x) for x in displays]
    #print(sorted(nums))

    result = sum(nums)

    return result

@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    result = 0

    displays = set()
    buttons = input[0].replace('[', "").replace(']', "").split()
    q = deque()
    for b in buttons:
        q.append((b, "0"))
    while q:
        (button, d) = q.popleft()

        d = process_with_safety(button, d) # d or display?
        if (button, d) in displays:
            continue

        displays.add((button, d))
        for b in buttons:
                q.append((b, d))
            
    #print(displays)
    #print(len(displays))
    nums = [int(x[1]) for x in displays]
    #print(sum(nums))
    result = sum(set(nums))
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

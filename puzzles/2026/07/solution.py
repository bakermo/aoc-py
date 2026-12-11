
import sys
import re
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence
from z3 import Real, Solver, sat

# MB: I knew I needed to use z3, but I used Gemini to write 
# basically all of this z3 setup for me. Its cheating but
# I'm not familiar with the libary and I'll own the cheating here.
# Every year there is one of these problems where you have to
# either build your own Guass Jordan Elimination library or 
# throw it into z3, and all of Reddit reluctantly does the latter.
# So since everyone has to cheat anyway, I figure this is the
# one problem I'll iterate with AI on and not feel bad about it.
#
# The only thing worth noting is AI didn't one shot this,
# it tried doing a cute trick with multiplication to avoid
# division, which didn't work. I also got a hint from reddit
# that Ints wouldn't work and that these all needed to be Reals.
# Thank those anonymous people, because if using Ints then you
# end up with many many possible solutions for part 2
#
# See you again in 2027 for the same song and dance
def solve_system(input: Sequence[str], to_find: str):
    s = Solver()
    pts = {}
    def get_pt(name):
        "Lazily create and return the (x, y) Z3 Int pair for a named point."
        if name not in pts:
            pts[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
            #print(pts[name])
        return pts[name]


    for line in input:
    # Pattern 1: "<NAME> is at <x>,<y>"
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            name, x, y = m.groups()
            px, py = get_pt(name)
            s.add(px == int(x), py == int(y))

        # Pattern 2: "<NAME> is <dx>,<dy> from <REF>"
        elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
            name, dx, dy, ref = m.groups()
            px, py = get_pt(name)
            rx, ry = get_pt(ref)
            s.add(px == rx + int(dx), py == ry + int(dy))

        # Pattern 3: "<NAME> is between <P1> and <P2>" (midpoint)
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            name, p1, p2 = m.groups()
            px, py = get_pt(name)
            x1, y1 = get_pt(p1)
            x2, y2 = get_pt(p2)
            s.add(px == (x1 + x2) / 2, py == (y1 + y2) / 2)
        else:
            print(f"UNMATCHED: {line!r}")

    sx, sy = pts[to_find]

    # MB: There could have been multiple solutions here.
    # In which case, z3 will stop at the first one and 
    # we'd have to iterate over them all.
    # Thankfully the problem was supposed to have a unique solution
    if s.check() == sat:
        model = s.model()
        sx, sy = pts[to_find]
        return  f"{to_find}: {model[sx].as_long()},{model[sy].as_long()}"

    return "No solution"


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    return solve_system(input, "SHOVEL")
    

@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):
    return solve_system(input, "X")


is_test = False

file_path = "sample.txt" if is_test else "input.txt"
print(f"file: {file_path}")

input = []

file = open(f"{file_path}")

for line in file:
    input.append(str(line.strip()))

part_one(input)

part_two(input)

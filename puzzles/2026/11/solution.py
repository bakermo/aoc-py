
import sys
# we need this obnoxiousness to reference the utils package in repo root
sys.path.append("../")
sys.path.append("../../../")
from aoc_py_utils import utils
from collections.abc import Sequence

def get_op(ev: str):
    op = " + " if " + " in ev else " - "
    parts = [part.strip() for part in ev.split(op)]
    a, b = parts

    return (a, op.strip(), b)

def flip_op(op):
    a, o, b = op

    nO = '-' if o == '+' else '+'
    return (a, nO, b)

def run_op(op: str, acc: int):
    a, o, b = op
    if a == 'acc':
        a = acc
        b = int(b)
    else:
        b = acc
        a = int(a)
    
    if o == '+':
        return a + b
    else:
        return a - b

def get_exp(ex: str):
    op = '<' if '<' in ex else '>'
    parts = [part.strip() for part in ex.split(op)]    
    return (op, parts[1])

def flip_exp(ex: str):
    op, c = ex
    nOp = '>' if op == '<' else '>'
    return (nOp, c)


def is_sat(ex: tuple, acc):
    o, c = ex
    return acc < int(c) if o == '<' else acc > int(c) 

def process(line: str, acc: int):
    parts = [part.strip() for part in line.split("=")]

    rule = parts[1]
    l = [part.strip() for part in rule.split('if')] 
    ev = l[0]

    op = get_op(ev)
    cond = None
    runs = True
    if "if" in rule:
        cond = get_exp(l[1])
        runs = is_sat(cond, acc)
        if runs:
        #print(cond)
            acc = run_op(op, acc)
        #else:
            #print(f"skip: {cond}")
    else:
        acc = run_op(op, acc)

    #print(op, acc)
    return acc

def process_backwards(line: str, acc: int):
    parts = [part.strip() for part in line.split("=")]
    
    rule = parts[1]
    l = [part.strip() for part in rule.split('if')] 
    ev = l[0]

    op = flip_op(get_op(ev))
    cond = None
    runs = True
    if "if" in rule:
        #cond = flip_exp(get_exp(l[1]))
        cond = get_exp(l[1])
        runs = is_sat(cond, acc)
        if runs:
        #print(cond)
            acc = run_op(op, acc)
        else:
            print(f"skip: {cond}")
    else:
        acc = run_op(op, acc)

    print(op, acc)
    return acc


@utils.aoctimer("Part 1")
def part_one(input: Sequence[str]):
    # lol this is totally cheating.  
    # but I consider this the fun of 
    # learning something new in python
    # so I am going to roll with it
    # result = 0
    # namespace = {"acc": 2026}
    # for line in input:
    #     if "if" in line:
    #         line += " else acc"
    #     exec(line, namespace)
    #     result = namespace["acc"]

    # ok, so originally I just ran eval as commented above,
    # but when I got stuck on part 2 I figured I'd need
    # to actually parse everything out manually.
    # so I came back and did that here
    acc = 2026
    for line in input:
        acc = process(line, acc)

    return acc


@utils.aoctimer("Part 2")
def part_two(input: Sequence[str]):

    # acc = 2385
    # for line in reversed(input):
    #     acc = process_backwards(line, acc)

    # return acc

    # I got enough hints to figure out I needed to work
    # the list of instructions backwards, and that I would have 
    # to work with ranges instead of individual numbers because
    # the numbers in the input were so massive (gigajillions).
    # You'd need the mass of the sun to store all the possibilities
    # and it would take until heat death of the universe to calculate.
    # I got as far as my code above to process_backwards() and all
    # it's helper methods, but I struggled for longest time to even wrap
    # my head around how to approach the problem, let alone code it. So....
    # ... I straight up stole this code from YouTube.

    # I feel dirty about it, but its one of the rare cases
    # that I actually had to see a solution in its entirety to get it.
    # I don't deserve the star here, but sucking this up as learning

    # Credits to whatever AI slop made this video: https://www.youtube.com/watch?v=gRy6uwoqohI

    accs = [(2026, 2026)]
    for line in reversed(input):
        expr, cond = None, None
        if 'if' in line:
            expr, cond = line.split(" if ")
            expr = expr.split(" = ")[1]
        else:
            expr = line.split(" = ")[1]

        newAccs = []
        exprParts = expr.split(' + ') if ' + ' in expr else expr.split(' - ')
        a, b = exprParts
        n = int(a) if b == 'acc' else int(b)
        if expr.startswith("acc + "): # acc = y + n; y = acc - n
            for lo, hi in accs:
                newAccs.append((lo - n, hi - n))
        else:
            # n - acc
            # y = n - acc
            # y -n = - acc ; acc = -(y - n) (flips the range)
            for lo, hi in accs:
                newAccs.append((n - hi, n - lo))

        if cond is not None:
            condParts = cond.split(' < ') if ' < ' in cond else cond.split(' > ')
            t = int(condParts[1])
            ran, skipped = [], []
            if "<" in cond:
                for lo, hi in newAccs: # line ran: acc < t
                    ran.append((lo, min(hi, t - 1)))
                for lo, hi in accs: # line skipped: acc >= t
                    skipped.append((max(lo, t), hi))
            else: # ">"
                for lo, hi in newAccs: # line ran: acc > t
                    ran.append((max(lo, t + 1), hi))
                for lo, hi in accs: # line skipped: acc <= t
                    skipped.append((lo, min(hi, t)))

            newAccs = ran + skipped

        # drop empty ranges, merge overlapping/touching ones
        accs = []
        for lo, hi in sorted(newAccs):
            if lo > hi:
                continue
            if accs and lo <= accs[-1][1] + 1:
                accs[-1] = (accs[-1][0], max(accs[-1][1], hi))
            else:
                accs.append((lo, hi))

    result = 0
    for lo, hi in accs:
        result += hi - lo + 1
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

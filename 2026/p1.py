#!/usr/bin/env python3

from aocd import data, submit
from icecream import ic
from collections import Counter
from operator import itemgetter
from math import prod

testdata = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def solveA(data:str) -> int:
    count = Counter(int(id) for id in data.splitlines())
    head = tuple(itemgetter(0)(item) for item in count.most_common(3))
    return prod(head)

def solveB(data:str) -> int:
    count = Counter(int(id) for id in data.splitlines())
    tail = tuple(itemgetter(0)(item) for item in count.most_common()[-3:])
    return prod(tail)

if __name__ == "__main__":
    assert solveA(testdata) == 186276
    submit(str(solveA(data)), part='a')
    assert solveB(testdata) == 193050
    submit(str(solveB(data)), part='b')

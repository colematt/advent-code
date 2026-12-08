#!/usr/bin/env python3

from aocd import data, submit
from icecream import ic
from itertools import combinations

testdata = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""


def readmap(data:str) -> list[tuple[int,int]]:
    trees = list()
    lines = enumerate(data.splitlines())
    for r,line in lines:
        for c,point in enumerate(iter(line)):
            if point == '#':
                trees.append((r,c))
    return trees

assert len(readmap(testdata)) == 9


def solveA(data:str) -> int:
    trees,sqcount = readmap(data), 0
    # Get all pairs of trees, filter for cases where the pair can't be ul,ur
    pairs = filter(lambda p: ((p[0][0] == p[1][0]) and (p[0][1] < p[1][1])), 
                    combinations(trees,2))
    for ul, ur in pairs:
        # Get vector ul + <v> = ur
        v = ur[0]-ul[0], ur[1]-ul[1]
        # Get ll, lr points
        ll = (ul[0]+v[1],ul[1]-v[0])
        lr = (ur[0]+v[1],ur[1]-v[0])
        # Check all points are trees
        if all(corner in trees for corner in [ul,ur,ll,lr]):
            sqcount += 1
    return sqcount

assert solveA(testdata) == 5

def solveB(data:str) -> int:
    trees,sqcount = readmap(data), 0
    # Get all pairs of trees, filter for cases where the pair can't be ul,ur
    pairs = filter(lambda p: (p[0][1] < p[1][1]), 
                    combinations(trees,2))
    for ul, ur in pairs:
        # Get vector ul + <v> = ur
        v = ur[0]-ul[0], ur[1]-ul[1]
        # Get ll, lr points
        ll = (ul[0]+v[1],ul[1]-v[0])
        lr = (ur[0]+v[1],ur[1]-v[0])
        # Check all points are trees
        if all(corner in trees for corner in [ul,ur,ll,lr]):
            sqcount += 1
    return sqcount

assert solveB(testdata) == 6

if __name__ == "__main__":
    submit(str(solveA(data)), part='a')
    submit(str(solveB(data)), part='b')
    



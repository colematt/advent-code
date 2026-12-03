#!/usr/bin/env python3

from aocd import data, submit
from icecream import ic
from itertools import pairwise

dists = {
    'r': dict(zip('roygbv',(6,1,2,3,4,5))),
    'o': dict(zip('roygbv',(5,6,1,2,3,4))),
    'y': dict(zip('roygbv',(4,5,6,1,2,3))),
    'g': dict(zip('roygbv',(3,4,5,6,1,2))),
    'b': dict(zip('roygbv',(2,3,4,5,6,1))),
    'v': dict(zip('roygbv',(1,2,3,4,5,6)))
}

assert dists['r']['o'] == 1
assert dists['o']['b'] == 3
assert dists['b']['b'] == 6
assert dists['b']['v'] == 1
assert dists['v']['b'] == 5


def solveA(data:str) -> int:
    data = 'r' + data
    pairs = list(pairwise(data))
    return sum([dists[src][dst] for src,dst in pairs])


prefs = {
    'r': 'rvbgyo',
    'o': 'orvbgy',
    'y': 'yorvbg',
    'g': 'gyorvb',
    'b': 'bgyorv',
    'v': 'vbgyor'
}


def solveB(data:str) -> int:
    path, colors = list(), list(data)
    idx = colors.index('r')
    path.append(colors.pop(idx))
    while colors:
        tail = path[-1]
        for color in prefs[tail]:
            try:
                idx = colors.index(color)
                path.append(colors.pop(idx))
                break
            except ValueError:
                continue
    path.insert(0,'r')
    pairs = list(pairwise(path))
    return sum([dists[src][dst] for src,dst in pairs])
        

if __name__ == "__main__":
    assert solveA("obbvb") == 16
    assert solveA("roygbv") == 11
    assert solveA("vbgyor") == 30
    assert solveA("vvvvvv") == 35
    submit(str(solveA(data)), part='a')

    assert solveB("rybryb") == 32
    assert solveB("vrvbvg") == 33
    assert solveB("groovyyoyo") == 55
    assert solveB("roygbvroygbvroygbv") == 103
    submit(str(solveB(data)), part='b')
#!/usr/bin/env python3

from aocd import data,submit
from icecream import ic
from intcode import Intcode
from itertools import product

testdata = """1,9,10,3,2,3,11,0,99,30,40,50"""

def solveA(data:str) -> int:
    # Build the machine
    program = [int(n) for n in data.split(',')]
    ic = Intcode(program)

    # Reset the 1202 error and run the machine,
    # then log final machine state
    ic.reset((1,12),(2,2))
    ic.run()
    return ic.memory[0]

def solveB(data:str) -> int|None:
    # Build the machine
    program = [int(n) for n in data.split(',')]
    ic = Intcode(program)

    # Iteratively guess values, run the machine
    for i,j in product(range(len(ic.memory)),range(len(ic.memory))):
        ic.reset((1,i),(2,j))
        ic.run()
        if ic.memory[0] == 19690720: 
            return 100*i+j

if __name__ == "__main__":
    assert solveA(testdata) == 3500
    submit(str(solveA(data)), part='a')
    submit(str(solveB(data)), part='b')
    
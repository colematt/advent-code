#!/usr/bin/env python3

from aocd import data, submit
from icecream import ic
from collections import deque

def look_say(look:str) -> str:
	look = deque(look)
	say = deque()
	cur,count = look.popleft(),1
	while look:
		left = look.popleft()
		if left == cur:
			count += 1
		else:
			say.extend((str(count),cur))
			cur = left
			count = 1
	say.extend((str(count),cur))
	return "".join(say)

assert look_say('1') == '11'
assert look_say('11') == '21'
assert look_say('21') == '1211'
assert look_say('1211') == '111221'
assert look_say('111221') == '312211'

def solveA(data:str) -> int:
	cur = data
	for _ in range(40):
		cur = look_say(cur)
	return len(cur)

def solveB(data:str) -> int:
	cur = data
	for _ in range(50):
		cur = look_say(cur)
	return len(cur)

if __name__ == "__main__":
	submit(str(solveA(data)), part='a')
	submit(str(solveB(data)), part='b')
	
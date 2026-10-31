#!/usr/bin/env python3

from aocd import data, submit
from icecream import ic
ic.disable()
from DataStructures.AbstractDataStructures import Graph
from itertools import permutations
from more_itertools import sliding_window 

testdata = """London to Dublin = 464
London to Belfast = 518
Dublin to Belfast = 141
"""

def parse(s:str) -> tuple[str,str,int]:
    cities,_,dist = s.partition(' = ')
    start,_,finish = cities.partition(' to ')
    return (start,finish,int(dist))


def solveA(data:str) -> int | None:
    # Parse the input into a graph
    lines = tuple(line for line in data.splitlines())
    cities = set(city for city,_,_ in [parse(line) for line in lines]).union(
        set(city for _,city,_ in [parse(line) for line in lines]))
    graph = Graph(elements_type=str, weighted=True, initial_edges_size=len(cities))
    for node in cities:
        graph.add_node(node)
    for n1,n2,weight in tuple(parse(line) for line in lines):
        graph.add_edge(n1,n2,weight)
    ic(graph.nodes(), graph.edges())
    
    # Generate all permutations of vertex orderings
    min_dist = None
    for p in permutations(graph.nodes()):
        # Get distance for taking that path, update min_dist
        dist = sum(graph.get_edge_weight(w[0],w[1]) for w in [w for w in sliding_window(p, 2)])
        if min_dist:
            min_dist = min(min_dist, dist)
            ic(min_dist)
        else:
            min_dist = dist
    return min_dist


def solveB(data:str) -> int | None:
    # Parse the input into a graph
    lines = tuple(line for line in data.splitlines())
    cities = set(city for city,_,_ in [parse(line) for line in lines]).union(
        set(city for _,city,_ in [parse(line) for line in lines]))
    graph = Graph(elements_type=str, weighted=True, initial_edges_size=len(cities))
    for node in cities:
        graph.add_node(node)
    for n1,n2,weight in tuple(parse(line) for line in lines):
        graph.add_edge(n1,n2,weight)
    ic(graph.nodes(), graph.edges())
    
    # Generate all permutations of vertex orderings
    max_dist = None
    for p in permutations(graph.nodes()):
        # Get distance for taking that path, update min_dist
        dist = sum(graph.get_edge_weight(w[0],w[1]) for w in [w for w in sliding_window(p, 2)])
        if max_dist:
            max_dist = max(max_dist, dist)
            ic(max_dist)
        else:
            max_dist = dist
    return max_dist


if __name__ == "__main__":
    assert(solveA(testdata) == 605)
    submit(str(solveA(data)), part='a')
    assert(solveB(testdata) == 982)
    submit(str(solveB(data)), part='b')
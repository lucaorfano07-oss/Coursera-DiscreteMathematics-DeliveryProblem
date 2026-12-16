#The problem is:"Implement the brute force algorithm for the Traveling Salesman Problem. The algorithm should check all the permutations of the vertices and return the minimum weight of a cycle visiting each vertex exactly once."
import networkx as nx
from itertools import permutations
def all_permutations(g):
    n = g.number_of_nodes()
    path = float("inf")
    for p in permutations(range(n)):
        weight = sum(g[p[i - 1]][p[i]]["weight"] for i in range(n))
        path = min(path,weight)

    return path
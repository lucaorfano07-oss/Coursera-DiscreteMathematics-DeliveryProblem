#Implement the Dynamic Programming algorithm for the TSP
import networkx as nx
from itertools import chain, combinations

# Returns all subsets of s, in increasing order of size.
def powerset(s):
    return chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))


def dynamic_programming(g):
    # n is the number of vertices.
    n = g.number_of_nodes()

    # All subsets of {1, ..., n-1}, smallest first.
    power = powerset(range(1, n))

    # T[s, i] = shortest path that starts at 0, visits every vertex
    # of s exactly once, and ends at vertex i (i must be in s).
    T = {}

    # Base case: sets with one vertex.
    for i in range(1, n):
        T[(i,), i] = g[0][i]['weight']

    # For every subset s of {1, ..., n-1}
    for s in power:
        if len(s) > 1:
            # i is the ending vertex of the path
            for i in s:
                # s without i
                t = tuple([x for x in s if x != i])
                # best path through t ending at j, plus the edge j -> i
                T[s, i] = min(T[t, j] + g[j][i]['weight'] for j in t)

    # Close the cycle: best full path ending at i, plus the edge back to 0.
    return min(T[tuple(range(1, n)), i] + g[i][0]['weight'] for i in range(1, n))
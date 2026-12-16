#The questions for this problem is:"Implement the Nearest Neighbors Heuristic for the Traveling Salesman Problem. Your algorithm should start with the vertex number 0, and then each time select the closest vertex among the ones which don't yet belong to the cycle."
import networkx as nx
def nearest_neighbours(g):
    current_node = 0
    path = [current_node]
    n = g.number_of_nodes()
    for _ in range(n - 1):
        next_node= None
        min_edge = float("inf")
        for v in g.nodes():
            if v not in path and g[current_node][v]["weight"] < min_edge:
                min_edge = g[current_node][v]["weight"]
                next_node = v
        assert next_node is not None, "No unvisited nodes left to visit."
        path.append(next_node)
        current_node = next_node
    weight = sum(g[path[i]][path[i + 1]]['weight'] for i in range(g.number_of_nodes() - 1))
    weight += g[path[-1]][path[0]]['weight']
    return weight

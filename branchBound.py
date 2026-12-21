#Implement the branch and bound algorithm for the TSP
import networkx as nx

def lower_bound(g, sub_cycle):
    # The weight of the current path.
    current_weight = sum([g[sub_cycle[i]][sub_cycle[i + 1]]['weight'] for i in range(len(sub_cycle) - 1)])

    # A new graph containing only the vertices not used by sub_cycle
    unused = [v for v in g.nodes() if v not in sub_cycle]
    h = g.subgraph(unused)

    # Weight of a minimum spanning tree of the unused vertices
    t = list(nx.minimum_spanning_edges(h))
    mst_weight = sum([h.get_edge_data(e[0], e[1])['weight'] for e in t])

    # Trivial sub_cycle: empty, or already contains every vertex
    if len(sub_cycle) == 0 or len(sub_cycle) == g.number_of_nodes():
        return mst_weight + current_weight

    # s is the first vertex of the sub_cycle, t is the last
    s = sub_cycle[0]
    t = sub_cycle[-1]
    # Cheapest edge from an outside vertex to s
    min_to_s_weight = min([g[v][s]['weight'] for v in g.nodes() if v not in sub_cycle])
    # Cheapest edge from t to an outside vertex
    min_from_t_weight = min([g[t][v]['weight'] for v in g.nodes() if v not in sub_cycle])

    return current_weight + min_from_t_weight + mst_weight + min_to_s_weight


def branch_and_bound(g, sub_cycle=None, current_min=float("inf")):
    # If the path is empty, we can safely assume it starts with vertex 0
    if sub_cycle is None:
        sub_cycle = [0]

    # All vertices used: compute the full cycle weight
    if len(sub_cycle) == g.number_of_nodes():
        weight = sum([g[sub_cycle[i]][sub_cycle[i + 1]]['weight'] for i in range(len(sub_cycle) - 1)])
        weight = weight + g[sub_cycle[-1]][sub_cycle[0]]['weight']
        return weight

    # Collect all nodes not yet in sub_cycle, with their distance from the last node
    unused_nodes = list()
    for v in g.nodes():
        if v not in sub_cycle:
            unused_nodes.append((g[sub_cycle[-1]][v]['weight'], v))

    # Sort by distance from the last node in sub_cycle (closest first)
    unused_nodes = sorted(unused_nodes)

    for (d, v) in unused_nodes:
        assert v not in sub_cycle
        extended_subcycle = list(sub_cycle)
        extended_subcycle.append(v)
        # Is there any chance this branch beats the best cycle so far?
        if lower_bound(g, extended_subcycle) < current_min:
            current_min = min(current_min, branch_and_bound(g, extended_subcycle, current_min))

    # The procedure returns the shortest cycle length.
    return current_min
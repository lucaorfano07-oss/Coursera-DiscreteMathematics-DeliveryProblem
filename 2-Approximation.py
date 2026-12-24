#Implement an approximation algorithm for the Traveling Salesman problem, which outputs a solution which is a 2-approximation of the optimal weight.
import networkx as nx
def approximation(g):
    n= g.number_of_nodes()
    t = nx.minimum_spanning_tree(g)
    order = list(nx.dfs_preorder_nodes(t, 0))
    return sum(g[order[i]][order[i + 1]]['weight'] for i in range(n - 1)) + g[order[-1]][order[0]]['weight']
import networkx as nx
import numpy as np

def build_graph(corr_matrix, threshold=0.7):
    G = nx.Graph()

    size = corr_matrix.shape[0]

    for i in range(size):
        G.add_node(i)

    for i in range(size):
        for j in range(i + 1, size):
            if corr_matrix[i, j] > threshold:
                G.add_edge(i, j, weight=corr_matrix[i, j])

    clusters = list(nx.connected_components(G))

    return clusters

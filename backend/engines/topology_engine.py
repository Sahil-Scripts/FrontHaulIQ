import os
import numpy as np
from models.data_loader import load_cell_data
from engines.correlation_engine import compute_correlation
from engines.graph_engine import build_graph

def run_topology_pipeline():

    # Adjust path relative to backend folder
    data_path = os.path.join("..", "data", "raw")

    data = load_cell_data(data_path)

    if not data:
        return {"error": "No data found in data/raw folder"}

    corr_matrix, cell_names = compute_correlation(data)

    clusters = build_graph(corr_matrix)

    mapping = {}
    confidence_scores = {}

    for idx, cluster in enumerate(clusters):
        link_name = f"Link_{idx+1}"
        cells = [cell_names[i] for i in cluster]

        mapping[link_name] = cells

        # confidence = average correlation inside cluster
        if len(cluster) > 1:
            submatrix = corr_matrix[np.ix_(list(cluster), list(cluster))]
            confidence = np.mean(submatrix)
        else:
            confidence = 1.0

        confidence_scores[link_name] = round(float(confidence * 100), 2)

    return {
        "cell_to_link_mapping": mapping,
        "confidence_scores_percent": confidence_scores,
        "total_links_detected": len(clusters)
    }

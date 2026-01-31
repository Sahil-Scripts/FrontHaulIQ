from fastapi import APIRouter
import os
import numpy as np

from models.data_loader import load_cell_data
from engines.topology_engine import run_topology_pipeline
from engines.capacity_optimizer import calculate_required_capacity
from engines.demand_reconstruction import reconstruct_demand

router = APIRouter(prefix="/capacity", tags=["Capacity Engine"])


@router.get("/")
def capacity():

    data_path = os.path.join("..", "data", "raw")
    cell_data = load_cell_data(data_path)

    if not cell_data:
        return {"error": "No data found"}

    topology = run_topology_pipeline()

    if "cell_to_link_mapping" not in topology:
        return {"error": "Topology detection failed"}

    results = {}

    for link_name, cell_files in topology["cell_to_link_mapping"].items():

        signals = []

        for file_name in cell_files:
            if file_name in cell_data:
                df = cell_data[file_name]
                numeric = df.select_dtypes(include=[np.number])
                if numeric.shape[1] > 0:
                    signals.append(numeric.iloc[:, 0].values)

        if not signals:
            continue

        min_len = min(len(x) for x in signals)
        trimmed = [x[:min_len] for x in signals]
        aggregated = np.sum(trimmed, axis=0)

        # ---------- Hidden Demand Reconstruction ----------
        reconstruction = reconstruct_demand(aggregated)
        reconstructed_signal = reconstruction["reconstructed_signal"]

        # ---------- Capacity Calculations ----------
        no_buffer_observed = calculate_required_capacity(
            aggregated,
            buffer_size=0
        )

        no_buffer_reconstructed = calculate_required_capacity(
            reconstructed_signal,
            buffer_size=0
        )

        buffer_size = np.mean(aggregated) * 0.2

        buffer_observed = calculate_required_capacity(
            aggregated,
            buffer_size=buffer_size
        )

        buffer_reconstructed = calculate_required_capacity(
            reconstructed_signal,
            buffer_size=buffer_size
        )

        # ---------- Final Output ----------
        results[link_name] = {
            "cells": cell_files,
            "peak_gbps": float(np.max(aggregated)),
            "p99_gbps": float(np.percentile(aggregated, 99)),

            "clipping_detected": reconstruction["clipping_detected"],
            "clipping_ratio_percent": round(reconstruction["clipping_ratio"] * 100, 3),

            "no_buffer_observed": no_buffer_observed,
            "no_buffer_reconstructed": no_buffer_reconstructed,

            "buffer_observed": buffer_observed,
            "buffer_reconstructed": buffer_reconstructed
        }

    return results

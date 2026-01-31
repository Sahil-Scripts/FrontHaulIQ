import numpy as np
from engines.queue_simulator import simulate_queue

def calculate_required_capacity(signal, loss_threshold=0.01, buffer_size=0):

    p99 = np.percentile(signal, 99)
    max_val = np.max(signal)

    test_capacity = p99 * 0.8

    while test_capacity <= max_val * 1.3:

        result = simulate_queue(signal, test_capacity, buffer_size)

        if result["loss_ratio"] <= loss_threshold:
            return {
                "recommended_capacity_gbps": round(float(test_capacity), 3),
                "packet_loss_percent": round(result["loss_ratio"] * 100, 4)
            }

        test_capacity *= 1.02

    return {
        "recommended_capacity_gbps": round(float(max_val), 3),
        "packet_loss_percent": 100
    }

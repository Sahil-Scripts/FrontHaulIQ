import numpy as np

def detect_clipping(signal, tolerance=0.01):

    max_val = np.max(signal)
    threshold = max_val * (1 - tolerance)

    clipped_indices = np.where(signal >= threshold)[0]

    clipping_ratio = len(clipped_indices) / len(signal)

    return {
        "clipping_detected": clipping_ratio > 0.02,  # 2% slots clipped
        "clipping_ratio": clipping_ratio,
        "clipping_value": max_val
    }


def reconstruct_demand(signal):

    clipping_info = detect_clipping(signal)

    if not clipping_info["clipping_detected"]:
        return {
            "reconstructed_signal": signal,
            "clipping_detected": False,
            "clipping_ratio": clipping_info["clipping_ratio"]
        }

    max_val = clipping_info["clipping_value"]

    # Simple linear uplift model
    uplift_factor = 1.05

    reconstructed = np.where(
        signal >= max_val * 0.99,
        signal * uplift_factor,
        signal
    )

    return {
        "reconstructed_signal": reconstructed,
        "clipping_detected": True,
        "clipping_ratio": clipping_info["clipping_ratio"]
    }

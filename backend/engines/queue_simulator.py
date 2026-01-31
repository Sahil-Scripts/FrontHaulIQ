import numpy as np

def simulate_queue(signal, capacity, buffer_size=0):

    queue = 0
    drops = 0
    total_slots = len(signal)
    buffer_history = []

    for value in signal:

        incoming = value
        outgoing = capacity

        queue = max(0, queue + incoming - outgoing)

        if queue > buffer_size:
            drops += 1
            queue = buffer_size  # clamp to buffer

        buffer_history.append(queue)

    loss_ratio = drops / total_slots

    return {
        "loss_ratio": loss_ratio,
        "buffer_history": buffer_history
    }

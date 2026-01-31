import numpy as np
import pandas as pd

def compute_correlation(cell_data):

    signals = []
    cell_names = []

    for name, df in cell_data.items():

        numeric = df.select_dtypes(include=[np.number])

        if numeric.shape[1] > 0:
            signals.append(numeric.iloc[:, 0].values)
            cell_names.append(name)

    min_len = min(len(x) for x in signals)
    trimmed = [x[:min_len] for x in signals]

    matrix = np.corrcoef(trimmed)

    return matrix, cell_names

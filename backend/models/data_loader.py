import pandas as pd
import os

def load_cell_data(data_folder="data/raw"):
    cell_data = {}

    for file in os.listdir(data_folder):
        if file.endswith(".dat"):
            path = os.path.join(data_folder, file)
            df = pd.read_csv(path, sep=None, engine="python")
            cell_data[file] = df

    return cell_data

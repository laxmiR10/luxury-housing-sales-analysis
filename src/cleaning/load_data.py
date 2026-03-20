import pandas as pd
from src.config import DATA_RAW_PATH

def load_raw_data():
    df = pd.read_csv(DATA_RAW_PATH)
    return df

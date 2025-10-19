# Simulated Google Analytics connector
import pandas as pd
from pathlib import Path

def fetch_ga_csv(path='data/google_analytics.csv'):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Sample GA CSV not found at {path}")
    return pd.read_csv(path)

if __name__ == '__main__':
    print(fetch_ga_csv().head())

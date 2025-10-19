# Simulated Salesforce connector
import pandas as pd
from pathlib import Path

def fetch_salesforce_csv(path='data/salesforce.csv'):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Sample salesforce CSV not found at {path}")
    return pd.read_csv(path)

if __name__ == '__main__':
    print(fetch_salesforce_csv().head())

# Simulated Shopify connector
# In production, replace this function with calls to Shopify API (using shopify-python or requests)
import pandas as pd
from pathlib import Path

def fetch_shopify_csv(path='data/shopify.csv'):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Sample shopify CSV not found at {path}")
    return pd.read_csv(path)

if __name__ == '__main__':
    df = fetch_shopify_csv()
    print(df.head())

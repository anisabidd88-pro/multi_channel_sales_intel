# Simulated Stripe connector
import pandas as pd
from pathlib import Path

def fetch_stripe_csv(path='data/stripe.csv'):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Sample stripe CSV not found at {path}")
    return pd.read_csv(path)

if __name__ == '__main__':
    print(fetch_stripe_csv().head())

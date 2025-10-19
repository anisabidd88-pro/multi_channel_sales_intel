import pandas as pd
from src.utils.db import get_engine
from pathlib import Path

def load_to_sqlite():
    engine = get_engine()
    data_dir = Path(__file__).resolve().parents[2] / 'data'

    shopify = pd.read_csv(data_dir / 'shopify.csv')
    stripe = pd.read_csv(data_dir / 'stripe.csv')
    salesforce = pd.read_csv(data_dir / 'salesforce.csv')
    ga = pd.read_csv(data_dir / 'google_analytics.csv')

    # Basic cleaning: trim column names, strip whitespace
    for df in [shopify, stripe, salesforce, ga]:
        df.columns = [c.strip() for c in df.columns]

    # Write to sqlite raw tables
    shopify.to_sql('raw_shopify', engine, if_exists='replace', index=False)
    stripe.to_sql('raw_stripe', engine, if_exists='replace', index=False)
    salesforce.to_sql('raw_salesforce', engine, if_exists='replace', index=False)
    ga.to_sql('raw_ga', engine, if_exists='replace', index=False)

    print('Loaded raw tables into SQLite at', engine.url)

if __name__ == '__main__':
    load_to_sqlite()

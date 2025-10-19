import pandas as pd
import numpy as np
from src.utils.db import get_engine
from sqlalchemy import text

def transform_and_clean():
    engine = get_engine()
    # Load raw tables
    shopify = pd.read_sql_table('raw_shopify', engine)
    stripe = pd.read_sql_table('raw_stripe', engine)
    salesforce = pd.read_sql_table('raw_salesforce', engine)
    ga = pd.read_sql_table('raw_ga', engine)

    # Standardize dates
    shopify['order_date'] = pd.to_datetime(shopify['order_date'], errors='coerce')
    stripe['paid_at'] = pd.to_datetime(stripe['paid_at'], errors='coerce')
    ga['session_date'] = pd.to_datetime(ga['session_date'], errors='coerce')

    # Drop exact duplicates
    shopify = shopify.drop_duplicates()
    stripe = stripe.drop_duplicates()
    salesforce = salesforce.drop_duplicates()
    ga = ga.drop_duplicates()

    # Trim whitespace in string columns
    for df in [shopify, stripe, salesforce, ga]:
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].astype(str).str.strip()

    # Create dim_products
    dim_products = (shopify[['product_id', 'product_name', 'price']]
                    .drop_duplicates(subset=['product_id'])
                    .copy())
    # fill missing product names
    dim_products['product_name'] = dim_products['product_name'].fillna('UNKNOWN')
    # ensure price numeric
    dim_products['price'] = pd.to_numeric(dim_products['price'], errors='coerce').fillna(0.0)

    # Create fct_sales by merging sources on order_id
    fct = shopify.merge(stripe, how='left', on='order_id', suffixes=('', '_stripe'))
    fct = fct.merge(salesforce[['order_id','account_name','sales_rep','region']], how='left', on='order_id')
    fct = fct.merge(ga[['order_id','traffic_source','session_date']], how='left', on='order_id')

    # Compute sale amounts (prefer Stripe amount if available)
    fct['price'] = pd.to_numeric(fct['price'], errors='coerce').fillna(0.0)
    fct['quantity'] = pd.to_numeric(fct['quantity'], errors='coerce').fillna(1)
    fct['computed_total'] = fct['quantity'] * fct['price']
    fct['amount'] = pd.to_numeric(fct['amount'], errors='coerce')
    # if stripe amount present and > 0, use it; otherwise use computed_total
    fct['total_amount'] = np.where(fct['amount'].notna() & (fct['amount']>0), fct['amount'], fct['computed_total'])

    # Sale date: use order_date; if missing, fallback to paid_at or session_date
    fct['sale_date'] = pd.to_datetime(fct['order_date'])
    fct['sale_date'] = fct['sale_date'].fillna(pd.to_datetime(fct['paid_at'], errors='coerce'))
    fct['sale_date'] = fct['sale_date'].fillna(pd.to_datetime(fct['session_date'], errors='coerce'))

    # Handle missing values for important columns
    fct['product_id'] = fct['product_id'].fillna('UNKNOWN')
    fct['customer_id'] = fct['customer_id'].fillna('UNKNOWN')
    fct['account_name'] = fct['account_name'].fillna('UNKNOWN')
    fct['sales_rep'] = fct['sales_rep'].fillna('UNASSIGNED')
    fct['region'] = fct['region'].fillna('UNKNOWN')

    # Keep and rename columns for fact table
    fct_sales = fct[['order_id','product_id','product_name','quantity','price','total_amount','sale_date','customer_id','account_name','sales_rep','region','traffic_source','charge_id','customer_email']]
    # Convert sale_date to date only for aggregates
    fct_sales['sale_date'] = pd.to_datetime(fct_sales['sale_date']).dt.date

    # Write cleaned tables back to DB
    dim_products.to_sql('dim_products', engine, if_exists='replace', index=False)
    fct_sales.to_sql('fct_sales', engine, if_exists='replace', index=False)

    print('Transformation complete — dim_products and fct_sales created.')

if __name__ == '__main__':
    transform_and_clean()

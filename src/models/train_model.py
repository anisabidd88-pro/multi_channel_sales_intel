import pandas as pd
import numpy as np
from src.utils.db import get_engine
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from joblib import dump
import os

def train_trending_model():
    engine = get_engine()
    df = pd.read_sql_table('fct_sales', engine)
    # basic aggregation: weekly sales per product_id
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    df = df.sort_values(['product_id','sale_date'])
    df['week'] = df['sale_date'].dt.to_period('W').apply(lambda r: r.start_time)
    agg = df.groupby(['product_id','week'])['total_amount'].sum().reset_index()
    # pivot to wide format: last 4 weeks as features (this demo dataset is small)
    agg['week'] = pd.to_datetime(agg['week'])
    agg = agg.sort_values(['product_id','week'])
    # create lag features
    agg['lag_1'] = agg.groupby('product_id')['total_amount'].shift(1).fillna(0)
    agg['lag_2'] = agg.groupby('product_id')['total_amount'].shift(2).fillna(0)
    agg['lag_3'] = agg.groupby('product_id')['total_amount'].shift(3).fillna(0)
    agg['lag_4'] = agg.groupby('product_id')['total_amount'].shift(4).fillna(0)
    agg['target_next_week'] = agg.groupby('product_id')['total_amount'].shift(-1).fillna(0)

    features = ['lag_1','lag_2','lag_3','lag_4']
    X = agg[features].fillna(0)
    y = agg['target_next_week'].fillna(0)

    if len(X) < 2 or X[features].sum().sum() == 0:
        print('Not enough data to train a meaningful model — creating a trivial model that predicts mean.')
        # fallback model: predict mean
        class MeanModel:
            def fit(self, X, y): pass
            def predict(self, X): return np.repeat(y.mean(), len(X))
        model = MeanModel()
        model.fit(X,y)
    else:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = RandomForestRegressor(n_estimators=50, random_state=42)
        model.fit(X_train, y_train)
        print('Train R2 (approx):', model.score(X_train, y_train))

    out_dir = os.path.join(os.path.dirname(__file__), '../../models')
    os.makedirs(out_dir, exist_ok=True)
    dump(model, os.path.join(out_dir, 'trending_model.joblib'))
    print('Saved model to', os.path.join(out_dir, 'trending_model.joblib'))

if __name__ == '__main__':
    train_trending_model()

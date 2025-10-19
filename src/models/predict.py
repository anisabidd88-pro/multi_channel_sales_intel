import pandas as pd
from joblib import load
from src.utils.db import get_engine
import numpy as np

def predict_next_week_top_n(n=5):
    engine = get_engine()
    df = pd.read_sql_table('fct_sales', engine)
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    df = df.sort_values(['product_id','sale_date'])
    df['week'] = df['sale_date'].dt.to_period('W').apply(lambda r: r.start_time)
    agg = df.groupby(['product_id','week'])['total_amount'].sum().reset_index()
    agg = agg.sort_values(['product_id','week'])
    agg['lag_1'] = agg.groupby('product_id')['total_amount'].shift(1).fillna(0)
    agg['lag_2'] = agg.groupby('product_id')['total_amount'].shift(2).fillna(0)
    agg['lag_3'] = agg.groupby('product_id')['total_amount'].shift(3).fillna(0)
    agg['lag_4'] = agg.groupby('product_id')['total_amount'].shift(4).fillna(0)
    latest = agg.groupby('product_id').tail(1)
    features = ['lag_1','lag_2','lag_3','lag_4']
    X = latest[features].fillna(0)
    model_path = os.path.join(os.path.dirname(__file__), '../../models/trending_model.joblib')
    try:
        model = load(model_path)
        preds = model.predict(X)
    except Exception as e:
        print('Unable to load model:', e)
        preds = np.repeat(latest['total_amount'].mean(), len(X))

    latest['pred_next_week'] = preds
    top = latest.sort_values('pred_next_week', ascending=False).head(n)[['product_id','pred_next_week']]
    return top

if __name__ == '__main__':
    print(predict_next_week_top_n().to_string(index=False))

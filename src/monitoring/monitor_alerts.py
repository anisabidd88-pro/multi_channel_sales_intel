import pandas as pd
import numpy as np
import os
from src.utils.db import get_engine
from scipy import stats
from datetime import datetime

def check_anomalies(z_thresh=2.5):
    engine = get_engine()
    df = pd.read_sql_table('fct_sales', engine)
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    daily = df.groupby('sale_date')['total_amount'].sum().reset_index()
    if len(daily) < 3:
        print('Not enough data to check anomalies.')
        return []
    daily['z'] = stats.zscore(daily['total_amount'].fillna(0))
    anomalies = daily[daily['z'].abs() > z_thresh]
    alerts = []
    for _, row in anomalies.iterrows():
        msg = f"{datetime.now().isoformat()} - Anomaly detected for date {row['sale_date'].date()}: total_amount={row['total_amount']:.2f}, z={row['z']:.2f}"
        alerts.append(msg)
    if alerts:
        out = os.path.join(os.path.dirname(__file__), '../../data/alerts.log')
        with open(out, 'a') as f:
            for a in alerts:
                f.write(a + '\n')
        print('Wrote', len(alerts), 'alerts to', out)
    else:
        print('No anomalies detected.')
    return alerts

if __name__ == '__main__':
    check_anomalies()

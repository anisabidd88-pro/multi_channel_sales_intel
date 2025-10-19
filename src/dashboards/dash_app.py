import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd
from src.utils.db import get_engine
import os
from src.models.predict import predict_next_week_top_n

app = dash.Dash(__name__)
server = app.server

def load_data():
    engine = get_engine()
    df = pd.read_sql_table('fct_sales', engine)
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    return df

df = load_data()
total_by_date = df.groupby('sale_date')['total_amount'].sum().reset_index()
top_products = df.groupby('product_name')['total_amount'].sum().reset_index().sort_values('total_amount', ascending=False).head(10)

fig_time = px.line(total_by_date, x='sale_date', y='total_amount', title='Total Sales Over Time')
fig_top = px.bar(top_products, x='product_name', y='total_amount', title='Top Products by Sales')

# predictions
try:
    preds = predict_next_week_top_n(10)
    preds_html = preds.to_html(index=False)
except Exception as e:
    preds_html = f"<pre>Error generating predictions: {e}</pre>"

app.layout = html.Div([
    html.H1('Multi-Channel Sales Intelligence — Demo'),
    dcc.Graph(figure=fig_time),
    dcc.Graph(figure=fig_top),
    html.H2('Top predicted products next week'),
    html.Div(dcc.Markdown('''The table below shows predicted sales for the next week (demo model).''')),
    html.Div(dcc.Markdown(preds_html, dangerously_allow_html=True))
], style={'maxWidth':'1200px','margin':'auto'})

if __name__ == '__main__':
    app.run_server(debug=True)

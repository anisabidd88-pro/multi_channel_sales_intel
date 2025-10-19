# 🧠 Multi-Channel Sales Intelligence System

A full-stack **Sales Intelligence & Analytics** platform that integrates data from multiple sources — **Shopify, Stripe, Salesforce, and Google Analytics** — into a unified data model for advanced analysis, machine learning predictions, and real-time monitoring.

 
## 🚀 Overview

This project automates the entire sales data workflow — from ingestion to prediction — providing business teams with a **360° view of performance** and **data-driven insights** to boost decision-making.

The system performs:
- Multi-channel data integration via APIs and connectors
- Automated ETL (Extract, Transform, Load) pipelines
- Unified analytics-ready database modeling with dbt
- Machine learning predictions for trending products & demand
- Interactive dashboards with Plotly Dash and Power BI
- Real-time anomaly detection and alerts

 
## 🧩 Architecture



Data Sources → ETL → Unified Database → ML → Dashboard → Monitoring


### Components:

| Layer | Description | Key Files |
|-------|--------------|------------|
| **Data Sources** | Shopify, Stripe, Salesforce, Google Analytics CSVs or APIs | `src/connectors/` |
| **ETL / Data Pipeline** | Cleans and unifies data into SQLite DB | `src/etl/load_raw.py`, `src/etl/transform_sql.py` |
| **Database / Models** | dbt models and SQL schema | `dbt_project/`, `data/db.sqlite` |
| **Machine Learning** | Predicts trending products & seasonal demand | `src/models/train_model.py` |
| **Visualization** | Interactive Dash & Power BI dashboards | `src/dashboards/app.py` |
| **Monitoring** | Detects sales anomalies & sends alerts | `src/monitoring/monitor_alerts.py` |

 
## 🗂️ Project Structure



multi_channel_sales_intel/
│
├── data/ # Local SQLite DB & sample CSVs
├── dbt_project/ # dbt data models & tests
├── src/
│ ├── connectors/ # API connectors / CSV fetchers
│ ├── etl/ # Extract, transform, load scripts
│ ├── models/ # ML training & prediction
│ ├── dashboards/ # Dash web app
│ ├── monitoring/ # Alert & anomaly detection
│ └── utils/ # Helper utilities (DB engine, logging)
│
├── scripts/ # Shell scripts for automation
├── requirements.txt # Python dependencies
├── README.md # Documentation
└── .env.example # Environment variable template


 
## ⚙️ Setup & Installation

### 1️⃣ Clone the repository
  
git clone https://github.com/anisabidd88-pro/multi_channel_sales_intel.git
cd multi_channel_sales_intel

2️⃣ Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment variables

Copy .env.example to .env and update paths or API keys if needed.

🧮 Running the Pipeline
1️⃣ Load and transform raw data
python src/etl/load_raw.py
python src/etl/transform_sql.py

2️⃣ Train the ML model
python src/models/train_model.py

3️⃣ Launch the dashboard
python src/dashboards/app.py


→ Access at http://127.0.0.1:8050

4️⃣ Start monitoring alerts
python src/monitoring/monitor_alerts.py

📊 Features

✅ Automated ETL pipeline – cleans, merges & stores sales data
✅ Unified data warehouse – all channels in one database
✅ Machine learning predictions – top trending products, seasonal forecasts
✅ Interactive dashboards – real-time KPIs & insights
✅ Alert system – detects unusual sales behavior automatically
✅ dbt testing – ensures data reliability & consistency

🧠 Machine Learning Details

The model uses a RandomForestRegressor trained on historical weekly sales data.
It predicts the expected demand for each product for the coming weeks.

Features used:

Lag-based sales features (lag_1, lag_2, lag_3, lag_4)

Product & time-based aggregations

Seasonal patterns

The trained model is saved as:

models/trending_model.joblib

📈 Dashboards

Built using Plotly Dash and optionally Power BI.
Includes:

🛍️ Sales over time (by product / channel)

📊 Top-selling products

🌎 Performance by region

⚠️ Alerts for anomalies

🔔 Monitoring System

monitor_alerts.py continuously checks sales data.
If an anomaly (spike/drop) is detected, it logs an alert to:

data/alerts.log

🧰 Technologies Used
Category	Tools
Language	Python 3.11
Data Processing	pandas, numpy, dbt
Database	SQLite
Machine Learning	scikit-learn
Visualization	Plotly Dash, Power BI
Monitoring	logging, schedule
Automation	Fivetran (optional), Shell scripts
📚 Future Improvements

Integrate live APIs (Shopify, Stripe, Salesforce)

Add cloud database (PostgreSQL / BigQuery)

Real-time ML retraining with Airflow

Slack / Email alert notifications

User authentication on dashboards

👤 Author

Anis Abid

🪪 License

This project is licensed under the MIT License – see the LICENSE
 file for details.
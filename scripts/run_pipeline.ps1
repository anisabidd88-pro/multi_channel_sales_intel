# PowerShell script
python -m src.etl.load_raw
python -m src.etl.transform_sql
python -m src.models.train_model

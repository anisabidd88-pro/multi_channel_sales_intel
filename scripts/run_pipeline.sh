#!/usr/bin/env bash
set -e
echo "1) Loading raw CSVs into SQLite..."
python -m src.etl.load_raw
echo "2) Transforming and cleaning..."
python -m src.etl.transform_sql
echo "3) Training ML model..."
python -m src.models.train_model
echo "Pipeline finished. DB available at data/db.sqlite"

"""
run_and_export.py
Run a SQL query and export results to CSV or Excel.

Usage:
    python run_and_export.py --sql "sql/my_query.sql" --output "output/results.xlsx"
"""

import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

import pandas as pd
import pyodbc
import yaml


def load_config(path="config/config.yaml"):
    with open(path) as f:
        return yaml.safe_load(f)


def run_and_export(sql_file: str, output_path: str, config_path: str = "config/config.yaml"):
    config = load_config(config_path)
    db = config["database"]

    conn_str = (
        f"DRIVER={{{db['driver']}}};"
        f"SERVER={db['server']};"
        f"DATABASE={db['database']};"
        f"Trusted_Connection=yes;"
    )

    print(f"Connecting to {db['server']} / {db['database']}...")
    sql = Path(sql_file).read_text()

    with pyodbc.connect(conn_str) as conn:
        df = pd.read_sql(sql, conn)

    print(f"Retrieved {len(df)} rows.")
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    if out.suffix == ".xlsx":
        df.to_excel(out, index=False)
    else:
        df.to_csv(out, index=False)

    print(f"Saved to: {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sql", required=True, help="Path to .sql file")
    parser.add_argument("--output", required=True, help="Output path (.xlsx or .csv)")
    parser.add_argument("--config", default="config/config.yaml")
    args = parser.parse_args()

    run_and_export(args.sql, args.output, args.config)

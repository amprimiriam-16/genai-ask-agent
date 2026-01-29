import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "sample_data"

def load_kpi_table():
    df = pd.read_csv(DATA_DIR / "div_oiv_dr.csv")
    return df

def load_stock_params():
    df = pd.read_csv(DATA_DIR / "stock_parameters.csv")
    return df

def query_div_last_month(product: str, region: str):
    df = load_kpi_table()
    out = df[(df["product"] == product) & (df["region"] == region)]
    return out.tail(1).to_dict(orient="records")

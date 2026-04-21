# =========================
# main.py
# =========================
from extract import extract_from_csv, extract_from_api
from transform import transform_data
from load import load_data


def run_etl(source="csv"):
    if source == "csv":
        df = extract_from_csv("data/sample_data.csv")
    else:
        df = extract_from_api("https://jsonplaceholder.typicode.com/users")

    df = transform_data(df)
    load_data(df)


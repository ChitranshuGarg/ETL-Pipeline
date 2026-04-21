# =========================
# extract.py
# =========================
import pandas as pd
import requests


def extract_from_csv(file_path):
    return pd.read_csv(file_path)


def extract_from_api(api_url):
    response = requests.get(api_url)
    data = response.json()

    if isinstance(data, list):
        return pd.DataFrame(data)
    elif isinstance(data, dict) and 'data' in data:
        return pd.DataFrame(data['data'])
    else:
        return pd.json_normalize(data)



# =========================
# transform.py
# =========================
def transform_data(df):
    df = df.dropna()
    df.columns = [col.lower() for col in df.columns]

    if 'salary' in df.columns:
        df['salary'] = df['salary'].astype(float)
        df['salary_in_lakhs'] = df['salary'] / 100000

    return df

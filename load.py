# =========================
# load.py
# =========================
import mysql.connector
from config import DB_CONFIG


def load_data(df, table_name="employees"):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id INT,
            name VARCHAR(255),
            department VARCHAR(255),
            salary FLOAT,
            salary_in_lakhs FLOAT
        )
    """)

    for _, row in df.iterrows():
        cursor.execute(f"""
            INSERT INTO {table_name}
            (id, name, department, salary, salary_in_lakhs)
            VALUES (%s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()


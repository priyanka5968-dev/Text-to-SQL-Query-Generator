import sqlite3
import pandas as pd
import os

# Build correct absolute path to data/sample.db
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # goes up from /app to /Text-to-SQL
DB_PATH = os.path.join(BASE_DIR, "data", "sample.db")

def run_query(query: str):
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(query, conn)
        return df
    except Exception as e:
        return str(e)
    finally:
        conn.close()


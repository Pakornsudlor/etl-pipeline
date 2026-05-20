import os
import pandas as pd
from sqlalchemy import create_engine

# EXTRACT
def extract(filepath):
    if filepath.endswith(".csv"):
        df = pd.read_csv(filepath)
    else:
        df = pd.read_excel(filepath)
    return df

# TRANSFORM
def transform(df):
    # write your cleaning logic here
    return df

# LOAD
def load(df, table_name):
    db_url = os.getenv("DB_URL")
    engine = create_engine(db_url)
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows to {table_name}")

if __name__ == "__main__":
    df = extract("data/plant2.csv")
    df = transform(df)
    load(df, "plant_process_log")

"""
Roche Coding Session - Airflow Solution (Tasks)
Author: Arun Kumar Sathiya Moorthy
"""
import pandas as pd
import sqlite3
from pathlib import Path

def extract_transform():
    users = pd.read_csv("data/raw/users.csv")
    orders = pd.read_csv("data/raw/orders.csv")
    merged = pd.merge(users, orders, on="user_id", how="inner")
    merged["order_category"] = merged["amount"].apply(lambda x: "High" if x >= 100 else "Low")
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    merged.to_csv("data/processed/merged.csv", index=False)
    print(f"Extracted & transformed {len(merged)} rows.")
    return "data/processed/merged.csv"

def load_to_sqlite():
    df = pd.read_csv("data/processed/merged.csv")
    conn = sqlite3.connect("data/processed/analytics_airflow.sqlite")
    df.to_sql("user_orders", conn, if_exists="replace", index=False)
    conn.close()
    print("Loaded to SQLite (analytics_airflow.sqlite).")

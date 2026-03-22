import pandas as pd
import sqlite3

# Connect to SQLite database (creates it if it doesn't exist)
conn = sqlite3.connect("data/pipeline.db")
cursor = conn.cursor()

# Create tables from SQL file
with open("sql/create_tables.sql", "r") as f:
    cursor.executescript(f.read())
print("✅ Tables created!")

# Load curated data
df = pd.read_csv("data/curated/symbols_curated.csv")

# Load dim_exchange
exchanges = df[["listing_exchange"]].drop_duplicates().reset_index(drop=True)
exchanges.to_sql("dim_exchange", conn, if_exists="replace", index=False)
print(f"✅ dim_exchange loaded — {len(exchanges)} rows")

# Load dim_category
categories = df[["market_category"]].drop_duplicates().reset_index(drop=True)
categories.to_sql("dim_category", conn, if_exists="replace", index=False)
print(f"✅ dim_category loaded — {len(categories)} rows")

# Load fact_stocks
fact = df[["symbol", "security_name", "listing_exchange", 
           "market_category", "etf", "financial_status"]]
fact.to_sql("fact_stocks", conn, if_exists="replace", index=False)
print(f"✅ fact_stocks loaded — {len(fact)} rows")

conn.commit()
conn.close()
print("\n🏁 Database load complete!")

import sqlite3
import pandas as pd

conn = sqlite3.connect("data/pipeline.db")

print("📊 Sample Stocks:")
df = pd.read_sql("SELECT * FROM fact_stocks LIMIT 5", conn)
print(df)

print("\n📊 Stocks by Exchange:")
df2 = pd.read_sql("""
    SELECT listing_exchange, COUNT(*) as total_stocks 
    FROM fact_stocks 
    GROUP BY listing_exchange 
    ORDER BY total_stocks DESC
""", conn)
print(df2)

print("\n📊 ETF vs Non-ETF:")
df3 = pd.read_sql("""
    SELECT etf, COUNT(*) as count 
    FROM fact_stocks 
    GROUP BY etf
""", conn)
print(df3)

conn.close()

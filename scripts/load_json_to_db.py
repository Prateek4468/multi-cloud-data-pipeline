import pandas as pd
import sqlite3

conn = sqlite3.connect("data/pipeline.db")

# Load from staging
df = pd.read_csv("data/staging/company_staging.csv")

# Save as dim_company table
df.to_sql("dim_company", conn, if_exists="replace", index=False)

print("✅ dim_company table created!")
print(f"Rows: {len(df)}")
print(f"Columns: {df.columns.tolist()}")

conn.commit()
conn.close()

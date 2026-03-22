import pandas as pd

# Load from landing
df = pd.read_csv("data/landing/symbols_valid_meta.csv")

print("🔄 Starting transformation...\n")

# Step 1 - Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("✅ Column names cleaned")

# Step 2 - Fill nulls
df["financial_status"] = df["financial_status"].fillna("Unknown")
df["cqs_symbol"] = df["cqs_symbol"].fillna("N/A")
print("✅ Null values handled")

# Step 3 - Save to staging
df.to_csv("data/staging/symbols_staging.csv", index=False)
print("✅ Data saved to staging!")
print(f"\nShape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")

import json
import pandas as pd

# Load JSON from landing
with open("data/landing/company_info.json", "r") as f:
    data = json.load(f)

df = pd.DataFrame(data)

print("🔄 Starting JSON transformation...\n")
print(f"Raw shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Step 1 - Handle nulls
df["employees"] = df["employees"].fillna("Unknown")
df["pe_ratio"] = df["pe_ratio"].fillna("0")
df["dividend_yield"] = df["dividend_yield"].fillna("0")

# Step 2 - Convert market cap to billions (easier to read)
df["market_cap_billions"] = df["market_cap"].astype(float) / 1_000_000_000
df["market_cap_billions"] = df["market_cap_billions"].round(2)
df = df.drop(columns=["market_cap"])

# Step 3 - Lowercase column names
df.columns = df.columns.str.lower()

# Step 4 - Save to staging
df.to_csv("data/staging/company_staging.csv", index=False)

print("✅ Nulls handled")
print("✅ Market cap converted to billions")
print("✅ Saved to staging!")
print(f"\n{df}")

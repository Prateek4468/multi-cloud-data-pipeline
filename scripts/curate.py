import pandas as pd

# Load from staging
df = pd.read_csv("data/staging/symbols_staging.csv")

print("⚙️ Creating curated dataset...\n")

# Step 1 - Keep only relevant columns
df_curated = df[["symbol", "security_name", 
                  "listing_exchange", "market_category", 
                  "etf", "financial_status"]]

# Step 2 - Filter only active Nasdaq traded stocks
df_curated = df_curated[df["nasdaq_traded"] == "Y"]

# Step 3 - Save to curated
df_curated.to_csv("data/curated/symbols_curated.csv", index=False)

print("✅ Curated dataset saved!")
print(f"Rows: {df_curated.shape[0]}")
print(f"Columns: {df_curated.columns.tolist()}")

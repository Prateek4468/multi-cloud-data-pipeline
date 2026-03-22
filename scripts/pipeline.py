import pandas as pd
from datetime import datetime

# Log setup
log_file = "logs/run_log.txt"
run_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log(message):
    print(message)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{run_time}] {message}\n")

log("🚀 Pipeline started...")

# Step 1 - Ingest
df = pd.read_csv("data/landing/symbols_valid_meta.csv")
log(f"✅ Ingestion complete — {df.shape[0]} rows loaded")

# Step 2 - Validate
nulls = df.isnull().sum().sum()
duplicates = df.duplicated().sum()
log(f"✅ Validation complete — Nulls: {nulls}, Duplicates: {duplicates}")

# Step 3 - Transform
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["financial_status"] = df["financial_status"].fillna("Unknown")
df["cqs_symbol"] = df["cqs_symbol"].fillna("N/A")
df.to_csv("data/staging/symbols_staging.csv", index=False)
log("✅ Transformation complete — saved to staging")

# Step 4 - Curate
df_curated = df[["symbol", "security_name", "listing_exchange",
                  "market_category", "etf", "financial_status"]]
df_curated = df_curated[df["nasdaq_traded"] == "Y"]
df_curated.to_csv("data/curated/symbols_curated.csv", index=False)
log(f"✅ Curation complete — {df_curated.shape[0]} rows saved to curated")

log("🏁 Pipeline finished!\n")

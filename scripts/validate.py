import pandas as pd

file_path = "data/landing/symbols_valid_meta.csv"
df = pd.read_csv(file_path)

print("🔍 Running Data Quality Checks...\n")

# Check 1 - Null values
print("1️⃣ Null Values per Column:")
print(df.isnull().sum())

# Check 2 - Duplicate rows
duplicates = df.duplicated().sum()
print(f"\n2️⃣ Duplicate Rows: {duplicates}")

# Check 3 - Data types
print(f"\n3️⃣ Column Data Types:")
print(df.dtypes)

print("\n✅ Validation complete!")

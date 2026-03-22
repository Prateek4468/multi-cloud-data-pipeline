import pandas as pd

# Load the CSV from landing
file_path = "data/landing/symbols_valid_meta.csv"

df = pd.read_csv(file_path)

# Basic info
print("✅ File loaded successfully!")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print(f"\nColumn Names:\n{df.columns.tolist()}")
print(f"\nFirst 5 rows:\n{df.head()}")

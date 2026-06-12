import pandas as pd
from pathlib import Path
from utils import load_config

config = load_config()

# File path
file_path = Path(config["raw_file"])

# Read CSV
df = pd.read_csv(file_path, encoding='latin1')

print("=" * 50)
print("DATA PROFILING REPORT")
print("=" * 50)

# Row & Column Count
print(f"\nRows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# Column Names
print("\nColumn Names:")
for col in df.columns:
    print(f"- {col}")

# Data Types
print("\nData Types:")
print(df.dtypes)

# Null Values
print("\nNull Values:")
print(df.isnull().sum())

# Duplicate Records
duplicates = df.duplicated().sum()
print(f"\nDuplicate Records: {duplicates}")

# Sample Data
print("\nFirst 5 Rows:")
print(df.head())

print("\nProfiling Completed Successfully.")

import pandas as pd
from pathlib import Path
from utils import load_config

config = load_config()

# -------------------------
# Paths
# -------------------------

input_file = Path(config["valid_file"])

output_file = Path(config["clean_file"])

# -------------------------
# Read Data
# -------------------------

df = pd.read_csv(input_file, encoding="latin1")

# -------------------------
# Date Standardization
# -------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Ship Date"] = pd.to_datetime(df["Ship Date"])
# -------------------------
# Text Standardization
# -------------------------

text_columns = [
    "Region",
    "State",
    "Category",
    "Sub-Category"
]

for col in text_columns:
    df[col] = (
        df[col]
        .astype(str)
        .str.strip()
        .str.upper()
    )

# -------------------------
# Derived Business Columns
# -------------------------

df["ORDER_YEAR"] = df["Order Date"].dt.year

df["ORDER_MONTH"] = df["Order Date"].dt.month

df["ORDER_QUARTER"] = (
    "Q" + df["Order Date"].dt.quarter.astype(str)
)

df["PROFIT_MARGIN"] = (
    (df["Profit"] / df["Sales"]) * 100
).round(2)


df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")

df["Ship Date"] = df["Ship Date"].dt.strftime("%Y-%m-%d")


# -------------------------
# Save Output
# -------------------------

df.to_csv(output_file, index=False)

print("Cleaning completed successfully.")
print(f"Output rows: {len(df)}")
print(f"Output file: {output_file}")

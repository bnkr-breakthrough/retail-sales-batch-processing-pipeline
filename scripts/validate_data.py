import pandas as pd
from pathlib import Path
from datetime import datetime
from utils import load_config

config = load_config()

# -------------------------
# Paths
# -------------------------

raw_file = Path(config["raw_file"])

processed_file = Path(config["valid_file"])

rejected_file = Path(config["rejected_file"])

log_file = Path(config["log_file"])

report_file = Path(config["report_file"])

# -------------------------
# Read Data
# -------------------------

df = pd.read_csv(raw_file, encoding="latin1")

total_records = len(df)

# -------------------------
# Validation Rules
# -------------------------

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Create validation condition
valid_condition = (
    (df["Sales"] > 0) &
    (df["Quantity"] > 0) &
    (df["Ship Date"] >= df["Order Date"])
)

valid_df = df[valid_condition]

rejected_df = df[~valid_condition]

# -------------------------
# Save Files
# -------------------------

valid_df.to_csv(processed_file, index=False)

rejected_df.to_csv(rejected_file, index=False)

# -------------------------
# Logging
# -------------------------

timestamp = datetime.now()

log_message = f"""
==================================
Pipeline Run : {timestamp}
==================================
Total Records     : {total_records}
Valid Records     : {len(valid_df)}
Rejected Records  : {len(rejected_df)}
==================================
"""

with open(log_file, "a") as log:
    log.write(log_message)

# -------------------------
# Validation Report
# -------------------------

report = f"""
VALIDATION REPORT
=================

Total Records     : {total_records}
Valid Records     : {len(valid_df)}
Rejected Records  : {len(rejected_df)}

Validation Rules:
1. Sales > 0
2. Quantity > 0
3. Ship Date >= Order Date

Generated On:
{timestamp}
"""

with open(report_file, "w") as rpt:
    rpt.write(report)

print("Validation completed successfully.")
print(f"Valid records: {len(valid_df)}")
print(f"Rejected records: {len(rejected_df)}")

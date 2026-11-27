
import pandas as pd
from pathlib import Path
from project_paths import PRIMARY_DATA_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
INPUT_FILE = PRIMARY_DATA_DIR / "master_network_data.csv"

df = pd.read_csv(INPUT_FILE)

# Convert status codes to numeric values
df["status"] = pd.to_numeric(
    df["status"], errors="coerce"
)

# Remove missing status codes
df = df.dropna(subset=["status"])

df["status"] = df["status"].astype(int)

# Classify HTTP status codes
def classify_status(code):
    if 200 <= code <= 299:
        return "Success (2xx)"
    elif 300 <= code <= 399:
        return "Redirection (3xx)"
    elif 400 <= code <= 499:
        return "Client Error (4xx)"
    elif 500 <= code <= 599:
        return "Server Error (5xx)"
    else:
        return "Other"

df["status_category"] = df["status"].apply(
    classify_status
)

# Overall status analysis
status_summary = (
    df.groupby(["status", "status_category"])
    .size()
    .reset_index(name="request_count")
    .sort_values("status")
)

status_summary["percentage"] = (
    status_summary["request_count"]
    / len(df) * 100
).round(2)

status_summary.to_csv(
    DATA_DIR / "status_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

# Status analysis by tool
status_by_tool = (
    df.groupby([
        "browser_extension",
        "status_category"
    ])
    .size()
    .reset_index(name="request_count")
)

status_by_tool.to_csv(
    DATA_DIR / "status_by_tool.csv",
    index=False,
    encoding="utf-8-sig"
)

# Status category totals
category_summary = (
    df.groupby("status_category")
    .size()
    .reset_index(name="total_requests")
)

category_summary["percentage"] = (
    category_summary["total_requests"]
    / len(df) * 100
).round(2)

category_summary.to_csv(
    DATA_DIR / "status_category_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("=" * 55)
print("HTTP STATUS ANALYSIS COMPLETED")
print("=" * 55)

print("Total responses:", len(df))

print("\nSTATUS CODE SUMMARY")
print(status_summary.to_string(index=False))

print("\nSTATUS CATEGORY SUMMARY")
print(category_summary.to_string(index=False))

print("\nFiles generated:")
print("1. status_analysis.csv")
print("2. status_by_tool.csv")
print("3. status_category_summary.csv")

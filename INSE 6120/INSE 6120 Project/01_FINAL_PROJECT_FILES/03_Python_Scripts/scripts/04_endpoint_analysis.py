
import pandas as pd
from pathlib import Path
from urllib.parse import urlparse
from project_paths import PRIMARY_DATA_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
INPUT_FILE = PRIMARY_DATA_DIR / "master_network_data.csv"

df = pd.read_csv(INPUT_FILE)

# Extract endpoint paths from URLs
def get_endpoint(url):
    try:
        return urlparse(str(url)).path
    except Exception:
        return ""

df["endpoint"] = df["url"].apply(get_endpoint)

# Remove records without endpoint information
df = df.dropna(subset=["domain", "endpoint"])

# Overall endpoint analysis
endpoint_summary = (
    df.groupby(["domain", "endpoint", "method"])
    .agg(
        total_requests=("url", "count"),
        unique_tools=("browser_extension", "nunique"),
        tools=("browser_extension",
               lambda x: ", ".join(sorted(set(x)))),
        status_codes=("status",
               lambda x: ", ".join(
                   sorted(set(x.dropna().astype(str)))
               ))
    )
    .reset_index()
    .sort_values("total_requests", ascending=False)
)

endpoint_summary.to_csv(
    DATA_DIR / "endpoint_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

# Endpoint analysis by extension/browser
tool_endpoints = (
    df.groupby([
        "browser_extension",
        "domain",
        "endpoint",
        "method"
    ])
    .size()
    .reset_index(name="request_count")
    .sort_values(
        ["browser_extension", "request_count"],
        ascending=[True, False]
    )
)

tool_endpoints.to_csv(
    DATA_DIR / "endpoint_by_tool.csv",
    index=False,
    encoding="utf-8-sig"
)

# Extract POST requests for closer inspection
post_requests = df[
    df["method"].astype(str).str.upper() == "POST"
].copy()

post_requests.to_csv(
    DATA_DIR / "post_requests.csv",
    index=False,
    encoding="utf-8-sig"
)

print("=" * 55)
print("API ENDPOINT ANALYSIS COMPLETED")
print("=" * 55)

print("Total endpoint records:", len(endpoint_summary))
print("Unique endpoint paths:", endpoint_summary["endpoint"].nunique())
print("POST requests:", len(post_requests))

print("\nTOP 20 ENDPOINTS")
print(endpoint_summary.head(20).to_string(index=False))

print("\nFiles generated:")
print("1. endpoint_analysis.csv")
print("2. endpoint_by_tool.csv")
print("3. post_requests.csv")

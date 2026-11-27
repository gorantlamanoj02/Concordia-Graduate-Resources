
import pandas as pd
from pathlib import Path
from project_paths import PRIMARY_DATA_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
INPUT_FILE = PRIMARY_DATA_DIR / "master_network_data.csv"

df = pd.read_csv(INPUT_FILE)

# Remove records without a domain
df = df.dropna(subset=["domain"])

# Overall domain analysis
domain_summary = (
    df.groupby("domain")
    .agg(
        total_requests=("url", "count"),
        unique_tools=("browser_extension", "nunique"),
        tools=("browser_extension",
               lambda x: ", ".join(sorted(set(x))))
    )
    .reset_index()
    .sort_values("total_requests", ascending=False)
)

# Save overall domain analysis
domain_summary.to_csv(
    DATA_DIR / "domain_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

# Domain analysis by extension/browser
tool_domain = (
    df.groupby(["browser_extension", "domain"])
    .size()
    .reset_index(name="request_count")
    .sort_values(
        ["browser_extension", "request_count"],
        ascending=[True, False]
    )
)

tool_domain.to_csv(
    DATA_DIR / "domain_by_tool.csv",
    index=False,
    encoding="utf-8-sig"
)

# Top 15 domains
top_domains = domain_summary.head(15)

top_domains.to_csv(
    DATA_DIR / "top_15_domains.csv",
    index=False,
    encoding="utf-8-sig"
)

print("=" * 55)
print("DOMAIN ANALYSIS COMPLETED")
print("=" * 55)

print("Total unique domains:", len(domain_summary))
print("Total network requests:", len(df))

print("\nTOP 15 CONTACTED DOMAINS")
print(top_domains.to_string(index=False))

print("\nFiles generated:")
print("1. domain_analysis.csv")
print("2. domain_by_tool.csv")
print("3. top_15_domains.csv")

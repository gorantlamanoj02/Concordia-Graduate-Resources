
import pandas as pd
from pathlib import Path
from project_paths import PRIMARY_DATA_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
df = pd.read_csv(PRIMARY_DATA_DIR / "master_network_data.csv")

# Initial classification based on known provider domains.
# This is a preliminary classification, not verified ownership.

provider_domains = {
    "sider": ["sider.ai", "sidercontent.com"],
    "monica": ["monica.im"],
    "chatgpt_google": ["openai.com", "chatgpt.com"],
    "merlin": ["getmerlin.in"],
    "maxai": ["maxai.me"],
    "perplexity": ["perplexity.ai"],
    "harpa": ["harpa.ai"],
    "tinamind": ["tinamind.com"],
    "comet": ["perplexity.ai"],
    "opera_neon": ["opera.com"]
}

def classify_domain(row):
    domain = str(row["domain"]).lower()
    tool = str(row["browser_extension"]).lower()

    if "concordia.ca" in domain:
        return "Website (Concordia)"

    for provider, domains in provider_domains.items():
        if tool == provider:
            if any(domain == d or domain.endswith("." + d)
                   for d in domains):
                return "Provider-associated"

    return "Unclassified / Review"

df["domain_classification"] = df.apply(
    classify_domain, axis=1
)

# Summary
summary = (
    df.groupby(["browser_extension", "domain_classification"])
    .size()
    .reset_index(name="request_count")
)

summary.to_csv(
    DATA_DIR / "domain_classification_by_tool.csv",
    index=False,
    encoding="utf-8-sig"
)

# Unique domains with classifications
domains = (
    df.groupby(["domain", "domain_classification"])
    .size()
    .reset_index(name="request_count")
    .sort_values("request_count", ascending=False)
)

domains.to_csv(
    DATA_DIR / "classified_domains.csv",
    index=False,
    encoding="utf-8-sig"
)

print("=" * 55)
print("DOMAIN CLASSIFICATION COMPLETED")
print("=" * 55)

print("\nCLASSIFICATION SUMMARY")
print(summary.to_string(index=False))

print("\nTOTAL UNIQUE DOMAINS:",
      domains["domain"].nunique())

print("\nFiles generated:")
print("1. domain_classification_by_tool.csv")
print("2. classified_domains.csv")

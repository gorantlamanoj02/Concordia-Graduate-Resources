
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from project_paths import PRIMARY_DATA_DIR, STEP4_DIR, STEP5_DIR, STEP8_DIR, get_results_dir

RESULTS_DIR = get_results_dir(Path(__file__).name)
RESULTS_DIR.mkdir(exist_ok=True)

# 1. Requests by assistant/browser
df = pd.read_csv(PRIMARY_DATA_DIR / "master_network_data.csv")

requests = df.groupby(
    "browser_extension"
).size().sort_values()

plt.figure(figsize=(10, 6))
requests.plot(kind="barh")
plt.title("Network Requests by Tool and Browser Condition")
plt.xlabel("Number of Requests")
plt.ylabel("Assistant / Browser")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "01_requests_by_tool.png", dpi=300)
plt.close()

# 2. Top 15 contacted domains
domains = pd.read_csv(STEP4_DIR / "top_15_domains.csv")

top = domains.sort_values(
    "total_requests", ascending=True
)

plt.figure(figsize=(11, 7))
plt.barh(top["domain"], top["total_requests"])
plt.title("Top 15 Contacted Domains")
plt.xlabel("Number of Requests")
plt.ylabel("Domain")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "02_top_domains.png", dpi=300)
plt.close()

# 3. HTTP status distribution
status = pd.read_csv(
    STEP5_DIR / "status_category_summary.csv"
)

plt.figure(figsize=(8, 6))
plt.pie(
    status["total_requests"],
    labels=status["status_category"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("HTTP Status Code Distribution")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "03_status_distribution.png", dpi=300)
plt.close()

# 4. Domain classification
classification = pd.read_csv(
    STEP4_DIR / "classified_domains.csv"
)

class_counts = classification.groupby(
    "domain_classification"
)["request_count"].sum()

plt.figure(figsize=(9, 6))
class_counts.plot(kind="bar")
plt.title("Network Requests by Domain Classification")
plt.xlabel("Classification")
plt.ylabel("Number of Requests")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "04_domain_classification.png", dpi=300)
plt.close()

# 5. Exact prompt detection
payload = pd.read_csv(
    STEP8_DIR / "test_string_detection.csv"
)

matches = payload.groupby(
    "filename"
)["found"].sum()

matches = matches[matches > 0]

plt.figure(figsize=(8, 5))
matches.plot(kind="bar")
plt.title("Exact Synthetic Prompt Matches")
plt.xlabel("HAR File")
plt.ylabel("Number of Matched Phrases")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "05_prompt_detection.png", dpi=300)
plt.close()

print("=" * 50)
print("GRAPH GENERATION COMPLETED")
print("=" * 50)

print("Graphs generated: 5")
print("Output folder:", RESULTS_DIR)

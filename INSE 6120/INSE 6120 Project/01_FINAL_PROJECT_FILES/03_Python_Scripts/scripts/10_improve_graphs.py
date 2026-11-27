
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from project_paths import PRIMARY_DATA_DIR, STEP5_DIR, get_results_dir

RESULTS_DIR = get_results_dir(Path(__file__).name)

# Load HTTP status summary
status = pd.read_csv(
    STEP5_DIR / "status_category_summary.csv"
)

# Horizontal bar chart
status = status.sort_values("total_requests")

plt.figure(figsize=(9, 5))

bars = plt.barh(
    status["status_category"],
    status["total_requests"]
)

plt.bar_label(bars, padding=5)

plt.title("HTTP Response Status Distribution")
plt.xlabel("Number of Requests")
plt.ylabel("HTTP Status Category")

plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "03_status_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Improved Graph 3 generated successfully!")


# Graph 1: Network requests by assistant/browser

network = pd.read_csv(PRIMARY_DATA_DIR / "master_network_data.csv")

counts = network.groupby("browser_extension").size().sort_values()

plt.figure(figsize=(10, 6))

bars = plt.barh(counts.index, counts.values)
plt.bar_label(bars, padding=4)

plt.title("Network Requests by AI Assistant and Browser")
plt.xlabel("Number of Requests")
plt.ylabel("Assistant / Browser")

plt.tight_layout()
plt.savefig(
    RESULTS_DIR / "01_requests_by_browser_extension.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("Improved Graph 1 generated successfully!")

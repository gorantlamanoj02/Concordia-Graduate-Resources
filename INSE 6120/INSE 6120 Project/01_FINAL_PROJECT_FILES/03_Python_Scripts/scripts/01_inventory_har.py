
import json
import csv
from pathlib import Path
from project_paths import CAPTURES_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
DATA_DIR.mkdir(exist_ok=True)

# Store inventory results
inventory = []

# Find all HAR files
har_files = sorted(CAPTURES_DIR.glob("*.har"))

print("=" * 60)
print("INSE 6120 - HAR FILE INVENTORY")
print("=" * 60)

if not har_files:
    print("ERROR: No HAR files found in the captures folder.")
    raise SystemExit(1)

for file in har_files:
    try:
        with open(file, "r", encoding="utf-8") as f:
            har_data = json.load(f)

        entries = har_data.get("log", {}).get("entries", [])

        domains = set()

        for entry in entries:
            url = entry.get("request", {}).get("url", "")

            from urllib.parse import urlparse
            domain = urlparse(url).hostname

            if domain:
                domains.add(domain)

        inventory.append({
            "filename": file.name,
            "file_size_kb": round(file.stat().st_size / 1024, 2),
            "total_requests": len(entries),
            "unique_domains": len(domains),
            "validation": "Valid"
        })

        print(f"\nFile: {file.name}")
        print(f"Requests: {len(entries)}")
        print(f"Unique domains: {len(domains)}")
        print("Status: Valid")

    except Exception as error:
        inventory.append({
            "filename": file.name,
            "file_size_kb": round(file.stat().st_size / 1024, 2),
            "total_requests": 0,
            "unique_domains": 0,
            "validation": f"Error: {error}"
        })

        print(f"\nFile: {file.name}")
        print(f"ERROR: {error}")

# Export inventory to CSV
output_file = DATA_DIR / "har_inventory.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "filename",
        "file_size_kb",
        "total_requests",
        "unique_domains",
        "validation"
    ])

    writer.writeheader()
    writer.writerows(inventory)

valid_files = sum(
    item["validation"] == "Valid" for item in inventory
)

print("\n" + "=" * 60)
print("INVENTORY SUMMARY")
print("=" * 60)
print(f"Total HAR files: {len(har_files)}")
print(f"Valid files: {valid_files}")
print(f"Files with errors: {len(har_files) - valid_files}")
print(f"Inventory saved to: {output_file}")
print("=" * 60)

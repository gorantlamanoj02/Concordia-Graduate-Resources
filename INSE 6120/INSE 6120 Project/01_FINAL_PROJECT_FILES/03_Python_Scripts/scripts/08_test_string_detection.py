
import json
import pandas as pd
from pathlib import Path
from project_paths import CAPTURES_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)

TEST_STRINGS = [
    "Summarize the Concordia University webpage",
    "in 3 bullet points"
]

results = []

for file in sorted(CAPTURES_DIR.glob("*.har")):

    print("Checking:", file.name)

    try:
        with open(file, "r", encoding="utf-8") as f:
            har_data = json.load(f)

        entries = har_data.get("log", {}).get("entries", [])

        for entry in entries:

            request = entry.get("request", {})
            body = request.get("postData", {}).get("text", "")

            if not body:
                continue

            for phrase in TEST_STRINGS:

                found = phrase.lower() in body.lower()

                results.append({
                    "filename": file.name,
                    "method": request.get("method"),
                    "url": request.get("url"),
                    "test_string": phrase,
                    "found": found
                })

    except Exception as error:
        print("Error:", file.name, error)

df = pd.DataFrame(results)

output = DATA_DIR / "test_string_detection.csv"

df.to_csv(
    output,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 55)
print("TEST STRING DETECTION COMPLETED")
print("=" * 55)

print("Total checks:", len(df))
print("Matches found:", df["found"].sum())

print("\nMATCHES BY FILE")

matches = df[df["found"] == True]

if len(matches):
    print(matches[
        ["filename", "method", "test_string"]
    ].to_string(index=False))
else:
    print("No exact matches found.")

print("\nOutput saved:", output)

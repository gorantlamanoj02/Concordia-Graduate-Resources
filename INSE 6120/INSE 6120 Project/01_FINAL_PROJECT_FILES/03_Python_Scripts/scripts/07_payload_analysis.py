
import json
import pandas as pd
from pathlib import Path
from project_paths import CAPTURES_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
records = []

# Terms to identify potentially relevant fields
keywords = [
    "prompt", "message", "content", "conversation",
    "query", "document", "text", "input",
    "context", "history", "url"
]

for file in sorted(CAPTURES_DIR.glob("*.har")):

    print("Inspecting:", file.name)

    try:
        with open(file, "r", encoding="utf-8") as f:
            har_data = json.load(f)

        entries = har_data.get("log", {}).get("entries", [])

        for entry in entries:

            request = entry.get("request", {})
            url = request.get("url", "")
            method = request.get("method", "")

            post_data = request.get("postData", {})
            body = post_data.get("text", "")

            headers = request.get("headers", [])

            # Inspect field names only, not their values
            body_fields = []

            try:
                parsed_body = json.loads(body)

                if isinstance(parsed_body, dict):
                    body_fields = list(parsed_body.keys())

            except Exception:
                pass

            matched_fields = [
                field for field in body_fields
                if any(word in field.lower() for word in keywords)
            ]

            records.append({
                "filename": file.name,
                "method": method,
                "url": url,
                "has_request_body": bool(body),
                "request_body_size": len(body.encode("utf-8")),
                "content_type": post_data.get("mimeType"),
                "body_field_names": ", ".join(body_fields),
                "matched_field_names": ", ".join(matched_fields),
                "header_count": len(headers)
            })

    except Exception as error:
        print("Error:", file.name, error)

df = pd.DataFrame(records)

output = DATA_DIR / "payload_analysis.csv"

df.to_csv(
    output,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 55)
print("PAYLOAD ANALYSIS COMPLETED")
print("=" * 55)

print("Total requests inspected:", len(df))
print("Requests with bodies:", df["has_request_body"].sum())

print("\nRequests with potentially relevant field names:")
print(df[df["matched_field_names"] != ""].head(20).to_string(index=False))

print("\nOutput saved:", output)

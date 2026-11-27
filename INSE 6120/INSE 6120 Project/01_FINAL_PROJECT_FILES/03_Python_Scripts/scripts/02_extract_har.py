
import json
import pandas as pd
from pathlib import Path
from urllib.parse import urlparse
from project_paths import CAPTURES_DIR, PRIMARY_DATA_DIR, get_data_dir

DATA_DIR = get_data_dir(Path(__file__).name)
DATA_DIR.mkdir(exist_ok=True)

records = []

   
def identify_capture(filename):
    name = filename.lower()

    if "comet_assistant" in name:
        return "Assistant"

    if "opera_neon_ai" in name:
        return "Assistant"

    if "service_worker" in name or "verified" in name:
        return "Background/AI"

    if "baseline" in name or "normal_browsing" in name:
        return "Normal browsing"

    if "ai_browsing" in name:
        return "AI/Webpage"

    if "webpage" in name:
        return "Webpage"

    return "Other"



def identify_tool(filename):
    name = filename.lower()

    tools = [
        "chatgpt_google", "comet", "harpa", "maxai",
        "merlin", "monica", "opera_neon", "sider",
        "tinamind"
    ]

    for tool in tools:
        if tool in name:
            return tool

    if "baseline" in name or "normal_browsing" in name:
        return "Normal browsing"

    return "Unknown"

selection_file = PRIMARY_DATA_DIR / "primary_capture_inventory.csv"
selection = pd.read_csv(selection_file, encoding="utf-8-sig")
required_columns = {"canonical_filename", "included"}
if not required_columns.issubset(selection.columns):
    raise ValueError(
        f"{selection_file} must contain columns: "
        f"{', '.join(sorted(required_columns))}"
    )

selected_names = {
    Path(filename).name
    for filename in selection.loc[
        selection["included"].astype(str).str.lower().eq("true"),
        "canonical_filename"
    ].dropna()
}
available_names = {path.name for path in CAPTURES_DIR.glob("*.har")}
missing_names = sorted(selected_names - available_names)
if missing_names:
    raise FileNotFoundError(
        "Selected HAR captures are missing from the captures directory: "
        + ", ".join(missing_names)
    )
if not selected_names:
    raise ValueError(f"No included HAR captures were listed in {selection_file}")

har_files = sorted(
    path for path in CAPTURES_DIR.glob("*.har")
    if path.name in selected_names
)

print("Starting HAR extraction...")

for file in har_files:

    print("Processing:", file.name)

    try:
        with open(file, "r", encoding="utf-8") as f:
            har_data = json.load(f)

        entries = har_data.get("log", {}).get("entries", [])

        for entry in entries:

            request = entry.get("request", {})
            response = entry.get("response", {})

            url = request.get("url", "")
            parsed_url = urlparse(url)

            request_body = request.get("postData", {}).get("text", "")

            records.append({
                "browser_extension": identify_tool(file.name),
                "capture_type": identify_capture(file.name),
                "filename": file.name,
                "url": url,
                "domain": parsed_url.hostname,
                "method": request.get("method"),
                "status": response.get("status"),
                "content_type": response.get("content", {}).get("mimeType"),
                "request_size": len(request_body.encode("utf-8")),
                "response_size": response.get("bodySize"),
                "time_ms": entry.get("time"),
                "mime_type": response.get("content", {}).get("mimeType"),
                "started_at": entry.get("startedDateTime")
            })

    except Exception as error:
        print("Error processing", file.name, ":", error)

df = pd.DataFrame(records)

output_file = DATA_DIR / "master_network_data.csv"

df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("\n" + "=" * 50)
print("HAR EXTRACTION COMPLETED")
print("=" * 50)

print("HAR files processed:", len(har_files))
print("Total network requests:", len(df))
print("Unique domains:", df["domain"].nunique())
print("Output:", output_file)

print("\nRequests by capture type:")
print(df["capture_type"].value_counts())

print("\nRequests by tool:")
print(df["browser_extension"].value_counts())

INSE 6120 HAR capture consolidation
==================================

Uploaded HAR files found: 63
Unique HAR contents by SHA-256: 25
Exact duplicate uploads beyond representatives: 38

Files:
- capture_inventory.csv: one row per unique HAR content.
- request_level_metadata.csv: one row per HTTP request, with query strings, headers, cookies, and bodies excluded.
- domain_counts_by_capture.csv: request counts per host for each unique HAR.
- duplicate_manifest.csv: maps all uploaded filenames to their exact-content hash and representative status.

Important limitations:
- Capture labels/context are inferred from filenames and should be checked against experiment notes.
- x.har and x1.har are ambiguous filenames; host evidence suggests Opera Neon, but verify manually.
- Prompt-match detection checks only the exact synthetic prompt in request postData text after URL decoding. No match does NOT prove no prompt/data was transmitted.
- Request counts include page resources, telemetry, background traffic, and service calls; they are not a privacy-risk score.
- No headers, cookies, query strings, or request bodies are exported in the request-level CSV to reduce exposure of credentials or personal data.
- Original HAR files are not modified or deleted.

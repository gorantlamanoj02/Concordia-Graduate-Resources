INSE 6120 - Step 3 Primary Network Dataset

Files:
- primary_request_metadata.csv: one row per request from the 12 primary captures.
- primary_capture_inventory.csv: capture-level inventory and request counts.
- domain_counts_by_capture.csv: host request counts grouped by capture.

Dataset summary:
- 12 primary captures
- 983 total requests

Privacy:
- Request query strings and URL fragments were removed.
- Request/response headers, cookies, authorization values, and request/response bodies are not included.
- URL paths remain; review them before sharing if your environment embeds sensitive values in paths.

Methodology limitations:
- Prompt used is marked Unknown unless reliable evidence exists.
- This dataset is for observed network metadata, not proof of all data transmitted.
- Baseline captures and AI-assisted webpage captures are not identical in scope.
- Browser/service-worker captures are kept separate in supplementary analysis.
- Opera Neon identity is inferred from filenames and should be verified before making tool-specific claims.
- Do not compare raw request counts as a standalone privacy-risk score.

INSE 6120 - Step 6 Endpoint Analysis

Scope:
- Primary dataset only: 12 captures, 983 requests.
- URL query strings were excluded in the primary metadata; paths are normalized to replace UUID-like IDs.
- Headers, cookies, authorization values, and request/response bodies are not included.

Important observed assistant-related endpoints:
- MaxAI: POST /gpt/cwc/summary (1 request) and POST /app/upload_document (1 request); each has a corresponding OPTIONS preflight request.
- Opera Composer (Opera Neon capture identity inferred from filename): POST /api/v2/a-chat (2 requests); GET /api/v1/conversation/ (2 requests) and GET /api/v1/conversation/{id} (1 request).
- Opera: GET /v0/neon/browser/extensions (4 requests), classified as browser extension/configuration, not necessarily AI prompt traffic.

Limitations:
- These are endpoint classifications based on hostname and path, not request body inspection.
- An endpoint name suggests a function but does not prove what content was sent.
- The primary captures do not include all service-worker/background captures; those are reserved for supplementary analysis.
- HARPA, Monica, Sider, TinaMind, and Merlin AI-specific endpoints are not clearly represented in this primary webpage dataset. Their absence here does not prove they did not contact AI endpoints; relevant requests may appear in separate service-worker captures.
- Opera Neon identity is inferred from filenames and must be verified.
- Do not interpret endpoint counts as privacy-risk scores.

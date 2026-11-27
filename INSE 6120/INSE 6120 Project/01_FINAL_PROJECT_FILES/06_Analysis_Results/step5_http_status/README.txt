INSE 6120 - Step 5 HTTP Status Analysis

Scope:
- 12 primary HAR captures
- 983 network requests

Observed status results:
- 200: 890
- 204: 74
- 301: 2
- 302: 3
- 304: 1
- 307: 10
- Unknown / HAR status 0: 3

Grouped:
- 2xx: 964
- 3xx: 16
- Unknown: 3

Interpretation:
- 2xx responses indicate successful HTTP-level responses. 204 means success with no response content; 304 indicates a cached representation can be reused.
- 3xx responses are redirects; they are not automatically errors.
- Three entries have status 0 in the HAR-derived metadata. This may occur for requests without a conventional HTTP response (for example, browser-internal, blocked, failed, or interrupted requests); the HAR alone does not establish the cause.
- No 4xx or 5xx responses were observed in this selected dataset.
- A successful HTTP status does not prove that a request was privacy-safe or that no sensitive data was transmitted.

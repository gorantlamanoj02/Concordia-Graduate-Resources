INSE 6120 - Step 9 Consolidated Results

This package consolidates results from Steps 3-8.

Primary analysis:
- 12 captures
- 983 requests
- Main analyses: domain classification, HTTP status, endpoint path classification.

Supplementary analysis:
- 13 captures
- 723 requests
- Includes 12 service-worker captures and one broader Perplexity Comet assistant/browser activity capture.
- Kept separate from primary analysis due to different capture contexts.

Prompt detection:
- Exact suggested prompt string detected in request bodies in 3 captures: Monica service worker (1 request), Sider service worker (1 request), TinaMind service-worker v2 (3 requests).
- One response-body match was detected in the Perplexity Comet assistant/browser capture.
- User confirmed prompts varied across tools/captures and cannot remember which used the exact suggested prompt. Therefore, prompt status is Unknown unless string evidence exists.
- String absence does not prove no prompt/page content was transmitted.

Key limitations:
1. Prompts were not standardized across all captures.
2. Capture durations and contexts may differ.
3. The Opera Neon identity is inferred from filenames and should be verified.
4. Service-worker and broader assistant captures must not be compared directly with webpage captures.
5. Domain/endpoint names are indicative, not proof of exact payload contents or privacy practices.
6. Request counts alone are not privacy-risk scores.
7. HAR files may omit, transform, or fail to expose some payloads.
8. Raw HAR files may contain cookies/session tokens; keep them private and do not include them in reports.

Recommended report approach:
- Present the study as an observational network-traffic analysis, not a controlled experiment with identical prompts.
- Describe observed domains, endpoints, statuses, and readable payload evidence.
- Clearly separate observed facts from inferences and limitations.

INSE 6120 - Step 7 Supplementary Service-Worker / Assistant Capture Analysis

Scope:
- 13 supplementary captures, 723 requests.
- Includes 12 service-worker captures plus one Perplexity Comet assistant/browser activity capture (481 requests). The Comet capture is not a service-worker capture and is labeled separately.
- Prompt labels remain Unknown unless exact suggested prompt text was detected in a request body in the earlier scan; detection does not prove the complete experimental context.

Observed assistant-related endpoint examples:
- Sider: POST sider.ai/api/chat/v1/completions; POST event.sider.ai/collect; other event/library endpoints.
- TinaMind: POST api.tinamind.com/chatbot/completion; POST chat_history/update; POST chat_docs/search_docs; POST chat_docs/upload_docs; POST chat_history/add_messages; GET chat history/config/user endpoints.
- Monica: api.monica.im endpoints are present in the capture; see full endpoint table.
- Merlin: www.getmerlin.in endpoints are present in the capture; see full endpoint table.
- HARPA: service-worker captures are very small (4 requests each); do not infer absence of AI communication from these limited captures.
- ChatGPT for Google and MaxAI: inspect the full endpoint table; limited capture sizes and capture context constrain conclusions.
- Perplexity Comet: broader assistant/browser activity, not a service-worker capture; treat separately and do not compare its 481 requests directly with smaller service-worker captures.

Limitations:
- Endpoint classifications are based on hostname and URL path only.
- Query strings, headers, cookies, authorization values, and request/response bodies are excluded.
- Endpoint names do not prove the exact data sent.
- Prompt/body inspection is not repeated here; no claim is made that prompts were identical.
- Request counts are not privacy-risk scores.

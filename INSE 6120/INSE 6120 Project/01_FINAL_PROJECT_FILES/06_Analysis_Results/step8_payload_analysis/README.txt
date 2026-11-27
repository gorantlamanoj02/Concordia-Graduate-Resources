INSE 6120 - Step 8 Payload and Synthetic Prompt Detection

Scope:
- Reviewed 23 assistant/browser and service-worker HAR captures from the project ZIP.
- Searched HAR request postData.text and postData.params, plus response content.text.
- URL-encoded text was decoded before searching.
- Search term: "Summarize the Concordia University webpage in 3 bullet points."
- The audit also records occurrences of the word "Concordia" in inspected request/response text and whether bodies were present.

Exact suggested prompt string:
- Monica service-worker capture: 1 request-body match.
- Sider service-worker capture: 1 request-body match.
- TinaMind service-worker v2 capture: 3 request-body matches.
- Perplexity Comet assistant/browser activity capture: 1 response-body match, but no request-body match.

Interpretation and limitations:
- Exact string detection only proves the string appears in the inspected HAR field; it does not prove the user's prompt was the only content transmitted or that all test conditions were identical.
- Failure to detect the string does not prove that no prompt/page content was transmitted. HAR bodies may be absent, encoded, compressed, transformed, streamed, captured in another context, or omitted.
- Concordia occurrences in webpage responses often represent website content or resource references, not necessarily data sent to an AI provider.
- This scan does not inspect encrypted traffic outside HAR, browser internal channels, or every possible encoding.
- Do not infer privacy safety from a lack of readable payloads.
- Raw request/response bodies are intentionally not included in the exported audit to avoid exposing session data or personal content.

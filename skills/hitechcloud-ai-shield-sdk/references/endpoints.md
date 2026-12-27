# HiTechCloud AI Shield endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-ai-shield-sdk (v0.1.0). Paths are relative to `https://ai-shield-api.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `chat` | POST | `/chat/completions` | OpenAI-compatible chat completion; messages (content, tool calls, reasoning) are masked before forwarding, the answer is unmasked. stream=true returns SSE. |
| `embeddings` | POST | `/embeddings` | OpenAI-compatible embeddings; input text is masked before forwarding. |
| `models` | GET | `/models` | Model list of the upstream provider bound to the key (passed through). |

Call any other path with the generic `request` method of each client.

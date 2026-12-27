# HiTechCloud AI Hub — AI Gateway endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-ai-sdk (v0.1.0). Paths are relative to `https://ai-hub.hitechcloud.vn/gateway/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `models` | GET | `/models` | List models this API key may use. |
| `models` | GET | `/models/{model}` | Retrieve one model. |
| `chat` | POST | `/chat/completions` | OpenAI-compatible chat completion; stream=true returns SSE. **(real, billable or irreversible)** |
| `chat` | POST | `/completions` | Legacy text completion (OpenAI format). **(real, billable or irreversible)** |
| `chat` | POST | `/messages` | Anthropic Claude Messages API format (also accepts x-api-key + anthropic-version headers). **(real, billable or irreversible)** |
| `responses` | POST | `/responses` | OpenAI Responses API (sync, stream or background). **(real, billable or irreversible)** |
| `responses` | GET | `/responses/{response_id}` | Retrieve a (background) response. |
| `responses` | POST | `/responses/compact` | Responses compaction. **(real, billable or irreversible)** |
| `embeddings` | POST | `/embeddings` | Create embeddings. **(real, billable or irreversible)** |
| `images` | POST | `/images/generations` | Generate images. **(real, billable or irreversible)** |
| `audio` | POST | `/audio/speech` | Text to speech; returns audio bytes. **(real, billable or irreversible)** |
| `moderations` | POST | `/moderations` | Moderation check. |
| `rerank` | POST | `/rerank` | Rerank documents against a query (Jina/Cohere format). **(real, billable or irreversible)** |
| `videos` | POST | `/videos` | Create a video generation task (OpenAI videos format). **(real, billable or irreversible)** |
| `videos` | GET | `/videos/{task_id}` | Get a video task. |
| `videos` | GET | `/videos/{task_id}/content` | Download generated video content. |
| `videos` | POST | `/videos/{video_id}/remix` | Remix an existing video. **(real, billable or irreversible)** |
| `videos` | POST | `/video/generations` | Unified video generation task (Kling/Jimeng/… format). **(real, billable or irreversible)** |
| `videos` | GET | `/video/generations/{task_id}` | Get unified video task. |
| `tasks` | POST | `/tasks/{key}` | Submit an async plugin task. **(real, billable or irreversible)** |
| `tasks` | GET | `/tasks/{key}` | Get async task. |
| `tasks` | GET | `/tasks/{key}/artifacts` | List task artifacts. |
| `tasks` | GET | `/tasks/{key}/artifacts/{artifact_key}/content` | Download task artifact. |

Call any other path with the generic `request` method of each client.

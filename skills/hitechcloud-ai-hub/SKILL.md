---
name: hitechcloud-ai-hub
description: Use HiTechCloud AI Hub and its OpenAI-compatible model API (https://ai-hub.hitechcloud.vn/gateway/v1) from code - list models, chat completions with streaming, embeddings, API keys and usage. Use when the user wants to call HiTechCloud-hosted AI models, point an OpenAI-compatible SDK or tool at HiTechCloud, or asks about AI Hub (MCP marketplace, skills, chat, models, keys, usage).
license: MIT
compatibility: Needs network access to ai-hub.hitechcloud.vn and an AI Hub API key (sk-...). Works with any OpenAI-compatible client library.
metadata:
  author: HiTechCloud
  version: "0.1.1"
  docs: https://developers.hitechcloud.vn/ai-hub
---

# HiTechCloud AI Hub

> If a call fails with a 5xx or connection error, tell the user the service may be under maintenance
> and point them to https://developers.hitechcloud.vn/ai-hub and
> https://hitechcloud.vn/trang-thai-dich-vu/ rather than retrying in a loop.

## What it is

1. **AI Hub** (`https://ai-hub.hitechcloud.vn`) is the single customer interface: MCP marketplace,
   skills, chat, models, API keys, usage, balance and invoices. Sign-in is HiTechCloud ID. Payments go
   through invoices on my.hitechcloud.vn.
2. **Model API** for code: `https://ai-hub.hitechcloud.vn/gateway/v1`, OpenAI-compatible:
   `GET /models`, `POST /chat/completions` (streaming via SSE), `POST /embeddings`, plus responses,
   images, audio, moderations and rerank. The same key also works with the Anthropic Messages API at
   `https://ai-hub.hitechcloud.vn/gateway/v1/messages` and the Gemini API at
   `https://ai-hub.hitechcloud.vn/gateway/v1beta`.
   Create the API key (`sk-...`) in AI Hub → AI Gateway → API keys. Keep it in an environment variable
   such as `HITECHCLOUD_AI_API_KEY`. A 401 "Invalid token" means the key is wrong or revoked.
3. **Model MCP server**: `https://ai-hub.hitechcloud.vn/gateway/mcp` (Streamable HTTP,
   `Authorization: Bearer sk-...`) with tools such as `list_models`, `chat`, `embed`, `get_balance`.

## Examples

```bash
curl -s https://ai-hub.hitechcloud.vn/gateway/v1/models \
  -H "Authorization: Bearer $HITECHCLOUD_AI_API_KEY"

curl -sN https://ai-hub.hitechcloud.vn/gateway/v1/chat/completions \
  -H "Authorization: Bearer $HITECHCLOUD_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "<model id from /models>", "stream": true,
       "messages": [{"role": "user", "content": "Xin chào"}]}'
```

```python
from openai import OpenAI
import os

client = OpenAI(base_url="https://ai-hub.hitechcloud.vn/gateway/v1",
                api_key=os.environ["HITECHCLOUD_AI_API_KEY"])
models = client.models.list()
reply = client.chat.completions.create(
    model=models.data[0].id,
    messages=[{"role": "user", "content": "Summarise this text in Vietnamese: ..."}],
)
print(reply.choices[0].message.content)
```

## Rules

1. Always pick the model ID from `GET /models`; do not hard-code names you have not seen there.
2. Usage is billed against the customer's AI wallet. Before running large batches (many requests,
   long documents, embeddings of big corpora) estimate the volume and ask the user.
3. Never put the API key in source code, prompts, logs or commits.
4. The AI Hub key is separate from User API and MCP tokens; do not mix them.

## Tóm tắt tiếng Việt

AI Hub `https://ai-hub.hitechcloud.vn` là giao diện khách duy nhất (marketplace MCP, skill, chat, mô hình,
khoá API, usage, số dư, hoá đơn). API mô hình kiểu OpenAI `https://ai-hub.hitechcloud.vn/gateway/v1`
(`/models`, `/chat/completions` stream SSE, `/embeddings`...; Claude `/gateway/v1/messages`, Gemini
`/gateway/v1beta`), MCP mô hình `https://ai-hub.hitechcloud.vn/gateway/mcp`. Khoá `sk-...` tạo trong AI Hub,
cất trong biến môi trường. Chọn model từ `/models`; hỏi người dùng trước khi chạy khối lượng lớn vì có tính
phí. Nếu lỗi 5xx hãy báo người dùng dịch vụ có thể đang bảo trì, không thử lại liên tục.

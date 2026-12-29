---
name: hitechcloud-vdb-mariadb
description: HiTechCloud vDB MariaDB, the managed MariaDB service - versions (11.8 LTS, 11.4 LTS, 10.11 LTS), MariaDB Vector on 11.8, plans and ordering through the User API or Terraform, secure connections, and connecting AI agents with the official MariaDB AI Plugins plus HiTechCloud's vdb-mariadb repositories. Use when the user asks about vDB MariaDB, a managed MariaDB database at HiTechCloud, MariaDB Vector or RAG on HiTechCloud, or connecting Claude Code, Codex or another agent to a vDB database.
license: MIT
compatibility: Reference only. Ordering needs a HiTechCloud account (User API token or the customer portal); agent tooling needs the official MariaDB AI Plugins and network access to the database.
metadata:
  author: HiTechCloud
  version: "0.1.2"
  docs: https://hitechcloud.vn/vdb-mariadb/
---

# HiTechCloud vDB MariaDB

vDB MariaDB is HiTechCloud's managed MariaDB service: HiTechCloud runs the servers, high availability,
backups and monitoring; the customer gets a database endpoint. Product page and current prices:
https://hitechcloud.vn/vdb-mariadb/ (English: https://hitechcloud.vn/en/vdb-mariadb/). Order and manage
it in the customer portal https://my.hitechcloud.vn.

## Versions

| MariaDB | Status on vDB | Notes |
|---|---|---|
| 11.8 LTS | Offered | Needed for **MariaDB Vector** (`VECTOR` type, `VEC_DISTANCE_*`, `VECTOR INDEX`) |
| 11.4 LTS | Offered | |
| 10.11 LTS | Offered | |

Choose 11.8 for vector search or RAG. For local development use an official `mariadb:11.8` container;
moving to vDB only changes the connection settings.

## Plans and ordering

| Plan | product_id | vCPU / RAM |
|---|---|---|
| Starter | 3581 | 1 / 2 GB |
| Standard | 3582 | 4 / 16 GB |
| Performance | 3583 | 8 / 32 GB |
| Enterprise | 3584 | 16 / 128 GB |

Order options (same on every plan): region, engine version (11.8 / 11.4 / 10.11 LTS), high availability
(single node, primary + replica with automatic failover, 3-node cluster), backup retention (7, 14 or 30
days), extra NVMe storage, private VPC connection, read replicas, optional DBA service, support level,
IP allow list and initial database name.

1. Read the order form first; option IDs differ per plan: User API `GET /order/{product_id}`
   (MCP tool `my_get_order_by_product_id`) or the Terraform data source `hitechcloud_product_config`.
2. Ordering is real billing: show the plan, options and price to the user and get an explicit yes before
   `POST /order/{product_id}` (MCP: `confirm: true`). Use the OTE sandbox `https://ote.hitechcloud.vn/api`
   to test without billing.
3. Terraform: generic resource `hitechcloud_service` with `product_id` and `custom` options (see the
   hitechcloud-terraform skill).
4. Do not quote prices or SLA percentages from memory; link the product page.

## Connecting

Host, port, users and the TLS CA come from the customer portal. Always connect with TLS, keep passwords in
a secret manager or environment variable, and restrict access with the IP allow list or a private VPC
connection. Use placeholders such as `<your-vdb-host>` in examples; never invent host names.

## AI agents and MCP

1. **Official MariaDB AI Plugins** (https://ai-plugins.mariadb.org/, repository
   https://github.com/mariadb/ai-plugins): skills plus an MCP server inside `mariadb-shell`.
   Claude Code: `/plugin marketplace add mariadb/ai-plugins` then `/plugin install dev@mariadb`;
   Codex: `codex plugin marketplace add mariadb/ai-plugins` then `codex plugin add dev@mariadb`;
   configure connections once with `mariadb-shell -- mcp setup`. The older `MariaDB/mcp` server is
   deprecated; do not start new work on it.
2. **HiTechCloud repositories for vDB** (independent projects; index of all 33 with group and purpose:
   https://github.com/hitechcloudvn/vdb-mariadb-ecosystem, full table in
   [references/repositories.md](references/repositories.md)). For agents start with:

   | Repository | Purpose |
   |---|---|
   | https://github.com/hitechcloudvn/vdb-mariadb-mcp | HiTechCloud's read-only MCP server for vDB: connection and privilege checks, top queries, EXPLAIN, index and vector status |
   | https://github.com/hitechcloudvn/vdb-mariadb-agent-plugins | vDB plugin for Claude Code, Codex, Cursor, VS Code and OpenCode, used alongside the official MariaDB AI Plugins |
   | https://github.com/hitechcloudvn/vdb-mariadb-agent-kit | Least-privilege MCP accounts with `REQUIRE SSL`, SQL templates and agent skills for vDB |
   | https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor | Read-only slow query and index advisor (performance_schema, slow log, `EXPLAIN FORMAT=JSON`) |
   | https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi | Vietnamese RAG on MariaDB Vector with the HiTechCloud AI Gateway |
   | https://github.com/hitechcloudvn/vdb-mariadb-migrate | Migration to MariaDB: MySQL compatibility checker, PostgreSQL DDL translator, runbook CLI |

   Operations (Terraform, backup and PITR, dev compose, benchmark, observability, CI actions), application
   examples (snippets, Laravel, Next.js, FastAPI, Go, Rust), the workshop and 14 community tools in Vietnamese
   (`thanhan92f1/mariadb-*-vi`, personal projects, not HiTechCloud products) are in the reference file.
3. Give every agent connection its own least-privilege database account (read-only by default); never
   connect an agent with the admin user.
4. The customer MCP server (hitechcloud-mcp skill) manages the vDB *service* (orders, status, invoices); it
   does not run SQL. SQL goes through the MariaDB plugin's MCP server.

HiTechCloud's participation in the MariaDB Ecosystem Hub is in progress. Do not describe HiTechCloud as a
MariaDB partner, certified or endorsed. MariaDB is a trademark of MariaDB plc / MariaDB Foundation.

## Tóm tắt tiếng Việt

vDB MariaDB là dịch vụ MariaDB được quản lý của HiTechCloud, có **MariaDB 11.8 LTS, 11.4 LTS và 10.11 LTS**;
MariaDB Vector dùng được trên bản 11.8. Bốn gói Starter/Standard/Performance/Enterprise (product_id
3581–3584); đọc biểu mẫu đặt hàng (`GET /order/{product_id}`) trước khi đặt, đặt hàng là tính tiền thật nên
phải hỏi người dùng. Kết nối luôn dùng TLS, thông tin lấy ở my.hitechcloud.vn. Cho agent AI: dùng bộ plugin AI
chính thức của MariaDB (https://ai-plugins.mariadb.org/) cùng các repo
các repo vdb-mariadb-* của HiTechCloud (mcp, agent-plugins, agent-kit, slow-query-advisor, vector-rag-vi,
migrate…; mục lục đủ 33 repo: https://github.com/hitechcloudvn/vdb-mariadb-ecosystem, bảng trong
references/repositories.md); mỗi agent một tài
khoản quyền tối thiểu. Việc HiTechCloud tham gia MariaDB Ecosystem Hub đang trong quá trình; không ghi là đối
tác hay được chứng nhận.

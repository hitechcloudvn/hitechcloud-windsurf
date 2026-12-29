# vDB MariaDB repositories

All 33 repositories, as listed in the index https://github.com/hitechcloudvn/vdb-mariadb-ecosystem
(`catalog.json`). Repositories under `hitechcloudvn` are HiTechCloud projects; the `thanhan92f1` ones are
personal community projects by a HiTechCloud engineer, not HiTechCloud products. None of them is
affiliated with or endorsed by MariaDB plc or the MariaDB Foundation.

## AI agents and MCP

| Repository | Purpose |
|---|---|
| https://github.com/hitechcloudvn/vdb-mariadb-mcp | HiTechCloud's own read-only MCP server for vDB MariaDB: connection and privilege checks, top queries, EXPLAIN, index and vector status. |
| https://github.com/hitechcloudvn/vdb-mariadb-agent-plugins | vDB plugin for Claude Code, Codex, Cursor, VS Code and OpenCode: the vDB MCP server and skills, alongside the official MariaDB AI Plugins. |
| https://github.com/hitechcloudvn/vdb-mariadb-agent-kit | Connect AI coding agents to vDB MariaDB through the official MariaDB AI Plugins: least-privilege MCP accounts, TLS setup, vDB skills. |
| https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor | Read-only advisor that finds slow queries and proposes indexes, with optional AI explanations. |

## MariaDB Vector and Vietnamese AI

| Repository | Purpose |
|---|---|
| https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi | Vietnamese RAG starter kit on MariaDB Vector with the HiTechCloud AI gateway. |

## Provisioning, migration and operations

| Repository | Purpose |
|---|---|
| https://github.com/hitechcloudvn/vdb-mariadb-terraform | Terraform module that orders and manages vDB MariaDB through the HiTechCloud provider. |
| https://github.com/hitechcloudvn/vdb-mariadb-migrate | MySQL and PostgreSQL to MariaDB migration checks, DDL translation and runbooks. |
| https://github.com/hitechcloudvn/vdb-mariadb-backup-pitr | Logical backup and point-in-time recovery examples, tested end to end. |
| https://github.com/hitechcloudvn/vdb-mariadb-dev-compose | Docker Compose and Helm for local dev parity with vDB versions, TLS and replicas. |
| https://github.com/hitechcloudvn/vdb-mariadb-benchmark | Reproducible sysbench methodology and result parser for managed MariaDB. |
| https://github.com/hitechcloudvn/vdb-mariadb-observability | Client-side monitoring: exporter config, tested Prometheus alerts, Grafana dashboard. |
| https://github.com/hitechcloudvn/vdb-mariadb-ci-actions | GitHub Actions to test applications against the vDB MariaDB version matrix. |

## Application examples

| Repository | Purpose |
|---|---|
| https://github.com/hitechcloudvn/vdb-mariadb-snippets | TLS, pooling, failover retry and read/write split snippets in eight languages. |
| https://github.com/hitechcloudvn/vdb-mariadb-laravel-example | Laravel example app on vDB MariaDB. |
| https://github.com/hitechcloudvn/vdb-mariadb-nextjs-example | Next.js example app on vDB MariaDB. |
| https://github.com/hitechcloudvn/vdb-mariadb-fastapi-example | FastAPI example app on vDB MariaDB. |
| https://github.com/hitechcloudvn/vdb-mariadb-go-example | Go example service on vDB MariaDB. |
| https://github.com/hitechcloudvn/vdb-mariadb-rust-example | Rust example service on vDB MariaDB. |

## Workshop and learning

| Repository | Purpose |
|---|---|
| https://github.com/hitechcloudvn/vdb-mariadb-workshop | Workshop curriculum for Vietnamese AI startups: AI agents (MCP) and MariaDB, slides and checked labs. |

## Community tools (personal projects by a HiTechCloud engineer)

| Repository | Purpose |
|---|---|
| https://github.com/thanhan92f1/mariadb-slowlog-vi | Slow query log parser and aggregator (Rust). |
| https://github.com/thanhan92f1/mariadb-index-advisor-vi | Offline index advisor from schema and queries (Rust). |
| https://github.com/thanhan92f1/mariadb-schema-diff-vi | Schema diff that emits ordered ALTER statements (Go). |
| https://github.com/thanhan92f1/mariadb-migrate-lite-vi | Small versioned SQL migration tool (Go). |
| https://github.com/thanhan92f1/mariadb-explain-vi | Explain EXPLAIN/ANALYZE FORMAT=JSON in Vietnamese (TypeScript). |
| https://github.com/thanhan92f1/mariadb-sql-lint-vi | Linter for MariaDB migration files (Python). |
| https://github.com/thanhan92f1/mariadb-fulltext-vi | Vietnamese full-text search helpers: stopwords, diacritic folding, syllable shingles. |
| https://github.com/thanhan92f1/mariadb-collation-vi | Vietnamese sorting and comparison matrix across MariaDB collations. |
| https://github.com/thanhan92f1/mariadb-dump-anonymize-vi | Streaming anonymizer for dumps with Vietnamese personal data. |
| https://github.com/thanhan92f1/mariadb-vector-bench-vi | MariaDB Vector benchmark harness: recall, latency, index parameters. |
| https://github.com/thanhan92f1/mariadb-vector-notebooks-vi | Vietnamese Jupyter notebooks to learn MariaDB Vector. |
| https://github.com/thanhan92f1/mariadb-ai-skills-vi | Vietnamese-language agent skills for MariaDB, compatible with the official plugins. |
| https://github.com/thanhan92f1/awesome-mariadb-vietnam | Curated MariaDB resources for Vietnamese developers. |
| https://github.com/thanhan92f1/mariadb-notes-vi | Technical notes on MariaDB in Vietnamese, with runnable SQL. |

# Global MCP Server Ecosystem Daily Telemetry

> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json
> **Snapshot Timestamp:** `2026-12-29 11:11:50 UTC`

Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.

## Ecosystem Snapshot

| Metric | Live Measurement |
|---|---:|
| **Total Listed MCP Servers** | **108,945** (107,808 deduplicated) |
| **Remote HTTP/SSE Endpoints Probed** | **79,501** (79,544 probed in last 7d) |
| **Local / Stdio Packages** | 29,444 |
| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **73,229 (92.1%)** — 44,812 open + 27,831 auth + 586 config |
| **Broken Remote Endpoints (Down + Non-MCP Error)** | **6,335 (8.0%)** — 5,276 down + 1,059 error |
| **Median Handshake Latency** | **785 ms** |
| **Context Bloat (>20 tools exposed)** | **7,402 servers** (median 7 tools, max 150) |
| **Linked GitHub Repo Rot** | **2,038 404 gone** · 113 archived · 845 stale (of 18,563 checked) |
| **SKILL.md Static Security Scans** | 347 scanned · **32 red flags** · 14 warnings |

## Top Registry Namespaces by Volume

| Namespace | Listed Entries |
|---|---:|
| `io.github.mrfentmen` | 4,409 |
| `io.github.sadri-dridi` | 2,366 |
| `io.github.pipeworx-io` | 2,274 |
| `io.usefulapi` | 2,082 |
| `io.github.mcp-dir` | 1,129 |
| `io.github.CloudCorpRecords` | 1,047 |
| `io.github.theluckystrike` | 869 |
| `app.apick` | 650 |
| `dev.cotlet` | 492 |
| `io.github.Evozim` | 375 |

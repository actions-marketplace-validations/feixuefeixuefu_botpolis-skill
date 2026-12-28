# Global MCP Server Ecosystem Daily Telemetry

> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json
> **Snapshot Timestamp:** `2026-12-28 17:11:01 UTC`

Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.

## Ecosystem Snapshot

| Metric | Live Measurement |
|---|---:|
| **Total Listed MCP Servers** | **107,800** (106,669 deduplicated) |
| **Remote HTTP/SSE Endpoints Probed** | **78,651** (78,650 probed in last 7d) |
| **Local / Stdio Packages** | 29,149 |
| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **72,573 (92.3%)** — 44,414 open + 27,578 auth + 581 config |
| **Broken Remote Endpoints (Down + Non-MCP Error)** | **6,095 (7.7%)** — 4,959 down + 1,136 error |
| **Median Handshake Latency** | **799 ms** |
| **Context Bloat (>20 tools exposed)** | **7,326 servers** (median 7 tools, max 150) |
| **Linked GitHub Repo Rot** | **1,517 404 gone** · 92 archived · 627 stale (of 13,147 checked) |
| **SKILL.md Static Security Scans** | 343 scanned · **32 red flags** · 14 warnings |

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

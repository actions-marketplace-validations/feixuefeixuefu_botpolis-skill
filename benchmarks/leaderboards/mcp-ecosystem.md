# Global MCP Server Ecosystem Daily Telemetry

> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json
> **Snapshot Timestamp:** `2026-12-29 16:54:50 UTC`

Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.

## Ecosystem Snapshot

| Metric | Live Measurement |
|---|---:|
| **Total Listed MCP Servers** | **109,410** (108,280 deduplicated) |
| **Remote HTTP/SSE Endpoints Probed** | **79,850** (79,849 probed in last 7d) |
| **Local / Stdio Packages** | 29,560 |
| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **73,525 (92.1%)** — 44,988 open + 27,951 auth + 586 config |
| **Broken Remote Endpoints (Down + Non-MCP Error)** | **6,345 (7.9%)** — 5,300 down + 1,045 error |
| **Median Handshake Latency** | **795 ms** |
| **Context Bloat (>20 tools exposed)** | **7,416 servers** (median 7 tools, max 150) |
| **Linked GitHub Repo Rot** | **2,085 404 gone** · 115 archived · 856 stale (of 19,018 checked) |
| **SKILL.md Static Security Scans** | 348 scanned · **32 red flags** · 14 warnings |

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
| `app.apick` | 642 |
| `dev.cotlet` | 492 |
| `io.github.Evozim` | 375 |

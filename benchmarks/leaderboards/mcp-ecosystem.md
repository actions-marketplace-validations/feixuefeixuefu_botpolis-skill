# Global MCP Server Ecosystem Daily Telemetry

> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json
> **Snapshot Timestamp:** `2026-12-31 11:11:52 UTC`

Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.

## Ecosystem Snapshot

| Metric | Live Measurement |
|---|---:|
| **Total Listed MCP Servers** | **111,690** (110,545 deduplicated) |
| **Remote HTTP/SSE Endpoints Probed** | **81,687** (81,731 probed in last 7d) |
| **Local / Stdio Packages** | 30,003 |
| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **75,288 (92.2%)** — 46,174 open + 28,517 auth + 597 config |
| **Broken Remote Endpoints (Down + Non-MCP Error)** | **6,432 (7.9%)** — 5,405 down + 1,027 error |
| **Median Handshake Latency** | **774 ms** |
| **Context Bloat (>20 tools exposed)** | **7,588 servers** (median 7 tools, max 150) |
| **Linked GitHub Repo Rot** | **4,135 404 gone** · 223 archived · 1,790 stale (of 36,757 checked) |
| **SKILL.md Static Security Scans** | 360 scanned · **40 red flags** · 15 warnings |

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
| `app.apick` | 648 |
| `dev.cotlet` | 491 |
| `io.github.Evozim` | 375 |

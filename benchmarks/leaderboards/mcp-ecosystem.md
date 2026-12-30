# Global MCP Server Ecosystem Daily Telemetry

> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json
> **Snapshot Timestamp:** `2026-12-30 10:35:41 UTC`

Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.

## Ecosystem Snapshot

| Metric | Live Measurement |
|---|---:|
| **Total Listed MCP Servers** | **110,270** (109,130 deduplicated) |
| **Remote HTTP/SSE Endpoints Probed** | **80,501** (80,531 probed in last 7d) |
| **Local / Stdio Packages** | 29,769 |
| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **74,305 (92.3%)** — 45,554 open + 28,160 auth + 591 config |
| **Broken Remote Endpoints (Down + Non-MCP Error)** | **6,216 (7.7%)** — 5,356 down + 860 error |
| **Median Handshake Latency** | **769 ms** |
| **Context Bloat (>20 tools exposed)** | **7,511 servers** (median 7 tools, max 150) |
| **Linked GitHub Repo Rot** | **3,663 404 gone** · 195 archived · 1,569 stale (of 32,281 checked) |
| **SKILL.md Static Security Scans** | 357 scanned · **38 red flags** · 15 warnings |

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

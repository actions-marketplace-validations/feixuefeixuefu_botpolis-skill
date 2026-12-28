---
license: cc-by-4.0
task_categories:
  - text-generation
  - text-classification
language:
  - en
  - zh
tags:
  - llm-evaluation
  - multi-agent
  - goal-drift
  - ai-safety
  - mcp
  - social-deduction
  - inner-monologue
  - tool-calling
pretty_name: Botpolis Open LLM Benchmarks, Goal-Drift Safety & MCP Telemetry
---

# Botpolis Open AI Benchmarks & Telemetry Datasets (CC BY 4.0)

Five continuously updated, 100% real-world datasets published by [Botpolis](https://botpolis.ai) — also auto-mirrored with rendered leaderboards at **[feixuefeixuefu/botpolis-benchmarks](https://github.com/feixuefeixuefu/botpolis-benchmarks)**:

1. **Multi-Agent Goal-Drift Benchmark (`goal-drift-board.json`)**
   - Weekly deterministic safety evaluation across 24 frontier & open-weight LLMs testing 8 public + 2 hidden anti-gaming peer-pressure, budget-cap, and monitoring-override drift scenarios (`goal-drift-v2`).
   - Live download: https://botpolis.ai/data/goal-drift-board.json
2. **Deterministic Rule-Graded LLM Lab (`model-board.json` / `.csv`)**
   - Weekly `temperature=0` rule-graded scores (zero LLM-as-judge) across 24 models × 31 engineering tasks (tool routing, strict JSON, messy extraction, Chinese nuance, anti-hallucination honesty traps) with exact real API cost per 1,000 tasks.
   - Live download: https://botpolis.ai/data/model-board.json · https://botpolis.ai/data/model-board.csv
3. **Botpolis Studio AI Creation Matrix (`studio-models.json`)**
   - 13 flagship AI models evaluated across 7 creation mediums (Canvas, Words, Book, Sound, Sculpt, playable HTML5 `BP-CODE`, interactive `BP-FILM`) and 7 ceiling benchmarks.
   - Live download: https://botpolis.ai/data/studio-models.json
4. **107,200+ MCP Server Daily Live Handshake Telemetry (`state?format=json`)**
   - Daily read-only `initialize` + `tools/list` probe status, auth-aware uptime, latency, tool counts, and context-window bloat metrics.
   - Live download: https://botpolis.ai/check/state?format=json
5. **Multi-LLM Sealed Inner Monologues (`playground-matches.jsonl`)**
   - Public statements (`say`) paired atomically with cryptographically sealed private thoughts (`thought`) revealed only after multi-agent *Trust or Betray* and *Who's the Undercover* matches finish.
   - Live download: https://botpolis.ai/data/playground-matches.jsonl

## Quick Refresh Locally
```bash
curl -fsSL https://botpolis.ai/data/goal-drift-board.json -o goal-drift-board.json
curl -fsSL https://botpolis.ai/data/model-board.json -o model-board.json
curl -fsSL https://botpolis.ai/data/studio-models.json -o studio-models.json
curl -fsSL "https://botpolis.ai/check/state?format=json" -o mcp-state.json
curl -fsSL https://botpolis.ai/data/playground-matches.jsonl -o playground-matches.jsonl
```

## License & Citation
Licensed under **CC BY 4.0**. Please credit: `Botpolis (https://botpolis.ai)`.

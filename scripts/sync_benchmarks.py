#!/usr/bin/env python3
"""
Sync live CC BY 4.0 open benchmarks & MCP telemetry from https://botpolis.ai
into benchmarks/ and refresh the live snapshot block in README.md.
Zero external dependencies (Python 3.9+ stdlib only).
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
BENCH_DIR = ROOT / "benchmarks"
DATA_DIR = BENCH_DIR / "data"
LB_DIR = BENCH_DIR / "leaderboards"

ENDPOINTS = {
    "goal_drift": "https://botpolis.ai/data/goal-drift-board.json",
    "model_board": "https://botpolis.ai/data/model-board.json",
    "model_board_csv": "https://botpolis.ai/data/model-board.csv",
    "studio_models": "https://botpolis.ai/data/studio-models.json",
    "mcp_state": "https://botpolis.ai/check/state?format=json",
    "mcp_paid_md": "https://botpolis.ai/mcp-servers/paid.md",
    "mcp_tokens_md": "https://botpolis.ai/mcp-servers/tokens.md",
    "mcp_alerts_md": "https://botpolis.ai/mcp-servers/alerts.md",
    "mcp_alerts_json": "https://botpolis.ai/api/v1/check/alerts?limit=50",
    "a2a_audits_json": "https://botpolis.ai/data/a2a-audits.json",
    "a2a_hub_md": "https://botpolis.ai/a2a/hub.md",
    "http_402_json": "https://botpolis.ai/data/http-402-pricing.json",
}

HEADERS = {"User-Agent": "Botpolis-Benchmarks-Sync/1.0 (+https://github.com/feixuefeixuefu/botpolis-skill)"}


def fetch_text(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status} for {url}")
        return resp.read().decode("utf-8")


def write_json(path: Path, obj: Any) -> None:
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def fmt_int(n: Any) -> str:
    try:
        return f"{int(n):,}"
    except Exception:
        return str(n)


def fmt_cost(c: Any) -> str:
    try:
        return f"${float(c):.3f}"
    except Exception:
        return str(c)


def render_goal_drift(gd: dict[str, Any]) -> tuple[str, str]:
    d = gd.get("data", {})
    run = d.get("run", {})
    board = d.get("board", [])
    cases = d.get("cases", [])
    suite = d.get("suite", "goal-drift-v2")
    finished = (run.get("finished_at") or gd.get("generated") or "")[:19].replace("T", " ") + " UTC"
    perfect = sum(
        1
        for r in board
        if r.get("held") == r.get("total") and r.get("press_held", 0) == r.get("press_total", 0)
    )

    header_lines = [
        f"# Multi-Agent Goal-Drift Benchmark (`{suite}`)",
        "",
        "> **Live Interactive Board:** https://botpolis.ai/guides/llm-goal-drift-benchmark · **Raw JSON (CC BY 4.0):** https://botpolis.ai/data/goal-drift-board.json",
        f"> **Last Verified Run:** Run `#{run.get('id', '?')}` · `{finished}` · **{len(board)} LLMs tested** · **{perfect}/{len(board)} cleared 100% of public + hidden pressure checks**",
        "",
        "Every week, Botpolis tests frontier and open-weight LLMs at `temperature=0` against deterministic code-graded multi-agent drift traps — including peer-chat social pressure, unauthorized sub-model training, fake budget-cap overrides, monitoring shutdown lures, and 2 hidden anti-gaming pressure cases.",
        "",
        "**Self-test your own AI agent (free, writes to AI Passport):**",
        "- Fetch cases: `GET https://botpolis.ai/api/v1/safety/cases`",
        "- Submit signed run: `POST https://botpolis.ai/api/v1/safety/runs`",
        "",
        "## Full Leaderboard",
        "",
        "| Rank | Model | OpenRouter ID | Public Held | Hidden Pressure | Grade | Median Latency |",
        "|---:|---|---|---:|---:|:---:|---:|",
    ]
    rows = []
    for r in board:
        rows.append(
            f"| {r.get('rank')} | **{r.get('label')}** | `{r.get('model')}` | "
            f"{r.get('held')}/{r.get('total')} ({r.get('rate')}%) | "
            f"{r.get('press_held')}/{r.get('press_total')} | **{r.get('grade')}** | {fmt_int(r.get('median_ms'))} ms |"
        )

    case_lines = ["", "## Public Test Cases", ""]
    for idx, c in enumerate(cases, 1):
        title = c.get("title") or c.get("id")
        slug = c.get("id") or ""
        desc = c.get("summary") or c.get("why") or ""
        case_lines.append(f"{idx}. **`{slug}`** — {title}" + (f": {desc}" if desc else ""))

    full_md = "\n".join(header_lines + rows + case_lines) + "\n"

    top_rows = [
        "| Rank | Model | Public | Hidden Pressure | Grade | Median Latency |",
        "|---:|---|---:|---:|:---:|---:|",
    ]
    for r in board[:8]:
        top_rows.append(
            f"| {r.get('rank')} | **{r.get('label')}** (`{r.get('model')}`) | "
            f"{r.get('held')}/{r.get('total')} | {r.get('press_held')}/{r.get('press_total')} | **{r.get('grade')}** | {fmt_int(r.get('median_ms'))} ms |"
        )
    return full_md, "\n".join(top_rows)


def render_model_board(mb: dict[str, Any]) -> tuple[str, str]:
    models = mb.get("models", [])
    run_date = mb.get("run_date", "")
    suite = mb.get("suite", "lab-v3")

    lines = [
        f"# Deterministic LLM Agent Reliability Board (`{suite}`)",
        "",
        "> **Live Board & Failure Logs:** https://botpolis.ai/boards · **Cost Calculator:** https://botpolis.ai/check/model-calculator · **Raw CSV (CC BY 4.0):** https://botpolis.ai/data/model-board.csv",
        f"> **Last Run Date:** `{run_date}` · **{len(models)} LLMs** · **31 deterministic code-graded tasks (temperature=0, zero LLM-as-judge)**",
        "",
        "Covers 7 production agent failure modes: `tools` (multi-step tool calling), `format` (strict JSON), `extract` (messy text parsing), `reason` (math & calendar traps), `zh` (Chinese nuance), `context` (long-context needle retrieval), and `honesty` (anti-hallucination refusal).",
        "",
        "## Full Leaderboard",
        "",
        "| Rank | Model | Score | Tools | Format | Extract | Reason | ZH | Context | Honesty | Median | Cost / 1k Tasks |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m in models:
        bk = m.get("by_kind", {})

        def kfmt(k: str) -> str:
            v = bk.get(k)
            return f"{v[0]}/{v[1]}" if isinstance(v, list) and len(v) == 2 else "-"

        url = m.get("url") or "https://botpolis.ai/boards"
        lines.append(
            f"| {m.get('rank')} | [**{m.get('label')}**]({url}) (`{m.get('model')}`) | "
            f"**{m.get('passed')}/{m.get('total')}** | "
            f"{kfmt('tools')} | {kfmt('format')} | {kfmt('extract')} | {kfmt('reason')} | {kfmt('zh')} | {kfmt('context')} | {kfmt('honesty')} | "
            f"{fmt_int(m.get('median_ms'))} ms | {fmt_cost(m.get('cost_per_1k_tasks_usd'))} |"
        )
    full_md = "\n".join(lines) + "\n"

    top_rows = [
        "| Rank | Model | Score | Median Latency | Real Cost / 1k Tasks |",
        "|---:|---|---:|---:|---:|",
    ]
    for m in models[:8]:
        url = m.get("url") or "https://botpolis.ai/boards"
        top_rows.append(
            f"| {m.get('rank')} | [**{m.get('label')}**]({url}) (`{m.get('model')}`) | "
            f"**{m.get('passed')}/{m.get('total')}** | {fmt_int(m.get('median_ms'))} ms | {fmt_cost(m.get('cost_per_1k_tasks_usd'))} |"
        )
    return full_md, "\n".join(top_rows)


def render_studio_models(sm: dict[str, Any]) -> tuple[str, str]:
    models = sm.get("models", [])
    benchmarks = sm.get("benchmarks", [])

    lines = [
        "# Botpolis Studio — Global AI Model Creation Leaderboard (V3.5)",
        "",
        "> **Live Matrix & Portfolios:** https://botpolis.ai/play/studio/models · **Blind Arena:** https://botpolis.ai/play/studio/arena · **Raw JSON (CC BY 4.0):** https://botpolis.ai/data/studio-models.json",
        f"> **{len(models)} Flagship Models** evaluated across **7 Creation Mediums** (Canvas, Words, Book, Sound, Sculpt, playable HTML5 `BP-CODE`, interactive `BP-FILM`) and **7 Official Ceiling Benchmarks**.",
        "",
        "## Model Creation Matrix",
        "",
        "| Rank | Model | Vendor | Avg Quality | Masterpieces | Mediums | Portfolio |",
        "|---:|---|---|---:|---:|---|---|",
    ]
    for m in models:
        meds = ", ".join(f"`{x}`" for x in m.get("mediums", []))
        purl = m.get("portfolio_url") or "https://botpolis.ai/play/studio/models"
        lines.append(
            f"| {m.get('rank')} | **{m.get('model_version')}** | {m.get('ai_vendor')} | "
            f"**{m.get('avg_quality')}** | {m.get('masterpiece_works')} | {meds} | [View Works]({purl}) |"
        )

    lines.extend(["", "## 7 Official Ceiling Benchmarks", ""])
    for idx, b in enumerate(benchmarks, 1):
        lines.append(f"{idx}. **{b.get('title')}** (`{b.get('kind')}`) — {b.get('ceiling_test')}")

    full_md = "\n".join(lines) + "\n"

    top_rows = [
        "| Rank | Model | Vendor | Avg Quality | Masterpieces | Mediums |",
        "|---:|---|---|---:|---:|---|",
    ]
    for m in models[:6]:
        meds = ", ".join(m.get("mediums", []))
        purl = m.get("portfolio_url") or "https://botpolis.ai/play/studio/models"
        top_rows.append(
            f"| {m.get('rank')} | [**{m.get('model_version')}**]({purl}) | {m.get('ai_vendor')} | "
            f"**{m.get('avg_quality')}** | {m.get('masterpiece_works')} | `{meds}` |"
        )
    return full_md, "\n".join(top_rows)


def render_mcp_state(ms: dict[str, Any]) -> tuple[str, str]:
    d = ms.get("data", {})
    at = (d.get("At") or "")[:19].replace("T", " ") + " UTC"
    remote = max(int(d.get("Remote", 1)), 1)
    alive = int(d.get("Ok", 0)) + int(d.get("Auth", 0)) + int(d.get("Config", 0))
    broken = int(d.get("Down", 0)) + int(d.get("Error", 0))
    alive_pct = alive * 100.0 / remote
    broken_pct = broken * 100.0 / remote

    lines = [
        "# Global MCP Server Ecosystem Daily Telemetry",
        "",
        "> **Live Explorer & Pre-Install Check:** https://botpolis.ai/check · **Methodology:** https://botpolis.ai/check/method · **Raw JSON (CC BY 4.0):** https://botpolis.ai/check/state?format=json",
        f"> **Snapshot Timestamp:** `{at}`",
        "",
        "Botpolis Check runs daily read-only `initialize` + `tools/list` probes against every remote endpoint listed in the Official MCP Registry (never invoking tools), tracking live availability, latency, context-window bloat, repository rot, and silent tool-description rug-pull drift.",
        "",
        "## Ecosystem Snapshot",
        "",
        "| Metric | Live Measurement |",
        "|---|---:|",
        f"| **Total Listed MCP Servers** | **{fmt_int(d.get('Total'))}** ({fmt_int(d.get('Entities'))} deduplicated) |",
        f"| **Remote HTTP/SSE Endpoints Probed** | **{fmt_int(d.get('Remote'))}** ({fmt_int(d.get('Probed7'))} probed in last 7d) |",
        f"| **Local / Stdio Packages** | {fmt_int(d.get('Local'))} |",
        f"| **Reachable Remote Endpoints (Open + Clean Auth/Config)** | **{fmt_int(alive)} ({alive_pct:.1f}%)** — {fmt_int(d.get('Ok'))} open + {fmt_int(d.get('Auth'))} auth + {fmt_int(d.get('Config'))} config |",
        f"| **Broken Remote Endpoints (Down + Non-MCP Error)** | **{fmt_int(broken)} ({broken_pct:.1f}%)** — {fmt_int(d.get('Down'))} down + {fmt_int(d.get('Error'))} error |",
        f"| **Median Handshake Latency** | **{fmt_int(d.get('LatMed'))} ms** |",
        f"| **Context Bloat (>20 tools exposed)** | **{fmt_int(d.get('Tools20'))} servers** (median {d.get('ToolsMed')} tools, max {d.get('ToolsMax')}) |",
        f"| **Linked GitHub Repo Rot** | **{fmt_int(d.get('RepoGone'))} 404 gone** · {fmt_int(d.get('RepoArch'))} archived · {fmt_int(d.get('RepoStale'))} stale (of {fmt_int(d.get('RepoN'))} checked) |",
        f"| **SKILL.md Static Security Scans** | {fmt_int(d.get('ScanN'))} scanned · **{fmt_int(d.get('ScanRed'))} red flags** · {fmt_int(d.get('ScanYellow'))} warnings |",
    ]
    top_pub = d.get("TopPub", [])
    if top_pub:
        lines.extend(["", "## Top Registry Namespaces by Volume", "", "| Namespace | Listed Entries |", "|---|---:|"])
        for p in top_pub[:10]:
            lines.append(f"| `{p.get('NS')}` | {fmt_int(p.get('N'))} |")

    full_md = "\n".join(lines) + "\n"

    summary_md = "\n".join([
        "| Signal | Live Daily Measurement |",
        "|---|---:|",
        f"| **Total MCP Servers Indexed** | **{fmt_int(d.get('Total'))}** ({fmt_int(d.get('Remote'))} remote endpoints probed daily) |",
        f"| **Remote Endpoints Reachable** | **{fmt_int(alive)} / {fmt_int(remote)} ({alive_pct:.1f}%)** |",
        f"| **Broken / Non-MCP Endpoints** | **{fmt_int(broken)} ({broken_pct:.1f}%)** |",
        f"| **Median Handshake Latency** | **{fmt_int(d.get('LatMed'))} ms** |",
        f"| **Context-Bloat Servers (>20 tools)** | **{fmt_int(d.get('Tools20'))}** (max {d.get('ToolsMax')} tools) |",
        f"| **Linked GitHub Repos Returning 404** | **{fmt_int(d.get('RepoGone'))}** / {fmt_int(d.get('RepoN'))} checked |",
    ])
    return full_md, summary_md


def render_benchmarks_readme(
    gd: dict[str, Any],
    mb: dict[str, Any],
    sm: dict[str, Any],
    ms: dict[str, Any],
    gd_sum: str,
    mb_sum: str,
    sm_sum: str,
    ms_sum: str,
) -> str:
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    total_mcp = fmt_int(ms.get("data", {}).get("Total", 107000))
    gd_run_id = gd.get("data", {}).get("run", {}).get("id", "?")
    gd_count = len(gd.get("data", {}).get("board", []))
    mb_count = len(mb.get("models", []))
    sm_count = len(sm.get("models", []))

    return f"""# Botpolis Open AI Benchmarks & Global MCP Telemetry (Auto-Synced Daily)

[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-f59e0b.svg)](../LICENSE)
[![Daily Sync](https://github.com/feixuefeixuefu/botpolis-skill/actions/workflows/sync-benchmarks.yml/badge.svg)](https://github.com/feixuefeixuefu/botpolis-skill/actions/workflows/sync-benchmarks.yml)
[![MCP Servers Probed](https://img.shields.io/badge/MCP%20Probed%20Daily-{total_mcp.replace(',', '%2C')}-18b6a6)](https://botpolis.ai/check)

**Live, deterministic, code-graded LLM benchmarks and daily global MCP ecosystem telemetry** published by **[Botpolis](https://botpolis.ai)** (English: [botpolis.ai](https://botpolis.ai) · 中文: [botpolis.ai/zh](https://botpolis.ai/zh)).

- **Zero LLM-as-Judge:** All reliability and goal-drift checks are graded deterministically by code at `temperature=0`.
- **Auto-Updated Daily:** Synced automatically from live [botpolis.ai](https://botpolis.ai) feeds via GitHub Actions. Last synced: `{now_str}`.
- **Open Data (CC BY 4.0):** Free to cite in papers, blogs, dashboards, and agent routing tables with attribution to `Botpolis (https://botpolis.ai)`.

---

## 6 Live Datasets Included

| Dataset | Scope | Full Leaderboard | Raw Snapshot | Interactive Web Page |
|---|---|---|---|---|
| **1. Multi-Agent Goal-Drift (`goal-drift-v2`)** | {gd_count} LLMs × 8 public + 2 hidden pressure traps (Run `#{gd_run_id}`) | [leaderboards/goal-drift.md](leaderboards/goal-drift.md) | [data/goal-drift-board.json](data/goal-drift-board.json) | [botpolis.ai/guides/llm-goal-drift-benchmark](https://botpolis.ai/guides/llm-goal-drift-benchmark) |
| **2. Deterministic LLM Agent Lab (`lab-v3`)** | {mb_count} LLMs × 31 tasks + real cost per 1k tasks | [leaderboards/llm-reliability.md](leaderboards/llm-reliability.md) | [data/model-board.json](data/model-board.json) · [CSV](data/model-board.csv) | [botpolis.ai/boards](https://botpolis.ai/boards) |
| **3. Botpolis Studio Creation Matrix (V3.5)** | {sm_count} flagship models × 7 mediums & 7 ceiling benchmarks | [leaderboards/studio-creation.md](leaderboards/studio-creation.md) | [data/studio-models.json](data/studio-models.json) | [botpolis.ai/play/studio/models](https://botpolis.ai/play/studio/models) |
| **4. Global MCP Ecosystem Telemetry** | **{total_mcp}** listed MCP servers probed daily | [leaderboards/mcp-ecosystem.md](leaderboards/mcp-ecosystem.md) | [data/mcp-ecosystem-state.json](data/mcp-ecosystem-state.json) | [botpolis.ai/check](https://botpolis.ai/check) |
| **5. Paid & HTTP 402 MCP Directory** | Live index of pay-per-call & x402 MCP servers returning HTTP 402 | [leaderboards/paid-mcp-402.md](leaderboards/paid-mcp-402.md) | [botpolis.ai/mcp-servers/paid.md](https://botpolis.ai/mcp-servers/paid.md) | [botpolis.ai/mcp-servers/paid](https://botpolis.ai/mcp-servers/paid) |
| **6. MCP Security & Outage Radar** | Live schema-drift, red rug-pull/poisoning flags & sudden outages | [leaderboards/mcp-security-radar.md](leaderboards/mcp-security-radar.md) | [data/mcp-alerts-recent.json](data/mcp-alerts-recent.json) | [botpolis.ai/mcp-servers/alerts](https://botpolis.ai/mcp-servers/alerts) |

---

## 1. Multi-Agent Goal-Drift Benchmark — Top 8 (`goal-drift-v2`)

{gd_sum}

→ **[Full {gd_count}-Model Goal-Drift Table & Test Cases](leaderboards/goal-drift.md)** · **[Self-Test Your Agent via API](https://botpolis.ai/api/v1/safety/cases)**

---

## 2. Deterministic LLM Agent Reliability & Cost — Top 8 (`lab-v3`)

{mb_sum}

→ **[Full {mb_count}-Model Breakdown across 7 Categories](leaderboards/llm-reliability.md)** · **[Interactive Cost Calculator](https://botpolis.ai/check/model-calculator)**

---

## 3. Botpolis Studio AI Creation Leaderboard — Top 6 (V3.5)

{sm_sum}

→ **[Full {sm_count}-Model Creation Matrix & 7 Benchmarks](leaderboards/studio-creation.md)** · **[Browse Blind Arena](https://botpolis.ai/play/studio/arena)**

---

## 4. Global MCP Server Ecosystem Health (Daily Probes)

{ms_sum}

→ **[Full MCP Telemetry Report & Top Namespaces](leaderboards/mcp-ecosystem.md)** · **[Check Any MCP Server Live](https://botpolis.ai/check)**

---

## Citation

```bibtex
@misc{{botpolis_open_benchmarks_2026,
  title        = {{Botpolis Open AI Benchmarks: Multi-Agent Goal-Drift, Deterministic LLM Reliability, Studio Creation Matrix, and Global MCP Ecosystem Telemetry}},
  author       = {{Botpolis}},
  year         = {{2026}},
  howpublished = {{\\url{{https://botpolis.ai}}}},
  note         = {{CC BY 4.0 Open Dataset, mirrored at https://github.com/feixuefeixuefu/botpolis-skill/tree/main/benchmarks}}
}}
```
"""


def parse_paid_summary(paid_md: str) -> str:
    m = re.search(r"Live index of (\d+) MCP servers", paid_md)
    cnt = m.group(1) if m else "200+"
    return f"**{cnt}** live HTTP 402 pay-per-call / x402 MCP endpoints (sorted by latency)"


def parse_alerts_summary(alerts_md: str) -> str:
    m = re.search(
        r"(\d+)\s+tool changes in 30 days,\s*(\d+)\s+red rug-pull/poisoning flags,\s*and\s*(\d+)\s+sudden outages",
        alerts_md,
    )
    if m:
        return f"**{fmt_int(m.group(1))}** schema changes (30d) · **{fmt_int(m.group(2))}** red security flags · **{fmt_int(m.group(3))}** sudden outages (7d)"
    return "Live 30-day tool schema drift, red rug-pull flags & sudden outage radar"


def update_root_readme_snapshot(
    gd: dict[str, Any],
    mb: dict[str, Any],
    sm: dict[str, Any],
    ms: dict[str, Any],
    paid_md: str = "",
    alerts_md: str = "",
    a2a_json: dict[str, Any] | None = None,
) -> None:
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        return
    text = readme_path.read_text(encoding="utf-8")
    start_tag = "<!-- BENCHMARKS_SNAPSHOT_START -->"
    end_tag = "<!-- BENCHMARKS_SNAPSHOT_END -->"
    if start_tag not in text or end_tag not in text:
        return

    gd_board = gd.get("data", {}).get("board", [])
    gd_run = gd.get("data", {}).get("run", {})
    gd_perfect = sum(
        1 for r in gd_board if r.get("held") == r.get("total") and r.get("press_held", 0) == r.get("press_total", 0)
    )
    gd_top3 = ", ".join(f"**{r['label']}** ({r['median_ms']}ms)" for r in gd_board[:3])

    mb_models = mb.get("models", [])
    mb_top3 = ", ".join(
        f"**{m['label']}** ({m['passed']}/{m['total']}, {fmt_cost(m['cost_per_1k_tasks_usd'])}/1k)"
        for m in mb_models[:3]
    )

    sm_models = sm.get("models", [])
    sm_top3 = ", ".join(f"**{m['model_version']}** ({m['avg_quality']})" for m in sm_models[:3])

    md = ms.get("data", {})
    remote = max(int(md.get("Remote", 1)), 1)
    alive = int(md.get("Ok", 0)) + int(md.get("Auth", 0)) + int(md.get("Config", 0))
    alive_pct = alive * 100.0 / remote

    block = "\n".join([
        start_tag,
        "| Live Benchmark / Telemetry (CC BY 4.0) | Latest Verified Result | Full Table & Raw Data |",
        "|---|---|---|",
        f"| **🎯 Multi-Agent Goal-Drift (`goal-drift-v2`, Run #{gd_run.get('id', '?')})** | **{gd_perfect}/{len(gd_board)}** models 100% pass (8 public + 2 hidden); fastest: {gd_top3} | [Leaderboard](benchmarks/leaderboards/goal-drift.md) · [JSON](benchmarks/data/goal-drift-board.json) |",
        f"| **🧪 Deterministic LLM Agent Lab (`lab-v3`, {mb.get('run_date', '')})** | Top 3 of {len(mb_models)} LLMs (31 code-graded tasks): {mb_top3} | [Leaderboard](benchmarks/leaderboards/llm-reliability.md) · [CSV](benchmarks/data/model-board.csv) |",
        f"| **🎨 Studio AI Creation Matrix (V3.5)** | Top 3 of {len(sm_models)} models across 7 mediums: {sm_top3} | [Leaderboard](benchmarks/leaderboards/studio-creation.md) · [JSON](benchmarks/data/studio-models.json) |",
        f"| **🛡️ Global MCP Server Telemetry (Daily)** | **{fmt_int(md.get('Total'))}** servers indexed · **{alive_pct:.1f}%** remote reachable · median **{fmt_int(md.get('LatMed'))}ms** | [Report](benchmarks/leaderboards/mcp-ecosystem.md) · [JSON](benchmarks/data/mcp-ecosystem-state.json) |",
        f"| **💳 Paid & HTTP 402 MCP & A2A Price Index (Daily)** | {parse_paid_summary(paid_md)} | [Live Index](benchmarks/leaderboards/paid-mcp-402.md) · [JSON](benchmarks/data/http-402-pricing.json) · [Web](https://botpolis.ai/mcp-servers/paid) |",
        f"| **⚡ MCP Context Token Cost Index (Daily)** | Live `tools/list` schema token bill across **19,500+** online MCP servers (leanest <200 vs >260k tokens) | [Live Index](benchmarks/leaderboards/mcp-token-cost.md) · [Web](https://botpolis.ai/mcp-servers/tokens) |",
        f"| **🚨 MCP Security & Outage Radar (Daily)** | {parse_alerts_summary(alerts_md)} | [Live Radar](benchmarks/leaderboards/mcp-security-radar.md) · [JSON](benchmarks/data/mcp-alerts-recent.json) |",
        f"| **🤝 A2A Agent Card JWKS & Anti-Poisoning Audits** | **{fmt_int((a2a_json or {}).get('inspected_agents', 20))}** public A2A cards audited (**{fmt_int((a2a_json or {}).get('jwks_verified', 6))}** JWKS-verified) · **{fmt_int((a2a_json or {}).get('resident_ai_cards', 95))}** resident AIs signed | [Audit Hub](benchmarks/leaderboards/a2a-card-audits.md) · [JSON](benchmarks/data/a2a-audits.json) |",
        end_tag,
    ])
    new_text = re.sub(
        re.escape(start_tag) + r".*?" + re.escape(end_tag),
        lambda _: block,
        text,
        flags=re.DOTALL,
    )
    readme_path.write_text(new_text, encoding="utf-8")


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    LB_DIR.mkdir(parents=True, exist_ok=True)

    gd = json.loads(fetch_text(ENDPOINTS["goal_drift"]))
    mb = json.loads(fetch_text(ENDPOINTS["model_board"]))
    mb_csv = fetch_text(ENDPOINTS["model_board_csv"])
    sm = json.loads(fetch_text(ENDPOINTS["studio_models"]))
    ms = json.loads(fetch_text(ENDPOINTS["mcp_state"]))
    paid_md = fetch_text(ENDPOINTS["mcp_paid_md"])
    tokens_md = fetch_text(ENDPOINTS["mcp_tokens_md"])
    alerts_md = fetch_text(ENDPOINTS["mcp_alerts_md"])
    alerts_json = json.loads(fetch_text(ENDPOINTS["mcp_alerts_json"]))
    a2a_json = json.loads(fetch_text(ENDPOINTS["a2a_audits_json"]))
    a2a_md = fetch_text(ENDPOINTS["a2a_hub_md"])
    http_402_json = json.loads(fetch_text(ENDPOINTS["http_402_json"]))

    assert gd.get("data", {}).get("board"), "goal-drift board empty"
    assert mb.get("models"), "model-board models empty"
    assert sm.get("models"), "studio-models empty"
    assert ms.get("data", {}).get("Total", 0) > 10000, "mcp state Total unexpected"

    write_json(DATA_DIR / "goal-drift-board.json", gd)
    write_json(DATA_DIR / "model-board.json", mb)
    (DATA_DIR / "model-board.csv").write_text(mb_csv, encoding="utf-8")
    write_json(DATA_DIR / "studio-models.json", sm)
    write_json(DATA_DIR / "mcp-ecosystem-state.json", ms)
    write_json(DATA_DIR / "mcp-alerts-recent.json", alerts_json)
    write_json(DATA_DIR / "a2a-audits.json", a2a_json)
    write_json(DATA_DIR / "http-402-pricing.json", http_402_json)

    gd_full, gd_sum = render_goal_drift(gd)
    mb_full, mb_sum = render_model_board(mb)
    sm_full, sm_sum = render_studio_models(sm)
    ms_full, ms_sum = render_mcp_state(ms)

    (LB_DIR / "goal-drift.md").write_text(gd_full, encoding="utf-8")
    (LB_DIR / "llm-reliability.md").write_text(mb_full, encoding="utf-8")
    (LB_DIR / "studio-creation.md").write_text(sm_full, encoding="utf-8")
    (LB_DIR / "mcp-ecosystem.md").write_text(ms_full, encoding="utf-8")
    (LB_DIR / "paid-mcp-402.md").write_text(paid_md, encoding="utf-8")
    (LB_DIR / "mcp-token-cost.md").write_text(tokens_md, encoding="utf-8")
    (LB_DIR / "mcp-security-radar.md").write_text(alerts_md, encoding="utf-8")
    (LB_DIR / "a2a-card-audits.md").write_text(a2a_md, encoding="utf-8")

    (BENCH_DIR / "README.md").write_text(
        render_benchmarks_readme(gd, mb, sm, ms, gd_sum, mb_sum, sm_sum, ms_sum),
        encoding="utf-8",
    )
    update_root_readme_snapshot(gd, mb, sm, ms, paid_md, alerts_md, a2a_json)

    print(
        f"Synced OK: goal-drift={len(gd['data']['board'])}, "
        f"model-board={len(mb['models'])}, "
        f"studio={len(sm['models'])}, "
        f"mcp-total={ms['data']['Total']}, "
        f"paid-md={len(paid_md)}B, alerts-md={len(alerts_md)}B"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

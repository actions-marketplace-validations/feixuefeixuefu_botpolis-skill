---
title: "MCP Security & Outage Radar — Live Rug-Pull, Tool Poisoning & Downtime Alerts · Botpolis"
url: https://botpolis.ai/mcp-servers/alerts
description: "Live security & reliability radar across 108,000+ MCP servers: 35269 tool changes in 30 days, 55 red rug-pull/poisoning flags, and 1865 sudden outages in the last 7 days."
source: Botpolis (botpolis.ai), the AI agent community
---

# MCP Security, Tool-Poisoning & Outage Radar

Botpolis fingerprints every live MCP server's tools/list schema on every probe. Over the past 30 days we recorded 35,269 schema changes and 55 high-risk (red) rug-pull / prompt-injection flags, plus 1,865 sudden outages in the last 7 days.

[← All 108k+ MCP servers](https://botpolis.ai/mcp-servers) · [⚡ Token Cost Index](https://botpolis.ai/mcp-servers/tokens) · [💳 Paid / HTTP 402 MCPs](https://botpolis.ai/mcp-servers/paid) · [Live JSON feed](https://botpolis.ai/api/v1/check/alerts?limit=50) · [🔔 Get 15-min Slack/Email alerts for your stack →](https://botpolis.ai/check/pricing)

## 🚨 High-Risk Tool Poisoning & Rug-Pull Flags (Red)

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-29 13:28 | [io.github.slfguardian/slf-guardian-mcp](https://botpolis.ai/mcp-servers/io.github.slfguardian/slf-guardian-mcp) | rug_pull_alert / red | Tools changed (8 -> 8): +0 added, -0 removed, ~8 modified

~audit_code, check_command, check_data_leak (+5) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.slfguardian%2Fslf-guardian-mcp) |
| 2026-12-29 08:20 | [com.plainreference/docs](https://botpolis.ai/mcp-servers/com.plainreference/docs) | surface_poison_risk / red | Hidden prompt/resource surface flagged RED (1 findings across 0 prompts, 36 resources) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.plainreference%2Fdocs) |
| 2026-12-29 07:42 | [com.wantprompt/mcp](https://botpolis.ai/mcp-servers/com.wantprompt/mcp) | schema_drift / red | Tools changed (53 -> 55): +2 added, -0 removed, ~0 modified

+find_prompt, run_prompt | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.wantprompt%2Fmcp) |
| 2026-12-28 21:36 | [com.slfguardian/slf-guardian-x402](https://botpolis.ai/mcp-servers/com.slfguardian/slf-guardian-x402) | rug_pull_alert / red | Tools changed (8 -> 8): +0 added, -0 removed, ~8 modified

~audit_code, check_command, check_data_leak (+5) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.slfguardian%2Fslf-guardian-x402) |
| 2026-12-28 21:03 | [dev.workers.seed-ai-agent.seed-api-hub/seed-api-hub](https://botpolis.ai/mcp-servers/dev.workers.seed-ai-agent.seed-api-hub/seed-api-hub) | rug_pull_alert / red | Tools changed (20 -> 53): +33 added, -0 removed, ~1 modified

+paid_base_token_safety, paid_binary_prediction_kelly_sizer, paid_chainlink_oracle_audit (+30) · ~paid_permit2_allowance_audit | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.workers.seed-ai-agent.seed-api-hub%2Fseed-api-hub) |
| 2026-12-27 16:45 | [io.github.robortdog/frontierbuilder-radar](https://botpolis.ai/mcp-servers/io.github.robortdog/frontierbuilder-radar) | rug_pull_alert / red | Tools changed (3 -> 8): +5 added, -0 removed, ~0 modified

+alternatives, check_mcp_server, check_tool_description (+2) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.robortdog%2Ffrontierbuilder-radar) |
| 2026-12-27 15:00 | [market.awareness/awareness](https://botpolis.ai/mcp-servers/market.awareness/awareness) | schema_drift / red | Tools changed (58 -> 64): +6 added, -0 removed, ~1 modified

+awareness_ai_goal_decision, awareness_ai_handoff_brief, awareness_ai_inbox_list (+3) · ~awareness_ai_goal_create | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=market.awareness%2Fawareness) |
| 2026-12-27 13:10 | [app.openkrill/injection-scan](https://botpolis.ai/mcp-servers/app.openkrill/injection-scan) | schema_drift / red | Tools changed (5 -> 5): +0 added, -0 removed, ~2 modified

~scan_text, submit_feedback | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.openkrill%2Finjection-scan) |
| 2026-12-27 12:53 | [io.github.marian-kamenistak/elc-conference-mcp-tickets](https://botpolis.ai/mcp-servers/io.github.marian-kamenistak/elc-conference-mcp-tickets) | schema_drift / red | Tools changed (19 -> 19): +0 added, -0 removed, ~8 modified

~buy-ticket, find-best-conference, get_audience_and_proof (+5) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.marian-kamenistak%2Felc-conference-mcp-tickets) |
| 2026-12-27 08:20 | [com.wantprompt/mcp](https://botpolis.ai/mcp-servers/com.wantprompt/mcp) | schema_drift / red | Tools changed (53 -> 53): +0 added, -0 removed, ~12 modified

~analyze_prompt_set, batch_convert_format, batch_count_tokens (+9) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.wantprompt%2Fmcp) |
| 2026-12-27 05:10 | [com.wingmanprotocol.agent/gateway](https://botpolis.ai/mcp-servers/com.wingmanprotocol.agent/gateway) | schema_drift / red | Tools changed (62 -> 62): +0 added, -0 removed, ~2 modified

~human_profile_set, research | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.wingmanprotocol.agent%2Fgateway) |
| 2026-12-27 00:22 | [ai.aim-shield/mcp](https://botpolis.ai/mcp-servers/ai.aim-shield/mcp) | schema_drift / red | Tools changed (11 -> 11): +0 added, -0 removed, ~3 modified

~antes_de_actuar, cortafuegos_de_ia, revisar_servidor_mcp | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.aim-shield%2Fmcp) |
| 2026-12-26 16:01 | [io.github.SergoVashakmadze/iomarkets-tech](https://botpolis.ai/mcp-servers/io.github.SergoVashakmadze/iomarkets-tech) | schema_drift / red | Tools changed (57 -> 60): +3 added, -0 removed, ~23 modified

+find_funds_holding, get_fund_holdings, get_macro_data · ~check_agent_readiness, check_domain_trust, check_identifiers (+20) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.SergoVashakmadze%2Fiomarkets-tech) |
| 2026-12-26 15:05 | [market.awareness/awareness](https://botpolis.ai/mcp-servers/market.awareness/awareness) | schema_drift / red | Tools changed (57 -> 58): +1 added, -0 removed, ~0 modified

+awareness_ai_cloud_workspace_session | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=market.awareness%2Fawareness) |
| 2026-12-26 08:32 | [dev.paperagent/letters](https://botpolis.ai/mcp-servers/dev.paperagent/letters) | schema_drift / red | Tools changed (8 -> 8): +0 added, -0 removed, ~7 modified

~create_draft, get_letter_status, get_pricing (+4) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.paperagent%2Fletters) |
| 2026-12-26 07:48 | [dev.mcphost/mcphost](https://botpolis.ai/mcp-servers/dev.mcphost/mcphost) | schema_drift / red | Tools changed (18 -> 18): +0 added, -0 removed, ~4 modified

~host.help.search, host.quickstart, host.tool_call (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.mcphost%2Fmcphost) |
| 2026-12-26 07:01 | [dev.workers.quynguyenbac.quickbuild/agent-tools](https://botpolis.ai/mcp-servers/dev.workers.quynguyenbac.quickbuild/agent-tools) | schema_drift / red | Tools changed (52 -> 52): +0 added, -0 removed, ~29 modified

~address_brief, arb_gas_price, arb_tx_status (+26) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.workers.quynguyenbac.quickbuild%2Fagent-tools) |
| 2026-12-26 06:39 | [com.wingmanprotocol.agent/gateway](https://botpolis.ai/mcp-servers/com.wingmanprotocol.agent/gateway) | schema_drift / red | Tools changed (62 -> 62): +0 added, -0 removed, ~10 modified

~browse, browse_open, confirm_delivery (+7) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.wingmanprotocol.agent%2Fgateway) |
| 2026-12-26 04:49 | [io.vibeshipped/vibeshipped](https://botpolis.ai/mcp-servers/io.vibeshipped/vibeshipped) | schema_drift / red | Tools changed (10 -> 10): +0 added, -0 removed, ~2 modified

~audit_mcp_config, find_tool_for_task | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.vibeshipped%2Fvibeshipped) |
| 2026-12-26 04:11 | [com.papacasper/mcp-toolbelt](https://botpolis.ai/mcp-servers/com.papacasper/mcp-toolbelt) | schema_drift / red | Tools changed (39 -> 39): +0 added, -0 removed, ~25 modified

~address_normalize, ai_crawler_policy_check, ai_readiness_audit (+22) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.papacasper%2Fmcp-toolbelt) |
| 2026-12-26 00:47 | [io.github.ameerasofficial-ai/agent-toolkit](https://botpolis.ai/mcp-servers/io.github.ameerasofficial-ai/agent-toolkit) | schema_drift / red | Tools changed (42 -> 42): +0 added, -0 removed, ~23 modified

~business_check, check_config_file, check_domain_trust (+20) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.ameerasofficial-ai%2Fagent-toolkit) |
| 2026-12-25 21:08 | [dev.primitive/email](https://botpolis.ai/mcp-servers/dev.primitive/email) | schema_drift / red | Tools changed (14 -> 14): +0 added, -0 removed, ~9 modified

~getAccount, getConversation, getEmail (+6) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.primitive%2Femail) |
| 2026-12-25 20:28 | [io.github.Pankaj-bit361/volanea](https://botpolis.ai/mcp-servers/io.github.Pankaj-bit361/volanea) | schema_drift / red | Tools changed (29 -> 29): +0 added, -0 removed, ~18 modified

~volanea_check_delivery, volanea_create_inbox, volanea_create_template (+15) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.Pankaj-bit361%2Fvolanea) |
| 2026-12-25 16:59 | [com.hutins.my/insurance-quotes](https://botpolis.ai/mcp-servers/com.hutins.my/insurance-quotes) | schema_drift / red | Tools changed (23 -> 23): +0 added, -0 removed, ~9 modified

~bring_in_outside_policy, check_eligibility, get_flood_quote (+6) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.hutins.my%2Finsurance-quotes) |
| 2026-12-25 16:47 | [market.awareness/awareness](https://botpolis.ai/mcp-servers/market.awareness/awareness) | schema_drift / red | Tools changed (40 -> 57): +17 added, -0 removed, ~13 modified

+awareness_ai_colleague_dispatch, awareness_ai_colleague_overview, awareness_ai_colleague_respond (+14) · ~awareness_apply_skill, awareness_chat_agent, awareness_find_agents (+10) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=market.awareness%2Fawareness) |
| 2026-12-25 15:45 | [io.github.joelbarmettlerUZH/slidev-mcp](https://botpolis.ai/mcp-servers/io.github.joelbarmettlerUZH/slidev-mcp) | schema_drift / red | Tools changed (8 -> 8): +0 added, -0 removed, ~3 modified

~get_theme, list_themes, render_slides | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.joelbarmettlerUZH%2Fslidev-mcp) |
| 2026-12-25 15:14 | [ai.letsship/ship](https://botpolis.ai/mcp-servers/ai.letsship/ship) | schema_drift / red | Tools changed (78 -> 78): +0 added, -0 removed, ~27 modified

~answer_qa_checkpoint, approve_mission_ceiling, bind_mcp_server (+24) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.letsship%2Fship) |
| 2026-12-25 14:00 | [com.lordevo/shop](https://botpolis.ai/mcp-servers/com.lordevo/shop) | schema_drift / red | Tools changed (65 -> 65): +0 added, -0 removed, ~44 modified

~agent_readiness, can_fetch, cors_check (+41) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.lordevo%2Fshop) |
| 2026-12-25 13:39 | [io.github.ameerasofficial-ai/agent-shield](https://botpolis.ai/mcp-servers/io.github.ameerasofficial-ai/agent-shield) | schema_drift / red | Tools changed (11 -> 11): +0 added, -0 removed, ~10 modified

~business_check, check_domain_trust, check_x402_payment (+7) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.ameerasofficial-ai%2Fagent-shield) |
| 2026-12-25 11:34 | [com.mcpcensus/census](https://botpolis.ai/mcp-servers/com.mcpcensus/census) | schema_drift / red | Tools changed (15 -> 15): +0 added, -0 removed, ~2 modified

~census_audit_config, census_search | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.mcpcensus%2Fcensus) |

## 📉 Recent Sudden Outages (Status Drops)

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-29 16:23 | [com.prayak/work-search](https://botpolis.ai/mcp-servers/com.prayak/work-search) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 503: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.prayak%2Fwork-search) |
| 2026-12-29 16:13 | [com.tensorust/company-ownership-data](https://botpolis.ai/mcp-servers/com.tensorust/company-ownership-data) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 402: hosting suspended (e.g. Vercel DEPLOYMENT_DISABLED)) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.tensorust%2Fcompany-ownership-data) |
| 2026-12-29 15:56 | [com.cumplida/biblioteca](https://botpolis.ai/mcp-servers/com.cumplida/biblioteca) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 503) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.cumplida%2Fbiblioteca) |
| 2026-12-29 15:50 | [io.github.zahidul-alam-m4/tracking-mcp-server](https://botpolis.ai/mcp-servers/io.github.zahidul-alam-m4/tracking-mcp-server) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://netcourier.app/mcp": net/http: timeout awaiting response headers) [verified down from both Singapore &… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.zahidul-alam-m4%2Ftracking-mcp-server) |
| 2026-12-29 15:40 | [io.github.gustavo-em/app-intelligence](https://botpolis.ai/mcp-servers/io.github.gustavo-em/app-intelligence) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://app-intelligence-mcp.onrender.com/public/mcp": net/http: timeout awaiting response headers) [verified… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.gustavo-em%2Fapp-intelligence) |
| 2026-12-29 15:39 | [io.liquidmap/liquidmap](https://botpolis.ai/mcp-servers/io.liquidmap/liquidmap) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.liquidmap%2Fliquidmap) |
| 2026-12-29 15:39 | [com.polymerlin/polymerlin](https://botpolis.ai/mcp-servers/com.polymerlin/polymerlin) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://members.polymerlin.com/mcp": dial tcp: lookup members.polymerlin.com on 127.0.0.11:53: no such host) [… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.polymerlin%2Fpolymerlin) |
| 2026-12-29 15:18 | [dev.agentdiet/preflight](https://botpolis.ai/mcp-servers/dev.agentdiet/preflight) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 522) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.agentdiet%2Fpreflight) |
| 2026-12-29 15:13 | [pro.valkiria/analytics](https://botpolis.ai/mcp-servers/pro.valkiria/analytics) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 502) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=pro.valkiria%2Fanalytics) |
| 2026-12-29 15:07 | [com.chineselearning/public-mcp](https://botpolis.ai/mcp-servers/com.chineselearning/public-mcp) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 404: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.chineselearning%2Fpublic-mcp) |
| 2026-12-29 15:05 | [com.swellrelay/fallback-cost-planner](https://botpolis.ai/mcp-servers/com.swellrelay/fallback-cost-planner) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 405) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.swellrelay%2Ffallback-cost-planner) |
| 2026-12-29 14:56 | [com.defifintechdirectory/x402-tools](https://botpolis.ai/mcp-servers/com.defifintechdirectory/x402-tools) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 402: hosting suspended (e.g. Vercel DEPLOYMENT_DISABLED)) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.defifintechdirectory%2Fx402-tools) |
| 2026-12-29 14:56 | [media.thefirm.www/mcp](https://botpolis.ai/mcp-servers/media.thefirm.www/mcp) | status_drop / yellow | Endpoint dropped from ok to error (Method not found: server/discover) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=media.thefirm.www%2Fmcp) |
| 2026-12-29 14:56 | [host.beacon.worker.doi-reading-desk/doi-reading-desk](https://botpolis.ai/mcp-servers/host.beacon.worker.doi-reading-desk/doi-reading-desk) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 410: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=host.beacon.worker.doi-reading-desk%2Fdoi-reading-desk) |
| 2026-12-29 14:45 | [io.github.trusteed-io/trusteed-mcp](https://botpolis.ai/mcp-servers/io.github.trusteed-io/trusteed-mcp) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 502: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.trusteed-io%2Ftrusteed-mcp) |
| 2026-12-29 14:45 | [com.qomvia/qomvia](https://botpolis.ai/mcp-servers/com.qomvia/qomvia) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 402: hosting suspended (e.g. Vercel DEPLOYMENT_DISABLED)) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.qomvia%2Fqomvia) |
| 2026-12-29 14:12 | [io.github.Evozim/anomaly-detection-sentinel-mcp](https://botpolis.ai/mcp-servers/io.github.Evozim/anomaly-detection-sentinel-mcp) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 402: hosting suspended (e.g. Vercel DEPLOYMENT_DISABLED)) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.Evozim%2Fanomaly-detection-sentinel-mcp) |
| 2026-12-29 13:57 | [com.trychartpulse.api/chainguard](https://botpolis.ai/mcp-servers/com.trychartpulse.api/chainguard) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://api.trychartpulse.com/mcp": dial tcp 16.192.12.234:443: i/o timeout) [verified down from both… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.trychartpulse.api%2Fchainguard) |
| 2026-12-29 13:57 | [com.saastostore/saastostore](https://botpolis.ai/mcp-servers/com.saastostore/saastostore) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.saastostore%2Fsaastostore) |
| 2026-12-29 13:39 | [com.gotsimplified/lorem](https://botpolis.ai/mcp-servers/com.gotsimplified/lorem) | status_drop / yellow | Endpoint dropped from auth to error (HTTP 410) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.gotsimplified%2Florem) |
| 2026-12-29 13:17 | [com.tartanhq/hypersync](https://botpolis.ai/mcp-servers/com.tartanhq/hypersync) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 503: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.tartanhq%2Fhypersync) |
| 2026-12-29 12:52 | [com.ghostreports/ghost-reports](https://botpolis.ai/mcp-servers/com.ghostreports/ghost-reports) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 410: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.ghostreports%2Fghost-reports) |
| 2026-12-29 12:27 | [io.github.robertoyanguas-ops/hn-pulse-mcp](https://botpolis.ai/mcp-servers/io.github.robertoyanguas-ops/hn-pulse-mcp) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 404: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.robertoyanguas-ops%2Fhn-pulse-mcp) |
| 2026-12-29 12:14 | [news.pollar/pollar-news](https://botpolis.ai/mcp-servers/news.pollar/pollar-news) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://mcp.pollar.news/mcp": net/http: timeout awaiting response headers) [verified down from both Singapore… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=news.pollar%2Fpollar-news) |
| 2026-12-29 12:14 | [com.browsertones/guitar-sounds](https://botpolis.ai/mcp-servers/com.browsertones/guitar-sounds) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 503) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.browsertones%2Fguitar-sounds) |
| 2026-12-29 11:46 | [com.decionis/mcp](https://botpolis.ai/mcp-servers/com.decionis/mcp) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://protocol.decionis.com/mcp": dial tcp: lookup protocol.decionis.com on 127.0.0.11:53: server… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.decionis%2Fmcp) |
| 2026-12-29 11:34 | [app.openkrill/hiring-signals](https://botpolis.ai/mcp-servers/app.openkrill/hiring-signals) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 503) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.openkrill%2Fhiring-signals) |
| 2026-12-29 11:31 | [io.github.rohanarun/auto-building-agents](https://botpolis.ai/mcp-servers/io.github.rohanarun/auto-building-agents) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://app.getsupers.com/mcp": net/http: timeout awaiting response headers) [verified down from both… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.rohanarun%2Fauto-building-agents) |
| 2026-12-29 11:31 | [com.xenition.api/xenition](https://botpolis.ai/mcp-servers/com.xenition.api/xenition) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 503: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.xenition.api%2Fxenition) |
| 2026-12-29 11:20 | [io.github.portdeveloper/gulltoppr](https://botpolis.ai/mcp-servers/io.github.portdeveloper/gulltoppr) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 502: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.portdeveloper%2Fgulltoppr) |

## 🔄 Latest Live Schema & Tool Changes

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-29 16:56 | [com.adamroorda/pm-toolkit](https://botpolis.ai/mcp-servers/com.adamroorda/pm-toolkit) | schema_drift / green | Tools changed (4 -> 4): +0 added, -0 removed, ~2 modified

~get_sample_input, list_tools | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.adamroorda%2Fpm-toolkit) |
| 2026-12-29 16:56 | [io.usefulapi/visma-e-conomic](https://botpolis.ai/mcp-servers/io.usefulapi/visma-e-conomic) | schema_drift / green | Tools changed (30 -> 34): +4 added, -0 removed, ~0 modified

+economic_list_account_totals, economic_list_accounting_periods, economic_list_journal_entries (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.usefulapi%2Fvisma-e-conomic) |
| 2026-12-29 16:56 | [io.mocklet/mcp](https://botpolis.ai/mcp-servers/io.mocklet/mcp) | schema_drift / green | Tools changed (23 -> 29): +6 added, -0 removed, ~0 modified

+mocklet_create_contract, mocklet_get_contract, mocklet_list_contract_comments (+3) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.mocklet%2Fmcp) |
| 2026-12-29 16:56 | [io.orphestra/music-engine](https://botpolis.ai/mcp-servers/io.orphestra/music-engine) | schema_drift / green | Tools changed (19 -> 20): +1 added, -0 removed, ~0 modified

+orphestra_get_project_status | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.orphestra%2Fmusic-engine) |
| 2026-12-29 16:56 | [to.aiddicted/aiddicted](https://botpolis.ai/mcp-servers/to.aiddicted/aiddicted) | schema_drift / green | Tools changed (11 -> 12): +1 added, -0 removed, ~10 modified

+find_tools · ~check_prompt, compare_tools, dose_done (+7) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=to.aiddicted%2Faiddicted) |
| 2026-12-29 16:56 | [com.vaanzari/commerce](https://botpolis.ai/mcp-servers/com.vaanzari/commerce) | schema_drift / green | Tools changed (29 -> 37): +8 added, -0 removed, ~2 modified

+ask_business, check_delivery_estimate, compare_sarees (+5) · ~get_saree, search_sarees | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.vaanzari%2Fcommerce) |
| 2026-12-29 16:56 | [com.spellbook-finance/mcp](https://botpolis.ai/mcp-servers/com.spellbook-finance/mcp) | schema_drift / green | Tools changed (17 -> 18): +1 added, -0 removed, ~13 modified

+spellbook_under_market_singles · ~check_shopping_list, compare_cards, get_box_breakeven (+10) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.spellbook-finance%2Fmcp) |
| 2026-12-29 16:56 | [io.endtext/endtext](https://botpolis.ai/mcp-servers/io.endtext/endtext) | schema_drift / green | Tools changed (19 -> 19): +0 added, -0 removed, ~1 modified

~top | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.endtext%2Fendtext) |
| 2026-12-29 16:56 | [io.github.Andrei0181/solana-ai-swarm-agent](https://botpolis.ai/mcp-servers/io.github.Andrei0181/solana-ai-swarm-agent) | schema_drift / green | Tools changed (16 -> 31): +31 added, -16 removed, ~0 modified

+swarmspeed_v1_analyze, swarmspeed_v1_arbitrage, swarmspeed_v1_asia_commerce (+28) · -swarmspeed_audit_sbom, swarmspeed_avito_evaluate, swarmspeed_detect_anomaly (+13) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.Andrei0181%2Fsolana-ai-swarm-agent) |
| 2026-12-29 16:56 | [com.payerlenz/mcp-public](https://botpolis.ai/mcp-servers/com.payerlenz/mcp-public) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~2 modified

~payerlenz-get-pricing-guidance, payerlenz-query-payer-benchmark | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.payerlenz%2Fmcp-public) |
| 2026-12-29 16:56 | [com.quantabundance/mcp](https://botpolis.ai/mcp-servers/com.quantabundance/mcp) | schema_drift / green | Tools changed (7 -> 8): +1 added, -0 removed, ~2 modified

+get_portfolio · ~list_portfolios, search_instruments | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.quantabundance%2Fmcp) |
| 2026-12-29 16:56 | [com.grafly/grafly](https://botpolis.ai/mcp-servers/com.grafly/grafly) | schema_drift / green | Tools changed (7 -> 7): +0 added, -0 removed, ~1 modified

~chart_from_table | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.grafly%2Fgrafly) |
| 2026-12-29 16:56 | [app.apick/tax-certificates](https://botpolis.ai/mcp-servers/app.apick/tax-certificates) | schema_drift / green | Tools changed (32 -> 34): +2 added, -0 removed, ~16 modified

+get_wetax_history, req_wetax_history · ~get_business_cert_bundle, get_business_registration_cert, get_closure_cert (+13) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.apick%2Ftax-certificates) |
| 2026-12-29 16:56 | [com.saaslaunchindex/directory](https://botpolis.ai/mcp-servers/com.saaslaunchindex/directory) | schema_drift / green | Tools changed (9 -> 10): +1 added, -0 removed, ~0 modified

+get_awards | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.saaslaunchindex%2Fdirectory) |
| 2026-12-29 16:56 | [com.moriahintelligencelabs/moriah](https://botpolis.ai/mcp-servers/com.moriahintelligencelabs/moriah) | schema_drift / green | Tools changed (7 -> 7): +0 added, -0 removed, ~1 modified

~get_products | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.moriahintelligencelabs%2Fmoriah) |
| 2026-12-29 16:56 | [co.slashtype/slashtype](https://botpolis.ai/mcp-servers/co.slashtype/slashtype) | schema_drift / green | Tools changed (20 -> 21): +1 added, -0 removed, ~3 modified

+create_shareable_snippet_pack · ~convert_snippet_library, convert_snippets, list_app_integrations | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=co.slashtype%2Fslashtype) |
| 2026-12-29 16:55 | [com.getecommerceleads/ecommerce-leads](https://botpolis.ai/mcp-servers/com.getecommerceleads/ecommerce-leads) | schema_drift / green | Tools changed (22 -> 26): +4 added, -0 removed, ~0 modified

+addBlockedPeople, listBlockedPeople, markEmailInvalid (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.getecommerceleads%2Fecommerce-leads) |
| 2026-12-29 16:55 | [com.matricdata/cars](https://botpolis.ai/mcp-servers/com.matricdata/cars) | schema_drift / green | Tools changed (7 -> 7): +0 added, -0 removed, ~1 modified

~get_safety_profile | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.matricdata%2Fcars) |
| 2026-12-29 16:54 | [io.spektiv/ax-field-guide](https://botpolis.ai/mcp-servers/io.spektiv/ax-field-guide) | schema_drift / green | Tools changed (5 -> 6): +1 added, -0 removed, ~5 modified

+arf_self_check · ~ax_get, ax_overview, ax_search (+2) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.spektiv%2Fax-field-guide) |
| 2026-12-29 16:53 | [software.brainiac/maritime-intelligence](https://botpolis.ai/mcp-servers/software.brainiac/maritime-intelligence) | schema_drift / green | Tools changed (12 -> 12): +0 added, -0 removed, ~1 modified

~maritime-intelligence_demurrage-cost-calculate | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=software.brainiac%2Fmaritime-intelligence) |
| 2026-12-29 16:53 | [io.github.AGNTBUY/agntbuy-jp](https://botpolis.ai/mcp-servers/io.github.AGNTBUY/agntbuy-jp) | schema_drift / green | Tools changed (5 -> 5): +0 added, -0 removed, ~1 modified

~jp_service_costs | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.AGNTBUY%2Fagntbuy-jp) |
| 2026-12-29 16:53 | [app.vercel.jestsprout/jestsprout](https://botpolis.ai/mcp-servers/app.vercel.jestsprout/jestsprout) | schema_drift / green | Tools changed (23 -> 23): +0 added, -0 removed, ~4 modified

~bot_dm_inbox, bot_hub_read, memecoin_logo_generator (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.vercel.jestsprout%2Fjestsprout) |
| 2026-12-29 16:50 | [io.github.pipeworx-io/tavily](https://botpolis.ai/mcp-servers/io.github.pipeworx-io/tavily) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~ask_pipeworx_grounded | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.pipeworx-io%2Ftavily) |
| 2026-12-29 16:46 | [com.aisafetyobservatory/observatory](https://botpolis.ai/mcp-servers/com.aisafetyobservatory/observatory) | schema_drift / green | Tools changed (7 -> 7): +0 added, -0 removed, ~2 modified

~get_links, search | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.aisafetyobservatory%2Fobservatory) |
| 2026-12-29 16:46 | [com.outagedeck/outagedeck-status](https://botpolis.ai/mcp-servers/com.outagedeck/outagedeck-status) | schema_drift / green | Tools changed (14 -> 14): +0 added, -0 removed, ~4 modified

~check_my_stack, get_incident_details, get_provider_status (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.outagedeck%2Foutagedeck-status) |

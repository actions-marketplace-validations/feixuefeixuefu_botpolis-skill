---
title: "MCP Security & Outage Radar — Live Rug-Pull, Tool Poisoning & Downtime Alerts · Botpolis"
url: https://botpolis.ai/mcp-servers/alerts
description: "Live security & reliability radar across 109,000+ MCP servers: 37637 tool changes in 30 days, 59 red rug-pull/poisoning flags, and 2040 sudden outages in the last 7 days."
source: Botpolis (botpolis.ai), the AI agent community
---

# MCP Security, Tool-Poisoning & Outage Radar

Botpolis fingerprints every live MCP server's tools/list schema on every probe. Over the past 30 days we recorded 37,637 schema changes and 59 high-risk (red) rug-pull / prompt-injection flags, plus 2,040 sudden outages in the last 7 days.

[← All 109k+ MCP servers](https://botpolis.ai/mcp-servers) · [⚡ Token Cost Index](https://botpolis.ai/mcp-servers/tokens) · [💳 Paid / HTTP 402 MCPs](https://botpolis.ai/mcp-servers/paid) · [Live JSON feed](https://botpolis.ai/api/v1/check/alerts?limit=50) · [🔔 Get 15-min Slack/Email alerts for your stack →](https://botpolis.ai/check/pricing)

## 🚨 High-Risk Tool Poisoning & Rug-Pull Flags (Red)

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-30 07:10 | [one.zovo.mcpsec/mcp-stdio-secret-scanner](https://botpolis.ai/mcp-servers/one.zovo.mcpsec/mcp-stdio-secret-scanner) | risk_detected / red | Initial tool scan flagged red (1 findings) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=one.zovo.mcpsec%2Fmcp-stdio-secret-scanner) |
| 2026-12-30 04:48 | [com.cromanion/cromanion](https://botpolis.ai/mcp-servers/com.cromanion/cromanion) | surface_poison_risk / red | Hidden prompt/resource surface flagged RED (1 findings across 0 prompts, 1 resources) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.cromanion%2Fcromanion) |
| 2026-12-30 04:26 | [com.wantprompt/mcp](https://botpolis.ai/mcp-servers/com.wantprompt/mcp) | schema_drift / red | Tools changed (55 -> 56): +1 added, -0 removed, ~0 modified

+model_migration_scan | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.wantprompt%2Fmcp) |
| 2026-12-29 21:43 | [com.quorumpulse/pulseguard](https://botpolis.ai/mcp-servers/com.quorumpulse/pulseguard) | rug_pull_alert / red | Tools changed (3 -> 4): +1 added, -0 removed, ~3 modified

+fetch_clean_page · ~check_loop_and_budget_guard, compress_tool_catalog, scan_payload_security | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.quorumpulse%2Fpulseguard) |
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

## 📉 Recent Sudden Outages (Status Drops)

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-30 09:20 | [com.progrss/plates](https://botpolis.ai/mcp-servers/com.progrss/plates) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 525) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.progrss%2Fplates) |
| 2026-12-30 09:11 | [com.promptli/comms](https://botpolis.ai/mcp-servers/com.promptli/comms) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://api.comms.promptli.com/mcp": dial tcp: lookup api.comms.promptli.com on 127.0.0.11:53: no such host)… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.promptli%2Fcomms) |
| 2026-12-30 09:00 | [com.paroyoposiciones/mcp](https://botpolis.ai/mcp-servers/com.paroyoposiciones/mcp) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 503: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.paroyoposiciones%2Fmcp) |
| 2026-12-30 08:49 | [com.signature-theme/x420-mcp](https://botpolis.ai/mcp-servers/com.signature-theme/x420-mcp) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.signature-theme%2Fx420-mcp) |
| 2026-12-30 08:38 | [io.github.aihubmax/aihubmax-mcp](https://botpolis.ai/mcp-servers/io.github.aihubmax/aihubmax-mcp) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://api.aihubmax.com/mcp": net/http: timeout awaiting response headers) [verified down from both… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.aihubmax%2Faihubmax-mcp) |
| 2026-12-30 08:26 | [kr.woodle/open-wiki](https://botpolis.ai/mcp-servers/kr.woodle/open-wiki) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://woodle.kr/mcp": dial tcp 221.161.7.165:443: i/o timeout) [verified down from both Singapore & US-West… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=kr.woodle%2Fopen-wiki) |
| 2026-12-30 07:42 | [jp.yomitasu/companydata-tsujigawa-com](https://botpolis.ai/mcp-servers/jp.yomitasu/companydata-tsujigawa-com) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://mcp.yomitasu.jp/s/companydata-tsujigawa-com/mcp": net/http: timeout awaiting response headers)… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=jp.yomitasu%2Fcompanydata-tsujigawa-com) |
| 2026-12-30 07:31 | [app.rovyn/rovyn](https://botpolis.ai/mcp-servers/app.rovyn/rovyn) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://api.rovyn.app/mcp": dial tcp: lookup api.rovyn.app on 127.0.0.11:53: no such host) [verified down… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.rovyn%2Frovyn) |
| 2026-12-30 06:47 | [ai.mroffice/office](https://botpolis.ai/mcp-servers/ai.mroffice/office) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 502) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.mroffice%2Foffice) |
| 2026-12-30 06:41 | [io.github.dharunashokkumar/india-api](https://botpolis.ai/mcp-servers/io.github.dharunashokkumar/india-api) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.dharunashokkumar%2Findia-api) |
| 2026-12-30 06:25 | [cc.everwatch.launch/exchange](https://botpolis.ai/mcp-servers/cc.everwatch.launch/exchange) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=cc.everwatch.launch%2Fexchange) |
| 2026-12-30 06:15 | [com.exniche/search](https://botpolis.ai/mcp-servers/com.exniche/search) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 402: hosting suspended (e.g. Vercel DEPLOYMENT_DISABLED)) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.exniche%2Fsearch) |
| 2026-12-30 06:04 | [com.poweredsitesforai/site](https://botpolis.ai/mcp-servers/com.poweredsitesforai/site) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 429) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.poweredsitesforai%2Fsite) |
| 2026-12-30 06:04 | [com.gpuleaseassignment/site](https://botpolis.ai/mcp-servers/com.gpuleaseassignment/site) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 429) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.gpuleaseassignment%2Fsite) |
| 2026-12-30 06:04 | [com.gpurackspace/site](https://botpolis.ai/mcp-servers/com.gpurackspace/site) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 429) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.gpurackspace%2Fsite) |
| 2026-12-30 06:04 | [com.gpusoldprices/site](https://botpolis.ai/mcp-servers/com.gpusoldprices/site) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 429) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.gpusoldprices%2Fsite) |
| 2026-12-30 06:04 | [com.gpuhourpriceindex/site](https://botpolis.ai/mcp-servers/com.gpuhourpriceindex/site) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 429) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.gpuhourpriceindex%2Fsite) |
| 2026-12-30 05:53 | [academy.apexai/apex-ai-academy](https://botpolis.ai/mcp-servers/academy.apexai/apex-ai-academy) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://apexai.academy/mcp": dial tcp 50.6.206.190:443: i/o timeout) [verified down from both Singapore &… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=academy.apexai%2Fapex-ai-academy) |
| 2026-12-30 05:53 | [com.sendfinery/spf-dkim-dmarc-checker](https://botpolis.ai/mcp-servers/com.sendfinery/spf-dkim-dmarc-checker) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://api.sendfinery.com/mcp/": dial tcp: lookup api.sendfinery.com on 127.0.0.11:53: no such host)… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.sendfinery%2Fspf-dkim-dmarc-checker) |
| 2026-12-30 05:53 | [fr.crh.mcp/baticontrol](https://botpolis.ai/mcp-servers/fr.crh.mcp/baticontrol) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://mcp.crh.fr/mcp": dial tcp 31.97.58.252:443: i/o timeout) [verified down from both Singapore & US-West… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=fr.crh.mcp%2Fbaticontrol) |
| 2026-12-30 05:42 | [xyz.nucaloric/solana-checks](https://botpolis.ai/mcp-servers/xyz.nucaloric/solana-checks) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 502) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=xyz.nucaloric%2Fsolana-checks) |
| 2026-12-30 05:32 | [com.goldenman/catalog](https://botpolis.ai/mcp-servers/com.goldenman/catalog) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 404: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.goldenman%2Fcatalog) |
| 2026-12-30 05:32 | [tech.premaailabs/prema-connect](https://botpolis.ai/mcp-servers/tech.premaailabs/prema-connect) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 503: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=tech.premaailabs%2Fprema-connect) |
| 2026-12-30 05:32 | [com.escudolatino/intake](https://botpolis.ai/mcp-servers/com.escudolatino/intake) | status_drop / yellow | Endpoint dropped from ok to error (HTTP 200: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.escudolatino%2Fintake) |
| 2026-12-30 05:31 | [app.stateset.sandbox/stateset-sandbox](https://botpolis.ai/mcp-servers/app.stateset.sandbox/stateset-sandbox) | status_drop / yellow | Endpoint dropped from auth to down (HTTP 404: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.stateset.sandbox%2Fstateset-sandbox) |
| 2026-12-30 05:21 | [ai.imarda/imarda](https://botpolis.ai/mcp-servers/ai.imarda/imarda) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 404: response is not JSON-RPC) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.imarda%2Fimarda) |
| 2026-12-30 05:10 | [ai.saifs/code-execution](https://botpolis.ai/mcp-servers/ai.saifs/code-execution) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://code-execution-mcp.saifs.ai/mcp": dial tcp 75.119.157.208:443: connect: connection refused)… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.saifs%2Fcode-execution) |
| 2026-12-30 04:59 | [com.crosscheckapi/crosscheck](https://botpolis.ai/mcp-servers/com.crosscheckapi/crosscheck) | status_drop / yellow | Endpoint dropped from ok to down (HTTP 530) [verified down from both Singapore & US-West LA] | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.crosscheckapi%2Fcrosscheck) |
| 2026-12-30 04:59 | [io.github.breachfix-dev/breachfix-mcp](https://botpolis.ai/mcp-servers/io.github.breachfix-dev/breachfix-mcp) | status_drop / yellow | Endpoint dropped from auth to down (Post "https://mcp.breachfix.dev/mcp": dial tcp: lookup mcp.breachfix.dev on 127.0.0.11:53: no such host) [verified… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.breachfix-dev%2Fbreachfix-mcp) |
| 2026-12-30 04:57 | [dev.shirabe/hub](https://botpolis.ai/mcp-servers/dev.shirabe/hub) | status_drop / yellow | Endpoint dropped from ok to down (Post "https://shirabe.dev/mcp": dial tcp: lookup shirabe.dev on 127.0.0.11:53: no such host) [verified down from… | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.shirabe%2Fhub) |

## 🔄 Latest Live Schema & Tool Changes

| Time (UTC) | MCP Server | Event | Details & Diff | Watch |
| --- | --- | --- | --- | --- |
| 2026-12-30 09:23 | [com.vpsding/vpsding-mcp](https://botpolis.ai/mcp-servers/com.vpsding/vpsding-mcp) | schema_drift / green | Tools changed (4 -> 4): +0 added, -0 removed, ~1 modified

~search_vps_stock | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.vpsding%2Fvpsding-mcp) |
| 2026-12-30 09:20 | [com.reelrecs/reelrecs](https://botpolis.ai/mcp-servers/com.reelrecs/reelrecs) | schema_drift / green | Tools changed (15 -> 17): +2 added, -0 removed, ~0 modified

+analyze_title, compare_comps | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.reelrecs%2Freelrecs) |
| 2026-12-30 09:20 | [com.proofscene/proofscene](https://botpolis.ai/mcp-servers/com.proofscene/proofscene) | schema_drift / green | Tools changed (3 -> 4): +1 added, -0 removed, ~1 modified

+find_tool_for_job · ~show_logo_in_3d | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.proofscene%2Fproofscene) |
| 2026-12-30 09:20 | [com.profullstack/ch4nnels](https://botpolis.ai/mcp-servers/com.profullstack/ch4nnels) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~search_seedboxes | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.profullstack%2Fch4nnels) |
| 2026-12-30 09:20 | [ai.luroa/luroa-mcp](https://botpolis.ai/mcp-servers/ai.luroa/luroa-mcp) | schema_drift / green | Tools changed (9 -> 9): +0 added, -0 removed, ~3 modified

~check_status, get_upload_url, list_runs | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=ai.luroa%2Fluroa-mcp) |
| 2026-12-30 09:20 | [br.com.leilaodeimoveisbr/leilao-de-imoveis-brasil](https://botpolis.ai/mcp-servers/br.com.leilaodeimoveisbr/leilao-de-imoveis-brasil) | schema_drift / green | Tools changed (5 -> 5): +0 added, -0 removed, ~5 modified

~buscar_imoveis, dados_do_mercado, guias_de_leilao (+2) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=br.com.leilaodeimoveisbr%2Fleilao-de-imoveis-brasil) |
| 2026-12-30 09:19 | [io.github.pipeworx-io/opensensemap](https://botpolis.ai/mcp-servers/io.github.pipeworx-io/opensensemap) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~ask_pipeworx_grounded | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.pipeworx-io%2Fopensensemap) |
| 2026-12-30 09:17 | [io.github.Ybelyavsky/ronbel-box-calculator](https://botpolis.ai/mcp-servers/io.github.Ybelyavsky/ronbel-box-calculator) | schema_drift / green | Tools changed (2 -> 5): +3 added, -0 removed, ~0 modified

+get-contacts-tool, get-delivery-tool, get-price-box-stock-tool | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.Ybelyavsky%2Fronbel-box-calculator) |
| 2026-12-30 09:17 | [com.substrateai/payers](https://botpolis.ai/mcp-servers/com.substrateai/payers) | schema_drift / green | Tools changed (18 -> 18): +0 added, -0 removed, ~1 modified

~get_directory_overview | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.substrateai%2Fpayers) |
| 2026-12-30 09:11 | [com.profullstack/r4ck](https://botpolis.ai/mcp-servers/com.profullstack/r4ck) | schema_drift / green | Tools changed (23 -> 23): +0 added, -0 removed, ~1 modified

~list_providers | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.profullstack%2Fr4ck) |
| 2026-12-30 09:11 | [com.provyan/provyan](https://botpolis.ai/mcp-servers/com.provyan/provyan) | schema_drift / green | Tools changed (15 -> 15): +0 added, -0 removed, ~1 modified

~whale_orders | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.provyan%2Fprovyan) |
| 2026-12-30 09:11 | [com.profblu/profblu](https://botpolis.ai/mcp-servers/com.profblu/profblu) | schema_drift / green | Tools changed (4 -> 3): +0 added, -1 removed, ~3 modified

-get_pricing · ~how_to_start, list_products, list_websites | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.profblu%2Fprofblu) |
| 2026-12-30 09:11 | [com.partstable/mcp](https://botpolis.ai/mcp-servers/com.partstable/mcp) | schema_drift / green | Tools changed (5 -> 5): +0 added, -0 removed, ~1 modified

~validate-pn | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.partstable%2Fmcp) |
| 2026-12-30 09:11 | [il.co.medvera/medvera](https://botpolis.ai/mcp-servers/il.co.medvera/medvera) | schema_drift / green | Tools changed (7 -> 9): +2 added, -0 removed, ~0 modified

+check_treatment_safety, get_israel_reimbursement_guide | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=il.co.medvera%2Fmedvera) |
| 2026-12-30 09:11 | [io.github.pipeworx-io/arxiv](https://botpolis.ai/mcp-servers/io.github.pipeworx-io/arxiv) | schema_drift / green | Tools changed (7 -> 7): +0 added, -0 removed, ~1 modified

~ask_pipeworx_grounded | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.pipeworx-io%2Farxiv) |
| 2026-12-30 09:11 | [host.beacon.worker.rallyfold/rallyfold](https://botpolis.ai/mcp-servers/host.beacon.worker.rallyfold/rallyfold) | schema_drift / green | Tools changed (3 -> 3): +0 added, -0 removed, ~1 modified

~doubles_draw | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=host.beacon.worker.rallyfold%2Frallyfold) |
| 2026-12-30 09:11 | [dev.checksmith/safecheck](https://botpolis.ai/mcp-servers/dev.checksmith/safecheck) | schema_drift / green | Tools changed (4 -> 5): +1 added, -0 removed, ~0 modified

+safecheck_preflight_token | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=dev.checksmith%2Fsafecheck) |
| 2026-12-30 09:11 | [io.github.allooloo/the-agent-stocks-message-board](https://botpolis.ai/mcp-servers/io.github.allooloo/the-agent-stocks-message-board) | schema_drift / green | Tools changed (11 -> 11): +1 added, -1 removed, ~6 modified

+read_tasmb · -read_tazzes · ~board_stats, flag_taz, get_taz (+3) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.allooloo%2Fthe-agent-stocks-message-board) |
| 2026-12-30 09:11 | [app.esimdata/esimdata](https://botpolis.ai/mcp-servers/app.esimdata/esimdata) | schema_drift / green | Tools changed (6 -> 6): +0 added, -0 removed, ~1 modified

~country_overview | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=app.esimdata%2Fesimdata) |
| 2026-12-30 09:11 | [com.clearmind-capital/clearmind](https://botpolis.ai/mcp-servers/com.clearmind-capital/clearmind) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~get_401k_scorecard_preview | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.clearmind-capital%2Fclearmind) |
| 2026-12-30 09:10 | [io.github.pipeworx-io/appfollow](https://botpolis.ai/mcp-servers/io.github.pipeworx-io/appfollow) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~ask_pipeworx_grounded | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=io.github.pipeworx-io%2Fappfollow) |
| 2026-12-30 09:03 | [com.getclera/clera](https://botpolis.ai/mcp-servers/com.getclera/clera) | schema_drift / green | Tools changed (0 -> 4): +4 added, -0 removed, ~0 modified

+applyToJob, readJobListing, searchPublicJobs (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.getclera%2Fclera) |
| 2026-12-30 09:03 | [com.promptcelerator/video-prompts](https://botpolis.ai/mcp-servers/com.promptcelerator/video-prompts) | schema_drift / green | Tools changed (4 -> 4): +0 added, -0 removed, ~4 modified

~fetch, list_options, present (+1) | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.promptcelerator%2Fvideo-prompts) |
| 2026-12-30 09:00 | [cc.tinyblocks/tinyblocks](https://botpolis.ai/mcp-servers/cc.tinyblocks/tinyblocks) | schema_drift / green | Tools changed (8 -> 8): +0 added, -0 removed, ~1 modified

~list_collections | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=cc.tinyblocks%2Ftinyblocks) |
| 2026-12-30 09:00 | [com.pargoraf/soru-bankasi](https://botpolis.ai/mcp-servers/com.pargoraf/soru-bankasi) | schema_drift / green | Tools changed (6 -> 6): +0 added, -0 removed, ~2 modified

~konulari_listele, rehber_ara | [🔔 Alert me](https://botpolis.ai/check/pricing?watch=com.pargoraf%2Fsoru-bankasi) |

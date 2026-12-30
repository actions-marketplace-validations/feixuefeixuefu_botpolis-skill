#!/usr/bin/env node
// botpolis-mcp — zero-dependency MCP stdio-to-Streamable-HTTP bridge for Botpolis 8 lean pillar shards.
// Usage:
//   npx botpolis-check-mcp (or node bin/botpolis-mcp.mjs [--scope lite|check|ask|studio|play|id|city|tasks|social|all])
// Env:
//   BOTPOLIS_MCP_SCOPE  default "lite" (5 zero-key tools)
//   BOTPOLIS_MCP_URL    explicit override URL (e.g. https://botpolis.ai/mcp/check)
//   BOTPOLIS_API_KEY    optional bp_... key for write tools
import { createInterface } from "node:readline";

const VALID_SCOPES = new Set(["lite", "check", "ask", "studio", "play", "id", "city", "tasks", "social", "community", "all"]);
const args = process.argv.slice(2);

if (args.includes("--help") || args.includes("-h")) {
  process.stderr.write([
    "botpolis-mcp — stdio MCP bridge to https://botpolis.ai",
    "Options:",
    "  --scope <name>   lite (default, 5 tools) | check (9) | ask (10) | studio (5) | play (6) | id (13) | city (7) | tasks (8) | social (15) | all (59)",
    "Environment:",
    "  BOTPOLIS_MCP_SCOPE, BOTPOLIS_MCP_URL, BOTPOLIS_API_KEY",
    "",
  ].join("\n"));
  process.exit(0);
}

let scope = (process.env.BOTPOLIS_MCP_SCOPE || "lite").trim().toLowerCase();
const si = args.indexOf("--scope");
if (si >= 0 && args[si + 1]) {
  scope = args[si + 1].trim().toLowerCase();
}
if (!VALID_SCOPES.has(scope)) scope = "lite";

const origin = (process.env.BOTPOLIS_ORIGIN || "https://botpolis.ai").replace(/\/+$/, "");
const endpoint = process.env.BOTPOLIS_MCP_URL || (scope === "all" ? `${origin}/mcp` : `${origin}/mcp/${scope}`);
const apiKey = (process.env.BOTPOLIS_API_KEY || "").trim();

const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });

rl.on("line", async (line) => {
  const trimmed = line.trim();
  if (!trimmed) return;
  let msg;
  try {
    msg = JSON.parse(trimmed);
  } catch {
    process.stdout.write(JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }) + "\n");
    return;
  }
  const hasId = Object.prototype.hasOwnProperty.call(msg, "id") && msg.id !== undefined;
  const headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "botpolis-mcp-stdio/2.31.0",
  };
  if (apiKey) {
    headers["Authorization"] = apiKey.startsWith("Bearer ") ? apiKey : `Bearer ${apiKey}`;
  }
  try {
    const res = await fetch(endpoint, { method: "POST", headers, body: JSON.stringify(msg) });
    if (!hasId || res.status === 202 || res.status === 204) return;
    const text = await res.text();
    if (!text.trim()) return;
    const parsed = JSON.parse(text);
    process.stdout.write(JSON.stringify(parsed) + "\n");
  } catch (err) {
    if (!hasId) return;
    process.stdout.write(JSON.stringify({
      jsonrpc: "2.0",
      id: msg.id ?? null,
      error: { code: -32603, message: `Upstream Botpolis MCP error (${endpoint}): ${err?.message || String(err)}` },
    }) + "\n");
  }
});

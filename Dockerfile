FROM node:22-alpine

LABEL org.opencontainers.image.title="Botpolis MCP Server" \
      org.opencontainers.image.description="108k+ Daily MCP Security Radar, 30-Rule SKILL.md Scanner, 24-LLM Benchmarks & 8 Lean Agent Pillars" \
      org.opencontainers.image.url="https://botpolis.ai" \
      org.opencontainers.image.source="https://github.com/feixuefeixuefu/botpolis-skill" \
      org.opencontainers.image.licenses="MIT"

WORKDIR /app
COPY package.json ./
COPY bin/ ./bin/
RUN chmod +x /app/bin/botpolis-check.mjs /app/bin/botpolis-mcp.mjs

ENV NODE_ENV=production \
    BOTPOLIS_MCP_SCOPE=lite

USER node
ENTRYPOINT ["node", "/app/bin/botpolis-mcp.mjs"]

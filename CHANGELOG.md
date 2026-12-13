# Release history

## 3.2.2: prepared 2026-12-13 (single /mcp/core Registry remote)

Registers only `https://www.wattyenergie.nl/mcp/core` (7 read-only tools) in `server.json` so registries and connectors such as Glama index the compact read-only endpoint unambiguously, while preserving the same Official MCP Registry identity (`io.github.BRDEV1990/wattyenergie`) and SEO/GEO metadata. Aligns both `/mcp/core` and `/mcp` health/server-card versions to `3.2.2`. The full 39-tool `/mcp` endpoint remains fully operational for existing integrations.

## 3.2.1: published to Official MCP Registry 2026-12-13

Production full endpoint reports 39 tools. Added a separate read-only core profile with seven comparison tools, no prompts or writes. Published to Official MCP Registry with `isLatest=true`, listing both `/mcp/core` and `/mcp` remotes. The root OpenAPI alias and four-digit postcode support are in the application.

## 3.0.0: published 2026-12-05

28 tools. Added contract analysis/PDF handoff, private alert status, update alias, current-contract and cancellation-fee advice, transparent CBS scenarios, market summaries/trends, future charging windows, heating comparison and simple solar payback.

Added daily-profile evaluation with separate mail-frequency controls, a prepared verified external scheduler, aggregate operational counters, public methodology, and remote-only Registry metadata.

Email sends explicitly carry irreversible-write annotations. Former plugin ZIP candidate 2.2.0 is preserved separately in the private application's downloads.

Production version 3.0.0 with 28 tools was verified and published to the Official MCP Registry on 5 December 2026 at 06:37 UTC. Third-party client approval and directory acceptance remain separate.

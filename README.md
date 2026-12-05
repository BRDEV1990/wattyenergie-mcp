# WattyEnergie remote MCP

Public integration material only, at https://github.com/BRDEV1990/wattyenergie-mcp . The private application, customer data, tariff snapshots and private Git history are not included.

## Release status

On 5 December 2026 the public endpoint was independently verified as version 3.0.0 with 28 tools. Version 3.0.0 is active in the [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.BRDEV1990%2Fwattyenergie/versions/3.0.0), published at 06:37 UTC. The previous 2.0.0 release remains in the Registry history. `registry/live-server.json` and `registry/live-tools.json` are snapshots verified against production health and the remote `tools/list`. Glama now independently lists all 28 tools (B, 3.4/5 when checked). Registry publication is not ChatGPT Directory approval or acceptance by other directories.

**Prepared update, not yet live:** `server.json` and `generated/tools.json` describe 3.0.1 with bilingual selection guidance, explicit alias boundaries and stronger schemas for existing-contract and email aliases. Until the website is republished, use `registry/live-tools.json` for the verified 3.0.0 definitions. Never publish a Registry version ahead of its matching live endpoint. Plugin ZIP, hosted MCP, REST schema and the separate five-tool stdio package have independent version numbers.

- Endpoint: https://www.wattyenergie.nl/mcp
- Protocol: Streamable HTTP, remote-only, stateless, no npm install.
- Website: https://www.wattyenergie.nl/
- API schema: https://www.wattyenergie.nl/api/public/openapi.json
- Market dashboard: https://www.wattyenergie.nl/energieprijzen-verwachting/
- Privacy: https://www.wattyenergie.nl/privacy/#ai-assistenten
- Terms: https://www.wattyenergie.nl/algemene-voorwaarden/

## Capabilities and limitations

The live 3.0.0 release has 28 tools to compare Dutch household contracts using the website engine, analyse shared contract text, provide a safe PDF-upload handoff, calculate solar/heating/battery scenarios, plan EV charging with published hours, and request mailbox-confirmed savings alerts. A tool never signs an energy contract.

Supplier tariffs use the existing Selectra snapshot. Dynamic day-ahead prices use EnergyZero. CBS monthly consumer tariffs support explicitly labelled statistical baseline scenarios, **not** EPEX/TTF futures. Missing or stale data are not replaced with invented quotes. Every response must be read together with its units, tax basis, sources, assumptions and timestamps.

CBS forecasts: persistence baseline, residual-based scenarios, time-separated historical calibration/holdout. Not a guaranteed future tariff or investment recommendation. See the market tool outputs for the historical error and coverage. A seven-day forecast is explicitly unavailable.

User-Agent/clientInfo are self-reported and never proof of ChatGPT identity. Tool calls, not unique people, are counted. No conversation text, uploaded PDF, email or IP is stored in the new aggregate metrics.

## Connect

Use the client's official remote MCP connector with the endpoint above. There is no invented installation deep link. ChatGPT directory availability and OpenAI approval are separate from MCP Registry publication. Claude/Codex/client availability depends on the client's supported features and account.

Example remote config (for clients supporting this format):

```json
{"mcpServers":{"wattyenergie":{"type":"http","url":"https://www.wattyenergie.nl/mcp"}}}
```

Review the current client documentation; this is not a universal configuration format. For SDK integration see `examples/client.mjs`.

### Gemini CLI extension

The root `gemini-extension.json` follows the official [extension format](https://geminicli.com/docs/extensions/reference/) and [Streamable HTTP configuration](https://geminicli.com/docs/tools/mcp-server/). For supported Gemini CLI accounts, install with the documented Git repository command:

```sh
gemini extensions install https://github.com/BRDEV1990/wattyenergie-mcp
```

Review and accept the client's normal installation and tool-use confirmations. This configuration does not bypass them and needs no Watty API key or local Watty npm package. The extension version is independent of the hosted server version. Adding the official discovery topic requests the gallery's daily crawl; it does not prove gallery acceptance. Google's documentation currently notes that unpaid-tier/Google One users have transitioned to Antigravity CLI, so do not assume this legacy CLI command works in Antigravity or for every Google account.

TypeScript SDK and dependency-free Python examples are included separately, along with the JSON-RPC initialization flow and clearly labelled synthetic answers. The Python example is specific to this stateless endpoint; prefer the current official SDK for general integrations. Exact tool parameters are in `generated/tools.json`; the public HTTP specification is in `generated/openapi.json`. Release changes are in `CHANGELOG.md`.

## Contract analysis and alerts

`analyze_energy_contract` requires `consent:true`. Send only the user's own authorised contract text, without unnecessary personal information. Without text it returns the existing website's PDF-upload route. API clients can upload one PDF to `/api/public/contract-analysis` with multipart `file` and `consent=true`, maximum 10 MB/10 pages. There is no arbitrary URL fetch. Processing is ephemeral; validate extracted fields and missing annual usage before comparing. The website comparison remains available.

`create_savings_alert` requires explicit email-alert consent plus double opt-in. `update_savings_alert`, `manage_savings_alert` and `cancel_savings_alert` request an approval email; no change occurs merely from a chat call. `get_savings_alert_status` sends an expiring one-use status link, never discloses subscription status in chat. Mailbox tokens are not returned to the assistant. No marketing consent follows from upload or analysis.

Email tools have `readOnlyHint:false`, `destructiveHint:true`, `idempotentHint:false`: sending email is irreversible even if the requested subscription change still needs approval.

## Commercial disclosure

The existing comparison can return approved supplier referral links. Watty may receive commission; ranking and consumer pricing do not depend on it. OpenAI currently limits commerce to physical goods and restricts certain service/transaction flows. Energy-contract affiliate eligibility is **not approved by this repository**. Do not hide referral destinations or use email to circumvent review.

## Release process

Update the release version, generate the tool catalogue/OpenAPI from the application, validate `server.json` with the official publisher, test production, then publish. Never publish this entire private repository. Copy only the explicit allowlist documented in `docs/ai-infrastructure-release.md` in the private application.

Registry identity: `io.github.BRDEV1990/wattyenergie`, verified using the official GitHub Actions OIDC route. No stored signing key, PAT or npm publication is required. The optional future domain namespace `nl.wattyenergie/*` would separately require the apex `/.well-known/mcp-registry-auth` proof; it is not claimed as verified and is independent from OpenAI's challenge.

The automation workflow is disabled unless the repository variable `WATTY_AUTOMATION_ENABLED` equals `true`. Configure `MCP_AUTOMATION_GITHUB_REPOSITORY` in the application to the exact selected public `owner/repo` before enabling it. GitHub OIDC credentials are short-lived and validated against issuer, audience, repository, branch and workflow path. No stored application admin password is needed.

## Nederlands

Watty helpt Nederlandse huishoudens met persoonlijk energieadvies en zelfstandig e-mailmonitoring naast de website. Actuele aanbiedingen komen uit dezelfde vergelijking als op WattyEnergie.nl. Prijsverwachtingen blijven herkenbare statistische scenario's, geen beloofde besparing. De bezoeker kiest en sluit zelf af. Installatie, directorytoelating en een ingeschakelde externe planner worden nooit aangenomen zonder bewijs.

## Licence

The integration examples, metadata and documentation in this repository are MIT-licensed. This does not license the private hosted application, third-party datasets, supplier tariffs, trademarks or logos. Source permissions and commercial terms continue to apply independently.

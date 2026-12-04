# Streamable HTTP and JSON-RPC

Use the official SDK when possible; it handles initialization and negotiated protocol headers.

1. POST `/mcp`, Content-Type `application/json`, Accept `application/json, text/event-stream`:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"synthetic-example","version":"1.0.0"}}}
```

2. Honour the negotiated protocolVersion and any required transport headers. Send `notifications/initialized` and then `tools/list`. Do not assume a stateful session: Watty uses stateless Streamable HTTP.

```json
{"jsonrpc":"2.0","method":"notifications/initialized"}
```

```json
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
```

3. A synthetic heating example, no tariffs claimed as current:

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"compare_heating_costs","arguments":{"useful_heat_kwh":9000,"electricity_all_in_per_kwh":0.3,"gas_all_in_per_m3":1.2,"heat_pump_cop":3,"boiler_efficiency":0.9,"gas_energy_kwh_per_m3":10}}}
```

The checked structured result contains electricity_kwh=3000, gas_m3=1000, electricity_cost_eur=900 and gas_cost_eur=1200, with the supplied inputs and limitations. The complete result also includes textual content, source/basis information and assumptions. This is not a supplier offer.

Missing data are explicit:

```json
{"status":"needs_input","amount_eur":null,"reason":"Ask the supplier for the current cancellation fee; unknown is not zero."}
```

That is an illustrative abbreviated response, not a literal full server response.

Alerts require explicit user consent and mailbox ownership. Do not replay writes blindly. Respect HTTP 429 and tool errors; retry only safe/idempotent reads. Do not log contract text, email or mailbox tokens.

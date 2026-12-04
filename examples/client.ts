// TypeScript: install @modelcontextprotocol/sdk and an appropriate TS runner.
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const client = new Client({ name: "watty-typescript-example", version: "1.0.0" });
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("https://www.wattyenergie.nl/mcp")));
  const metadata = await client.listTools();
  console.log(metadata.tools.map(tool => tool.name));
  console.log(await client.callTool({ name: "get_energy_tax_rates", arguments: { year: 2026 } }));
} finally { await client.close(); }

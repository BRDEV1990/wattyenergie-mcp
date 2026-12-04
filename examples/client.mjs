import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

// Install @modelcontextprotocol/sdk in your own integration project.
const transport = new StreamableHTTPClientTransport(new URL("https://www.wattyenergie.nl/mcp"));
const client = new Client({ name: "watty-public-example", version: "1.0.0" });
try {
  await client.connect(transport);
  const tools = await client.listTools();
  console.log(tools.tools.map(t => t.name));
  const result = await client.callTool({
    name: "get_energy_tax_rates", arguments: { year: 2026 },
  });
  console.log(result);
} finally { await client.close(); }

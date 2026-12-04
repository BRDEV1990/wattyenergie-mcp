"""Dependency-free example for Watty's stateless endpoint, not a generic SDK.

For general-purpose clients prefer the current official Python MCP SDK.
Set WATTY_MCP_URL to test another authorised endpoint.
"""
import json
import os
from urllib.request import Request, urlopen

ENDPOINT = os.environ.get("WATTY_MCP_URL", "https://www.wattyenergie.nl/mcp")
protocol_version = None


def rpc(method, params, request_id=None):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if protocol_version:
        headers["MCP-Protocol-Version"] = protocol_version
    request = Request(ENDPOINT, json.dumps(message).encode(), headers, method="POST")
    with urlopen(request, timeout=30) as response:
        text = response.read().decode()
        content_type = response.headers.get("Content-Type", "")
    if not text:
        return {}
    if "text/event-stream" in content_type:
        candidates = [
            "\n".join(line[5:].lstrip() for line in block.splitlines() if line.startswith("data:"))
            for block in text.replace("\r\n", "\n").split("\n\n")
        ]
        messages = [json.loads(candidate) for candidate in candidates if candidate]
        payload = next(item for item in messages if item.get("id") == request_id)
    else:
        payload = json.loads(text)
    if "error" in payload:
        raise RuntimeError(payload["error"]["message"])
    return payload.get("result", {})


if __name__ == "__main__":
    initial = rpc("initialize", {
        "protocolVersion": "2025-03-26", "capabilities": {},
        "clientInfo": {"name": "watty-python-example", "version": "1.0.0"},
    }, 1)
    protocol_version = initial["protocolVersion"]
    rpc("notifications/initialized", {})
    tools = rpc("tools/list", {}, 2)
    print(f"Connected: {len(tools['tools'])} tools")
    names = {tool["name"] for tool in tools["tools"]}
    if "compare_heating_costs" in names:
        result = rpc("tools/call", {
            "name": "compare_heating_costs",
            "arguments": {"useful_heat_kwh": 9000, "electricity_all_in_per_kwh": .3,
                          "gas_all_in_per_m3": 1.2, "heat_pump_cop": 3,
                          "boiler_efficiency": .9, "gas_energy_kwh_per_m3": 10},
        }, 3)
        assert not result.get("isError", False)
        assert result["structuredContent"]["electricity_cost_eur"] == 900
        assert result["structuredContent"]["gas_cost_eur"] == 1200
        print("Synthetic heating example passed; not a current supplier offer.")
    else:
        print("Heating tool is not published here; requesting the available tax tool.")
        if "get_energy_tax_rates" not in names:
            raise RuntimeError("This endpoint does not advertise the example's tax tool.")
        result = rpc("tools/call", {"name": "get_energy_tax_rates",
                                   "arguments": {"year": 2026}}, 3)
        assert not result.get("isError", False)
        print("Retrieved the published 2026 tax response; this is not a supplier offer.")

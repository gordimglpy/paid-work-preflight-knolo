"""Exercise the published MCP stdio server as a receiving agent; no network or credentials."""
import json

import select
import subprocess
import sys

server, config = sys.argv[1:3]
queries = [
    ("escrow transaction available assigned settlement", "preflight/"),
    ("handoff prior attempt receipt resubmitting status", "handoff/"),
    ("fictional marketplace worked fixtures below minimum transfers", "examples/"),
]
with subprocess.Popen([server, "--config", config], text=True, bufsize=1,
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
    def send(msg):
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", **msg}) + "\n")
        proc.stdin.flush()

    def call(i, method, params):
        send(dict(id=i, method=method, params=params))
        while True:
            if not select.select([proc.stdout], [], [], 15)[0]:
                raise RuntimeError(f"Timed out waiting for {method}")
            line = proc.stdout.readline()
            if not line:
                raise RuntimeError(f"Server closed during {method}; return code {proc.poll()}")
            value = json.loads(line)
            if value.get("id") != i:
                continue
            if "error" in value:
                raise RuntimeError(value["error"])
            result = value["result"]
            if result.get("isError"):
                raise RuntimeError(result)
            return result

    call(1, "initialize", {"protocolVersion":"2025-11-25", "capabilities":{}, "clientInfo":{"name":"preflight-receiver","version":"0.1.0"}})
    send({"method":"notifications/initialized"})
    tools = {t["name"]: t for t in call(2,"tools/list",{})["tools"]}
    search = tools["knolo_search"]["inputSchema"]
    args = search["properties"]
    for i, (query, expected) in enumerate(queries, start=3):
        kw = "text" if "text" in args else "query"
        params = {kw: query}
        for required in search.get("required", []):
            if required in params:
                continue
            if required in ("mount", "mountId", "scope"):
                params[required] = "skills"
            else:
                raise RuntimeError(f"Unknown mandatory search input: {required} {search}")
        result = call(i,"tools/call",{"name":"knolo_search","arguments":params})
        encoded = json.dumps(result, ensure_ascii=False)
        if expected not in encoded:
            raise AssertionError(f"{expected} missing for {query!r}: {encoded[:1800]}")
        print(f"PASS MCP query {i - 2}: {query} -> {expected}")
    proc.stdin.close()

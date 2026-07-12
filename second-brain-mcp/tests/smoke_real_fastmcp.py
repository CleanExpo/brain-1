"""Real-FastMCP smoke: spawn the actual server over stdio and speak MCP.

No mocks — this drives `server.py` exactly as a client would:
initialize -> initialized -> tools/list -> tools/call, in BOTH runtime
modes (namespaced --all-wikis and per-wiki --wiki alpha).
"""

from __future__ import annotations

import json
import queue
import subprocess
import sys
import threading

from _util import PROJECT_DIR, check, summary, make_vault  # noqa: E402

TIMEOUT = 30  # seconds per response — generous for cold fastmcp import


class StdioClient:
    """Minimal newline-delimited JSON-RPC client over a child's stdio."""

    def __init__(self, argv: list[str], cwd: str, env: dict | None = None):
        self.proc = subprocess.Popen(
            argv, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, bufsize=1, env=env,
        )
        self._q: queue.Queue = queue.Queue()
        self._reader = threading.Thread(target=self._pump, daemon=True)
        self._reader.start()
        self._next_id = 0

    def _pump(self) -> None:
        for line in self.proc.stdout:
            line = line.strip()
            if line:
                try:
                    self._q.put(json.loads(line))
                except json.JSONDecodeError:
                    pass

    def request(self, method: str, params: dict | None = None) -> dict:
        self._next_id += 1
        msg = {"jsonrpc": "2.0", "id": self._next_id, "method": method,
               "params": params or {}}
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        while True:  # skip server-initiated notifications/logs
            reply = self._q.get(timeout=TIMEOUT)
            if reply.get("id") == self._next_id:
                return reply

    def notify(self, method: str, params: dict | None = None) -> None:
        msg = {"jsonrpc": "2.0", "method": method, "params": params or {}}
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()

    def handshake(self) -> dict:
        reply = self.request("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "smoke_real_fastmcp", "version": "1.0"},
        })
        self.notify("notifications/initialized")
        return reply

    def tool_names(self) -> list[str]:
        reply = self.request("tools/list")
        return [t["name"] for t in reply["result"]["tools"]]

    def call(self, tool: str, arguments: dict | None = None) -> dict:
        reply = self.request("tools/call", {"name": tool, "arguments": arguments or {}})
        return reply["result"]

    def close(self) -> int:
        try:
            self.proc.stdin.close()
            return self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            return self.proc.wait()


def payload(result: dict):
    """Extract a tool result's value across FastMCP serializations.

    Prefers structuredContent (always present for typed returns); falls
    back to parsing the first text content block; empty content => None.
    """
    if "structuredContent" in result:
        structured = result["structuredContent"]
        return structured.get("result", structured) if isinstance(structured, dict) \
            else structured
    content = result.get("content") or []
    if not content:
        return None
    return json.loads(content[0]["text"])


def main() -> None:
    vault = make_vault()
    project = str(vault / "second-brain-mcp")
    server = str(PROJECT_DIR / "server.py")

    # ---- Mode 1: namespaced single server (--all-wikis, the default) ---- #
    client = StdioClient([sys.executable, server, "--vault", str(vault)],
                         cwd=project)
    try:
        init = client.handshake()
        check("all-wikis: initialize handshake succeeds",
              "result" in init and "serverInfo" in init["result"])

        names = client.tool_names()
        check("all-wikis: main wiki tools namespaced",
              "unite_group_search" in names and "unite_group_capture" in names)
        check("all-wikis: auto-detected project tools namespaced",
              "alpha_search" in names and "beta_import_page" in names)
        check("all-wikis: full 10-tool set per wiki",
              sum(1 for n in names if n.startswith("alpha_")) == 10)

        health = payload(client.call("unite_group_health"))
        check("all-wikis: health tool call round-trips",
              health.get("ok") is True and health.get("wiki") == "unite_group")

        hits = payload(client.call("alpha_search", {"query": "restoration playbook"})) or []
        check("all-wikis: project search reaches inherited main",
              any(h.get("wiki") == "unite_group" for h in hits))
    finally:
        client.close()

    # ---- Mode 2: per-wiki process (--wiki alpha, un-prefixed tools) ----- #
    client = StdioClient([sys.executable, server, "--wiki", "alpha",
                          "--vault", str(vault)], cwd=project)
    try:
        init = client.handshake()
        check("per-wiki: initialize handshake succeeds", "result" in init)

        names = client.tool_names()
        check("per-wiki: tools are un-prefixed",
              "search" in names and "capture" in names and len(names) == 10)
        check("per-wiki: no sibling wiki tools leak",
              not any(n.startswith(("beta_", "unite_group_")) for n in names))

        health = payload(client.call("health"))
        check("per-wiki: health scoped to alpha",
              health.get("wiki") == "alpha"
              and health.get("reads") == ["alpha", "unite_group"])
    finally:
        client.close()

    summary("smoke_real_fastmcp")


if __name__ == "__main__":
    main()

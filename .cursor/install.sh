#!/usr/bin/env bash
# Cloud Agent install for the brain-1 vault.
#
# The only executable component in this vault is second-brain-mcp, a Python
# 3.12 FastMCP server (see second-brain-mcp/README.md). This script is
# idempotent: it may run repeatedly against cached or partial state.
#
#   1. Ensure `uv` is on PATH — the vault-root .mcp.json launches the server
#      with `uv run --python 3.12 --with fastmcp>=2.0`, so MCP clients need it.
#   2. Provision a project venv with fastmcp so the test suite and the server
#      run directly with `second-brain-mcp/.venv/bin/python`.
#   3. Warm uv's cache for the exact .mcp.json invocation so the first MCP
#      launch is fast.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MCP_DIR="$REPO_ROOT/second-brain-mcp"
VENV_DIR="$MCP_DIR/.venv"
FASTMCP_SPEC="fastmcp>=2.0"
PYTHON_VERSION="3.12"

# 1. uv — install globally (on default PATH) so both MCP clients and shells
#    find it without mutating shell profiles. Fall back to the per-user
#    location if a global install is not possible.
if ! command -v uv >/dev/null 2>&1; then
  echo "install: uv not found — installing"
  if sudo -n true 2>/dev/null; then
    curl -LsSf https://astral.sh/uv/install.sh \
      | sudo env UV_INSTALL_DIR=/usr/local/bin UV_UNMANAGED_INSTALL=/usr/local/bin sh
  else
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
  fi
else
  echo "install: uv already present ($(command -v uv))"
fi
export PATH="$HOME/.local/bin:$PATH"
uv --version

# 2. Project venv with fastmcp. Create only if missing so reruns stay fast;
#    the pip install below reconciles dependencies either way (idempotent).
if [ ! -x "$VENV_DIR/bin/python" ]; then
  echo "install: creating venv at $VENV_DIR"
  uv venv --python "$PYTHON_VERSION" "$VENV_DIR"
else
  echo "install: reusing existing venv at $VENV_DIR"
fi
uv pip install --python "$VENV_DIR" "$FASTMCP_SPEC"
"$VENV_DIR/bin/python" -c "import fastmcp; print('install: fastmcp', fastmcp.__version__)"

# 3. Warm uv's cache for the vault-root .mcp.json invocation.
echo "install: warming uv cache for .mcp.json invocation"
uv run --python "$PYTHON_VERSION" --with "$FASTMCP_SPEC" python -c "import fastmcp" \
  >/dev/null 2>&1 || echo "install: cache warm skipped (non-fatal)"

echo "install: done"

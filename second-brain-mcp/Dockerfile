# second-brain-mcp — multi-wiki MCP server
#
# Build from this directory:   docker build -t second-brain-mcp .
# A green build == ALL test suites green (they run as a build stage).
#
# Re-run suites in the container:  docker run --rm second-brain-mcp test
# Serve every wiki (namespaced):   docker run -i -v /path/to/vault:/vault second-brain-mcp
# Serve one wiki (per-process):    docker run -i -v /path/to/vault:/vault \
#                                    -e SECOND_BRAIN_WIKI_ID=alpha second-brain-mcp

FROM python:3.12-slim

# Non-root user, mirroring Pi-Dev-Ops container conventions.
RUN useradd -m -u 1001 brain

WORKDIR /app
# Root-user pip is fine in a container build stage — silence the warning
# so CI logs stay clean.
ENV PIP_ROOT_USER_ACTION=ignore
RUN pip install --no-cache-dir "fastmcp>=2.0"

COPY store.py registry.py scope.py server.py wikis.toml ./
COPY tests/ ./tests/

# Build-time gate: the image only exists if every suite is green.
RUN python tests/run_all.py

RUN chown -R brain:brain /app
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

USER brain
# The vault is mounted at /vault at runtime (tests need no vault — they
# build their own fixtures under /tmp).
ENV SECOND_BRAIN_VAULT=/vault

ENTRYPOINT ["/entrypoint.sh"]
CMD ["serve"]

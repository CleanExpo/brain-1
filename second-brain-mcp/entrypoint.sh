#!/bin/sh
# second-brain-mcp container entrypoint.
#
#   serve (default)  namespaced single server over every registry wiki
#                    — unless SECOND_BRAIN_WIKI_ID is set, which switches
#                    to a per-wiki process with un-prefixed tools.
#   serve-one <id>   per-wiki process for one registry entry
#   test             re-run every test suite inside the container
#   list-wikis       print the resolved registry and exit
set -e

cmd="${1:-serve}"
[ $# -gt 0 ] && shift

# Prefer the MOUNTED vault's wikis.toml over the copy baked into the image
# at build time, so `docker run -v vault:/vault` picks up registry edits
# without a rebuild. Explicit SECOND_BRAIN_CONFIG always wins.
if [ -z "$SECOND_BRAIN_CONFIG" ] && [ -n "$SECOND_BRAIN_VAULT" ] \
   && [ -f "$SECOND_BRAIN_VAULT/second-brain-mcp/wikis.toml" ]; then
  export SECOND_BRAIN_CONFIG="$SECOND_BRAIN_VAULT/second-brain-mcp/wikis.toml"
fi

case "$cmd" in
  test)
    # Suites build their own fixture vaults — the runtime vault mount
    # (and its env pointers) must not leak into registry resolution.
    unset SECOND_BRAIN_VAULT SECOND_BRAIN_WIKI_ID SECOND_BRAIN_CONFIG
    exec python /app/tests/run_all.py "$@"
    ;;
  list-wikis)
    exec python /app/server.py --list-wikis "$@"
    ;;
  serve-one)
    wiki_id="${1:?serve-one requires a wiki id}"
    shift
    exec python /app/server.py --wiki "$wiki_id" "$@"
    ;;
  serve)
    # server.py resolves the mode itself: SECOND_BRAIN_WIKI_ID selects a
    # per-wiki process unless an explicit flag says otherwise.
    exec python /app/server.py "$@"
    ;;
  *)
    # Unknown word: pass through as server args (server defaults to
    # --all-wikis mode on its own; injecting the flag here would make
    # `docker run image --wiki X` die on mutual exclusion).
    exec python /app/server.py "$cmd" "$@"
    ;;
esac

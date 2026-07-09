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

case "$cmd" in
  test)
    # Suites build their own fixture vaults — the runtime vault mount
    # (and its env pointer) must not leak into registry resolution.
    unset SECOND_BRAIN_VAULT SECOND_BRAIN_WIKI_ID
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
    if [ -n "$SECOND_BRAIN_WIKI_ID" ]; then
      exec python /app/server.py --wiki "$SECOND_BRAIN_WIKI_ID" "$@"
    fi
    exec python /app/server.py --all-wikis "$@"
    ;;
  *)
    # Unknown word: treat it as extra args to the default server.
    exec python /app/server.py --all-wikis "$cmd" "$@"
    ;;
esac

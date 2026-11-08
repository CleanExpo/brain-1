#!/bin/sh
# Install the brain-1 post-commit hook that runs the post-ingest loop
# (index -> git publish -> Supabase wiki_pages) after every vault commit.
# SOP: seek-latest-before-task. Idempotent; keeps any existing hook as post-commit.local.
#
# When a global core.hooksPath is set (this estate sets ~/.config/git/hooks for the
# pr-release-gate pre-push), git never runs .git/hooks/*. So this also places a generic
# post-commit stub in that hooks dir which only chains to the repo's own post-commit,
# mirroring how the managed pre-push chains. An existing non-stub post-commit there is
# left alone and reported (exit 1) instead of overwritten.
set -eu
REPO="${BRAIN1_REPO:-$HOME/2nd-brain}"
HOOK="$REPO/.git/hooks/post-commit"
MARK="# brain1-post-ingest-hook v1"
mkdir -p "$REPO/.git/hooks"
if [ -f "$HOOK" ] && ! grep -q "$MARK" "$HOOK"; then
  mv "$HOOK" "$HOOK.local"
fi
cat > "$HOOK" <<'EOF'
#!/bin/sh
# brain1-post-ingest-hook v1
# Runs after every commit in the brain-1 vault. Detached so the commit returns at once.
# Output and status: ~/.local/state/brain1-post-ingest/{hook.log,status.json}
if [ -x "$(dirname "$0")/post-commit.local" ]; then "$(dirname "$0")/post-commit.local" "$@"; fi
[ -n "${BRAIN1_POST_INGEST_RUNNING:-}" ] && exit 0
ROOT="$(git rev-parse --show-toplevel)"
STATE="$HOME/.local/state/brain1-post-ingest"
mkdir -p "$STATE"
nohup /usr/bin/python3 "$ROOT/2nd Brain/_system/post_ingest.py" --from-hook \
  >> "$STATE/hook.log" 2>&1 < /dev/null &
exit 0
EOF
chmod +x "$HOOK"
echo "installed $HOOK"

HP="$(git -C "$REPO" config --get core.hooksPath || true)"
case "$HP" in "~"*) HP="$HOME${HP#\~}" ;; esac
if [ -n "$HP" ] && [ "$HP" != "$REPO/.git/hooks" ]; then
  STUB="$HP/post-commit"
  SMARK="# chain-to-repo-post-commit v1"
  if [ -f "$STUB" ] && ! grep -q "$SMARK" "$STUB"; then
    echo "BLOCKED: $STUB exists and is not the chain stub; add a call to the repo hook by hand" >&2
    exit 1
  fi
  mkdir -p "$HP"
  cat > "$STUB" <<'EOF'
#!/bin/sh
# chain-to-repo-post-commit v1
# Global core.hooksPath hides each repo's .git/hooks. Run the repo's own post-commit,
# the same way the managed pre-push chains to the repo hook. Never fails the commit.
repo_hook="$(git rev-parse --git-dir 2>/dev/null)/hooks/post-commit"
if [ -x "$repo_hook" ] && [ "$repo_hook" != "$0" ]; then
  "$repo_hook" "$@" || true
fi
exit 0
EOF
  chmod +x "$STUB"
  echo "installed chain stub $STUB"
fi

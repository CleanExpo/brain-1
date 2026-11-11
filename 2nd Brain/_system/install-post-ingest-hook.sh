#!/bin/sh
# Install the brain-1 hooks that run the post-ingest loop
# (index -> git publish -> Supabase wiki_pages) after every vault commit AND after every
# merge or fast-forward pull (post-merge), so pages that arrive from another machine are
# ingested too. SOP: seek-latest-before-task. Idempotent; keeps any existing hook as <name>.local.
#
# Limit: `git pull --rebase` fires neither post-commit nor post-merge. After a rebase pull,
# run `python3 "2nd Brain/_system/post_ingest.py"` by hand.
#
# When a global core.hooksPath is set (this estate sets ~/.config/git/hooks for the
# pr-release-gate pre-push), git never runs .git/hooks/*. So this also places a generic
# stub for each hook in that hooks dir which only chains to the repo's own hook,
# mirroring how the managed pre-push chains. An existing non-stub hook there is
# left alone and reported (exit 1) instead of overwritten.
set -eu
REPO="${BRAIN1_REPO:-$HOME/2nd-brain}"
MARK="# brain1-post-ingest-hook"
mkdir -p "$REPO/.git/hooks"

HP="$(git -C "$REPO" config --get core.hooksPath || true)"
case "$HP" in "~"*) HP="$HOME${HP#\~}" ;; esac

for NAME in post-commit post-merge; do
  HOOK="$REPO/.git/hooks/$NAME"
  if [ -f "$HOOK" ] && ! grep -q "$MARK" "$HOOK"; then
    mv "$HOOK" "$HOOK.local"
  fi
  # One body for both hooks: it finds its own .local by its own name.
  cat > "$HOOK" <<'EOF'
#!/bin/sh
# brain1-post-ingest-hook v2
# Runs after every commit, merge or fast-forward pull in the brain-1 vault. Detached so
# git returns at once. Output and status: ~/.local/state/brain1-post-ingest/{hook.log,status.json}
if [ -x "$0.local" ]; then "$0.local" "$@"; fi
[ -n "${BRAIN1_POST_INGEST_RUNNING:-}" ] && exit 0
ROOT="$(git rev-parse --show-toplevel)"
STATE="$HOME/.local/state/brain1-post-ingest"
mkdir -p "$STATE"
nohup "${BRAIN1_POST_INGEST_PYTHON:-/usr/bin/python3}" "${BRAIN1_POST_INGEST_SCRIPT:-$ROOT/2nd Brain/_system/post_ingest.py}" --from-hook \
  >> "$STATE/hook.log" 2>&1 < /dev/null &
exit 0
EOF
  chmod +x "$HOOK"
  echo "installed $HOOK"

  if [ -n "$HP" ] && [ "$HP" != "$REPO/.git/hooks" ]; then
    STUB="$HP/$NAME"
    SMARK="# chain-to-repo-$NAME v1"
    if [ -f "$STUB" ] && ! grep -q "$SMARK" "$STUB"; then
      # Another delegator that already runs the repo's own hook does the same job: keep it.
      if grep -q 'rev-parse --git-dir' "$STUB" && grep -q "hooks/$NAME" "$STUB"; then
        echo "kept existing delegator $STUB"
        continue
      fi
      echo "BLOCKED: $STUB exists and does not run the repo's own $NAME; add a call to the repo hook by hand" >&2
      exit 1
    fi
    mkdir -p "$HP"
    cat > "$STUB" <<EOF
#!/bin/sh
$SMARK
# Global core.hooksPath hides each repo's .git/hooks. Run the repo's own $NAME,
# the same way the managed pre-push chains to the repo hook. Never fails git.
repo_hook="\$(git rev-parse --git-dir 2>/dev/null)/hooks/$NAME"
if [ -x "\$repo_hook" ] && [ "\$repo_hook" != "\$0" ]; then
  "\$repo_hook" "\$@" || true
fi
exit 0
EOF
    chmod +x "$STUB"
    echo "installed chain stub $STUB"
  fi
done

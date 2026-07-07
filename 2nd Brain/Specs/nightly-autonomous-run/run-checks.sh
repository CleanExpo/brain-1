#!/bin/zsh
# night-shift check runner — runs a long/overnight READ-ONLY check task headless
# via claude -p, writes a report. No repo writes, no merges. Read-only tools only.
export PATH="$HOME/.local/bin:$HOME/Library/pnpm:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
[ -f "$HOME/.hermes/.env" ] && set -a && . "$HOME/.hermes/.env" 2>/dev/null && set +a
# claude CLI must use the Max-plan OAuth token, NOT an sk-ant-api03 key from .env
# (that key is out of credit → "Credit balance too low"). Estate trap.
unset ANTHROPIC_API_KEY ANTHROPIC_API_KEY_1 ANTHROPIC_API_KEY_2 ANTHROPIC_API_KEY_3 ANTHROPIC_API_KEY_4
NS="$HOME/.claude/night-shift"; mkdir -p "$NS/reports"
STAMP=$(/bin/date -u +%Y%m%dT%H%M%SZ)
OUT="$NS/reports/check-$STAMP.md"
# kill-switch
[ -f "$HOME/.claude/HARD_STOP" ] && { echo "HARD_STOP present — aborted $STAMP" > "$OUT"; echo "$OUT"; exit 0; }

# Deterministic work runs HERE in the script (headless claude -p does NOT wait for long
# background tasks — it returns one answer and exits). Claude is used only to SUMMARISE
# the captured facts. Code-before-model: real results, not "still running".
RAW="$NS/reports/raw-$STAMP.txt"
{
  for repo in "$HOME/RestoreAssist" "$HOME/Unite-Group"; do
    echo "===== $repo ====="
    ( cd "$repo" 2>/dev/null || { echo "MISSING"; continue; }
      echo "branch: $(git branch --show-current)"
      echo "dirty files: $(git status --porcelain | wc -l | tr -d ' ')"
      # find a dir with deps (repo root or apps/web) and pick the real test command
      testdir=""; for d in . apps/web; do [ -d "$d/node_modules" ] && { testdir="$d"; break; }; done
      if [ -z "$testdir" ]; then
        echo "--- test run: SKIPPED (node_modules not installed — run 'pnpm install' first) ---"
      else
        if grep -q '"test":' "$testdir/package.json" 2>/dev/null; then cmd="pnpm -s test"
        elif grep -q '"test:unit":' "$testdir/package.json" 2>/dev/null; then cmd="pnpm -s test:unit"
        elif [ -d "$testdir/node_modules/vitest" ]; then cmd="npx vitest run --reporter=dot"
        else cmd=""; fi
        if [ -z "$cmd" ]; then echo "--- test run: no runnable unit-test command found in $testdir ---"
        else echo "--- test run in $testdir: $cmd (10-min cap) ---"; ( cd "$testdir" && timeout 600 sh -c "$cmd" 2>&1 | tail -30 ) || echo "[test run non-zero or timed out]"; fi
      fi
    )
  done
} > "$RAW" 2>&1

claude -p "Summarise this captured CI/test output into a concise per-repo pass/fail morning report. State pass/fail counts if present. Facts only, no speculation:

$(cat "$RAW")" \
  --allowedTools "Read" > "$OUT" 2>&1
echo "exit=$? wrote $OUT"

#!/bin/sh
# Control test for install-post-ingest-hook.sh. Builds throwaway repositories, so it never
# touches the real vault or the real global hooks. Proves: before install a fast-forward pull
# does NOT run the loop (red); after install a fast-forward pull runs it once and a commit
# runs it once (green).
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
export GIT_CONFIG_GLOBAL="$T/gitconfig" GIT_CONFIG_NOSYSTEM=1
git config --global user.email test@example.invalid
git config --global user.name test
git config --global init.defaultBranch main
git config --global core.hooksPath "$T/global-hooks"

cat > "$T/fake-ingest.sh" <<EOF
#!/bin/sh
echo run >> "$T/runs"
EOF
chmod +x "$T/fake-ingest.sh"
: > "$T/runs"
export BRAIN1_POST_INGEST_PYTHON=/bin/sh BRAIN1_POST_INGEST_SCRIPT="$T/fake-ingest.sh" HOME="$T/home"
mkdir -p "$HOME"

git init -q --bare "$T/origin.git"
git clone -q "$T/origin.git" "$T/a" 2>/dev/null
git clone -q "$T/origin.git" "$T/b" 2>/dev/null
(cd "$T/a" && echo 1 > f && git add f && git commit -q -m one && git push -q origin main)
(cd "$T/b" && git pull -q --ff-only origin main)

runs() { sleep 1; wc -l < "$T/runs" | tr -d ' '; }
fail() { echo "FAIL: $1"; exit 1; }

# Red: no hooks installed, a fast-forward pull must not run the loop.
(cd "$T/a" && echo 2 > f && git commit -q -am two && git push -q origin main)
(cd "$T/b" && git pull -q --ff-only origin main)
[ "$(runs)" = 0 ] || fail "loop ran before install"
echo "red ok: no run before install"

BRAIN1_REPO="$T/b" sh "$HERE/install-post-ingest-hook.sh" > /dev/null
BRAIN1_REPO="$T/b" sh "$HERE/install-post-ingest-hook.sh" > /dev/null   # idempotent

(cd "$T/a" && echo 3 > f && git commit -q -am three && git push -q origin main)
(cd "$T/b" && git pull -q --ff-only origin main)
[ "$(runs)" = 1 ] || fail "fast-forward pull ran the loop $(runs) times, expected 1"
echo "green ok: fast-forward pull ran the loop once"

(cd "$T/b" && echo x > g && git add g && git commit -q -m local)
[ "$(runs)" = 2 ] || fail "commit ran the loop $(runs) times in total, expected 2"
echo "green ok: commit ran the loop once"
echo PASS

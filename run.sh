#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
BIN="$ROOT/node_modules/.bin"
if [[ ! -x "$BIN/knolo" ]] || [[ ! -x "$BIN/knolo-mcp" ]] || [[ ! -x "$BIN/knolo-box" ]]; then
  echo "Install pinned dependencies with npm ci --ignore-scripts --no-audit --no-fund" >&2; exit 1
fi
export TMPDIR=${TMPDIR:-/tmp}
RUN=$(mktemp -d "$TMPDIR/knolo-preflight-run.XXXXXXXX")
printf 'Proof directory: %s\n' "$RUN"
P="$RUN/publisher"
R="$RUN/receiver"
mkdir -p "$P/managed-skills" "$R/image" "$R/audit" "$RUN/artifacts"
export HOME="$P"
"$BIN/knolo-box" init --config "$P/box.config.json" --skills "$ROOT/skills" --managed-skills "$P/managed-skills" --agent publisher
"$BIN/knolo-box" build --config "$P/box.config.json"
"$BIN/knolo-box" export --config "$P/box.config.json" --out "$RUN/export" --license Apache-2.0
cp "$P/.knolo/box/pins.json" "$RUN/artifacts/pins.json"
for file in skills.v5 policy.json; do cp "$P/.knolo/box/$file" "$R/image/$file"; done
cmp "$R/image/skills.v5" "$RUN/export/skills.v5"
export HOME="$R"
"$BIN/knolo" verify "$R/image/skills.v5"
pin=$(node -e 'const p=require(process.argv[1]); process.stdout.write(p.scopes.skills.sha256.replace(/^sha256[:-]/,""));' "$RUN/artifacts/pins.json")
"$BIN/knolo" mount add "sha256:$pin" --path "$R/image/skills.v5" --policy "$R/image/policy.json" --config "$R/knolo-mcp.json" --id skills --agent receiver --audit-dir "$R/audit"
python3 "$ROOT/smoke.py" "$BIN/knolo-mcp" "$R/knolo-mcp.json"
for record in "$R"/audit/qr_*.json; do
   [[ -s "$record" ]]
   id="$(basename "$record" .json)"
   "$BIN/knolo" receipt export "$id" --config "$R/knolo-mcp.json" --out "$RUN/artifacts/$id.receipt.json"
   "$BIN/knolo" receipt verify "$RUN/artifacts/$id.receipt.json" --pack "$R/image/skills.v5"
   "$BIN/knolo" receipt cite "$RUN/artifacts/$id.receipt.json" --pack "$R/image/skills.v5" --out "$RUN/artifacts/$id.citation.json"
done
cp "$R/image/skills.v5" "$R/image/policy.json" "$RUN/artifacts/"
echo "PASS shareable export, receiver mount, MCP queries, portable receipt verification and citation"
printf 'Evidence directory: %s\n' "$RUN/artifacts"

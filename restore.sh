#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DAS_ROOT="${DAS_ROOT:-/root/daScript}"

if [[ ! -d "$DAS_ROOT" ]]; then
  echo "Expected a full daScript checkout at $DAS_ROOT (override with DAS_ROOT)." >&2
  exit 2
fi

mkdir -p "$HOME/.local/bin"
cp -f "$HERE/launchers/opencode-daslang" "$HOME/.local/bin/opencode-daslang"
chmod +x "$HOME/.local/bin/opencode-daslang"

# Project-local OpenCode overlay. Do not overwrite the repository's canonical AGENTS.md
# and do not touch the user's global OpenCode providers/auth/settings.
if [[ -f "$DAS_ROOT/opencode.json" && ! -f "$DAS_ROOT/opencode.json.pre-opencode-daslang" ]]; then
  cp -a "$DAS_ROOT/opencode.json" "$DAS_ROOT/opencode.json.pre-opencode-daslang"
fi
cp -f "$HERE/daslang/opencode.json" "$DAS_ROOT/opencode.json"
mkdir -p "$DAS_ROOT/.opencode"
cp -a "$HERE/daslang/.opencode/." "$DAS_ROOT/.opencode/"
mkdir -p "$DAS_ROOT/.opencode/bin"
cp -f "$HERE/bootstrap-parse-tools.sh" "$DAS_ROOT/.opencode/bin/bootstrap-parse-tools"
cp -f "$HERE/validate.py" "$DAS_ROOT/.opencode/validate.py"
chmod +x "$DAS_ROOT/.opencode/bin/bootstrap-parse-tools" "$DAS_ROOT/.opencode/validate.py"

# Compiler-backed MCP/LSP snapshots are fallbacks only. Preserve repo-version-matched files
# already present in the checkout; never overwrite the checkout's compiler binary.
mkdir -p "$DAS_ROOT/utils/mcp" "$DAS_ROOT/utils/lsp"
cp -an "$HERE/daslang/utils/mcp/." "$DAS_ROOT/utils/mcp/"
cp -an "$HERE/daslang/utils/lsp/." "$DAS_ROOT/utils/lsp/"
for f in sgconfig.yml.linux sgconfig.yml.osx sgconfig.yml.windows; do
  [[ -f "$DAS_ROOT/$f" ]] || cp -f "$HERE/daslang/$f" "$DAS_ROOT/$f"
done

cat <<EOF
Restored OpenCode daslang integration.
  Global OpenCode config: unchanged
  Project overlay: $DAS_ROOT
  Launcher: $HOME/.local/bin/opencode-daslang

Optional environment variables:
  GITHUB_PERSONAL_ACCESS_TOKEN  enables GitHub MCP through the launcher
  CONTEXT7_API_KEY              adds authenticated Context7 MCP access
  DASHERD_SESSION_ID            enables dasHerd MCP in a dasHerd-managed session
  ANTHROPIC_API_KEY             required only by the external find-dupe AI judge

Run "$DAS_ROOT/.opencode/bin/bootstrap-parse-tools" to prepare ast-grep/tree-sitter assets.
Run "$DAS_ROOT/.opencode/validate.py" to validate the installed integration.
EOF

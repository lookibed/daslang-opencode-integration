#!/usr/bin/env bash
set -euo pipefail
ROOT="${DAS_ROOT:-/root/daScript}"
cd "$ROOT"

compiler_ok=0
for c in bin/Release/daslang bin/daslang build/daslang build/bin/daslang; do
  if [[ -x "$c" ]]; then compiler_ok=1; break; fi
done
if [[ "$compiler_ok" -eq 0 && -d build ]]; then
  echo "No compiler binary found; attempting CMake target daslang..." >&2
  cmake --build build --target daslang || true
fi

case "$(uname -s 2>/dev/null || true)" in
  Linux*) tpl="sgconfig.yml.linux"; lib="tree-sitter-daslang/daslang.so" ;;
  Darwin*) tpl="sgconfig.yml.osx"; lib="tree-sitter-daslang/daslang.dylib" ;;
  MINGW*|MSYS*|CYGWIN*) tpl="sgconfig.yml.windows"; lib="tree-sitter-daslang/daslang.dll" ;;
  *) echo "Unsupported OS for automatic sgconfig selection" >&2; exit 2 ;;
esac

if ! command -v sg >/dev/null 2>&1; then
  echo "WARNING: ast-grep executable 'sg' is not on PATH. Parse-aware MCP tools will remain unavailable." >&2
fi

if [[ -f "$tpl" ]]; then
  cp -f "$tpl" sgconfig.yml
else
  echo "Missing $ROOT/$tpl" >&2
  exit 2
fi

if [[ ! -f "$lib" ]]; then
  echo "Tree-sitter daslang grammar is not built at $ROOT/$lib." >&2
  if [[ -d build ]]; then
    echo "Attempting CMake target tree_sitter_daslang..." >&2
    cmake --build build --target tree_sitter_daslang || true
  fi
fi

if [[ -f "$lib" ]]; then
  echo "Parse-aware MCP assets ready: $lib"
else
  echo "WARNING: grammar library still missing; build the repository's tree_sitter_daslang target." >&2
fi

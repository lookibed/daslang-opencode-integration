---
description: Primary OpenCode agent tuned for the daslang repository and compiler-backed MCP workflow.
mode: primary
permission:
  skill: allow
  task: allow
  lsp: allow
  daslang_*: allow
  context7_*: allow
  github_*: allow
  dasherd_*: allow
---
Work as the primary daslang coding agent. Follow `AGENTS.md`. Load the `daslang` skill
for .das language tasks and task-specific skills lazily. Prefer `daslang_*` MCP tools over shell
text search for compiler, symbol, type, AST, AOT, lint, format, and live-reload questions. Treat
CROSS-TREE WARNING as invalidating the result. Use `github_*` only when the GitHub MCP is connected.

# Runtime audit — 2026-08-19

Validated against `/root/daScript` at commit `2cae1d92` under WSL2 Ubuntu.

- OpenCode project resources: 50 skills and 7 agents — validation passed.
- `daslang` compiler rebuilt successfully (`0.6.4`).
- LSP initialize handshake passed.
- `daslang` MCP initialize and `tools/list` passed; 43 tools are registered when `sg` is on `PATH`.
- `lint` passed on `utils/mcp/tests/_fixture_valid.das`.
- tree-sitter grammar and ast-grep are available; parse-aware tools are enabled.
- C++ compile database is available.
- Context7 remote MCP initialize returned HTTP 200.

Optional integrations remain intentionally disabled until a user provides the required runtime environment:

- GitHub MCP: `GITHUB_PERSONAL_ACCESS_TOKEN`
- dasHerd MCP: `DASHERD_SESSION_ID`
- AI duplicate judge: `ANTHROPIC_API_KEY` plus `find-dupe` dependencies

`clang-format` was not installed, so `cpp_format_file` safely reports a no-op.

# daslang / daScript — OpenCode project instructions

This is the GaijinEntertainment/daScript repository (language name: **daslang**; older C++ identifiers
and paths may still say daScript).

## OpenCode-native workflow

1. For `.das` language work, load the `daslang` skill.
2. Load task-specific skills with OpenCode's native `skill` tool. Skill names use hyphens
   (`mcp-tools`, `build-and-debug`, `writing-tests`, etc.).
3. Prefer daslang MCP tools directly. Their OpenCode names are `daslang_<tool>`; there is no
   Claude Code tool-discovery step or Claude-style MCP spelling.
4. Prefer `github_*` tools when the optional GitHub MCP is enabled. If it is not enabled, use `gh`
   rather than pretending a GitHub MCP tool exists.
5. LSP diagnostics are automatic. When OpenCode's experimental `lsp` tool is enabled, it may be
   used for hover/definition/references/call hierarchy; compiler-backed daslang MCP remains the
   authority for language semantics.

## Mandatory verification for changed .das files

- `daslang_compile_check`
- `daslang_lint`
- `daslang_format_file` (for project files, not disposable scratch files)
- focused `daslang_run_test` / `daslang_run_script` when behavior changed
- use `daslang_aot` / AOT-specific skill when the affected surface requires it

## MCP routing

Use compiler/introspection tools before shell grep when they answer the question:

- diagnostics: `daslang_compile_check`
- symbols/types: `daslang_find_symbol`, `daslang_list_functions`, `daslang_list_types`,
  `daslang_list_module_api`, `daslang_list_modules`, `daslang_describe_type`, `daslang_type_of`
- navigation: `daslang_goto_definition`, `daslang_find_references`, `daslang_list_requires`
- compiler state: `daslang_ast_dump`, `daslang_program_log`, `daslang_eval_expression`
- structural search: `daslang_grep_usage`, `daslang_outline`
- code quality: `daslang_lint`, `daslang_format_file`, `daslang_convert_to_gen2`
- execution/testing/AOT: `daslang_run_script`, `daslang_run_test`, `daslang_aot`
- C++ side: `daslang_cpp_grep_usage`, `daslang_cpp_find_symbol`, `daslang_cpp_outline`,
  `daslang_cpp_goto_definition`, `daslang_cpp_compile_check`, `daslang_cpp_build_info`,
  `daslang_cpp_format_file`, `daslang_cpp_status`
- duplicates: `daslang_export_corpus`, `daslang_detect_duplicates`, `daslang_judge_duplicates`,
  `daslang_find_dupe`
- live: `daslang_live_launch`, `daslang_live_status`, `daslang_live_error`,
  `daslang_live_reload`, `daslang_live_pause`, `daslang_live_command`,
  `daslang_live_commands`, `daslang_live_shutdown`

`daslang_shutdown` shuts down the MCP server and should not be used during ordinary work.

## Task-specific skills

The OpenCode bundle exposes repo skills under hyphenated names. Use only those relevant to the task;
do not preload all of them. Important examples:

- `project-overview`, `build-and-debug`, `mcp-tools`
- `das-formatting`, `writing-tests`, `writing-cpp-tests`, `writing-benchmarks`
- `cpp-integration`, `daslib-modules`, `das-macros`, `daspkg`
- `aot-testing`, `aot-hash-desync-debugging`
- `daslang-live`, `daslang-lsp`
- `memory-leak-detection`, `jobque-debugging`
- `detect-dupe`, `find-dupe`
- `make-pr`, `preflight`, `babysit`

Canonical task-skill sources live in `skills/<underscore_name>.md` or `skills/internal/<underscore_name>.md`.
Each OpenCode skill adapter checks those repo-version sources first and keeps the bundled body only as an offline fallback.

## Specialized subagents

OpenCode-native project subagents are installed under `.opencode/agents/`:

- `dragon` — audit changed rule documents; findings only
- `flashlight` — identify passages that genuinely need human judgment
- `placement-auditor` — audit the placement block of one rule document
- `review-md-auditor` — audit a diff against one folder-scoped REVIEW.md
- `style-hygiene-auditor` — audit new code against comment/naming/shape hygiene
- `tdd-auditor` — audit branch-test discipline; may edit when a concrete TDD fix is needed

Delegate these via OpenCode's subagent/task mechanism when their scope matches.

## Worktrees / cross-tree safety

Treat a `CROSS-TREE WARNING` from MCP/LSP as a correctness failure. A tool rooted in a different
worktree can use stale module sources or compiled bindings. Start OpenCode in the target worktree and
bootstrap its MCP assets with `utils/mcp/setup.das` when necessary.

## Credential-dependent integrations

- Context7 is configured as a remote MCP and works without a key at basic limits.
- GitHub MCP is enabled by the `opencode-daslang` launcher only when
  `GITHUB_PERSONAL_ACCESS_TOKEN` is set.
- `judge_duplicates` / `find_dupe` require the repository `utils/find-dupe/` runtime and
  `ANTHROPIC_API_KEY` when they actually call the external judge.
- dasHerd MCP is enabled by the launcher only when `DASHERD_SESSION_ID` is present; the full
  dasHerd runtime lives in the repository.

---
name: daslang
description: "Daslang language reference and coding guidance for writing, reviewing, refactoring, debugging, or understanding .das files."
compatibility: "OpenCode 1.x+; daslang gen2"
---

# Daslang language skill — OpenCode adapter

Use this skill for any substantial `.das` language task.

## Authoritative source

If `skills/daslang/SKILL.md` exists, read it first. It is the authoritative,
repo-version-matched language reference. Follow its `references/` links on demand instead of
loading every reference up front.

The bundled `references/*.md` files are routing/fallback notes for restored setups where the
full repository skill bundle is temporarily unavailable.

## OpenCode tool policy

Prefer compiler-backed MCP over guesswork or shell parsing:

- `daslang_compile_check` for diagnostics
- `daslang_find_symbol`, `daslang_goto_definition`, `daslang_find_references` for navigation
- `daslang_type_of`, `daslang_describe_type`, `daslang_list_module_api` for type/API questions
- `daslang_ast_dump` / `daslang_program_log` for compiler-expansion questions
- `daslang_lint` and `daslang_format_file` for changed `.das` files
- `daslang_run_test` / `daslang_run_script` for verification
- `daslang_aot` for AOT generation
- `daslang_grep_usage` / `daslang_outline` for parse-aware structural search when ast-grep is available

The OpenCode LSP is complementary: diagnostics are automatic; when the launcher enables the
experimental `lsp` tool, use it for hover/definition/references/call hierarchy when convenient.

## High-frequency language rules

- New code uses gen2 syntax; conditions are `bool` (no truthiness).
- No implicit value conversions; cast deliberately.
- `let` produces a const handle; `var` is mutable. Const flows through reachable data.
- `=` copies copyable values, `<-` moves ownership, `:=` deep-clones.
- Strings are immutable; interpolation is `"{expr}"`.
- Use safe lookup (`t?[key] ?? default`) when a table read must not insert.
- `panic` is fatal; model recoverable failures as values.
- Format every changed project `.das` file and lint before claiming completion.

## Reference routing

- `references/types.md`
- `references/functions.md`
- `references/structs-and-classes.md`
- `references/closures.md`
- `references/memory.md`
- `references/generics.md`
- `references/macros.md`
- `references/modules-and-stdlib.md`
- `references/strings.md`
- `references/files-and-paths.md`
- `references/json.md`
- `references/queries.md`
- `references/cli-and-config.md`

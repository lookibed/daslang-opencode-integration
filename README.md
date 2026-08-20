# OpenCode integration for daslang

Project-local OpenCode integration for a full [daslang](https://github.com/GaijinEntertainment/daScript) checkout. It adds OpenCode-native MCP, LSP, skills, agents and a safe launcher without storing credentials or build artefacts.

## Quick install (WSL2 / Ubuntu)

```bash
git clone https://github.com/<your-user>/daslang-opencode-integration.git
cd daslang-opencode-integration
DAS_ROOT=/root/daScript ./restore.sh
source ~/.nvm/nvm.sh && nvm use default
"$DAS_ROOT/.opencode/bin/bootstrap-parse-tools"
"$DAS_ROOT/.opencode/validate.py"
opencode-daslang
```

`/root/daScript` must be a full checkout with a runnable `daslang` compiler.

What was fixed
--------------
- daScript/daslang config, supplemental rules, skills and agents are project-local (`daslang/opencode.json`, `daslang/.opencode/`), not globally injected into unrelated OpenCode sessions.
- Skills use canonical lowercase-hyphen directory/name pairs; invalid YAML descriptions were repaired.
- 49 repository task skills were retained and an OpenCode-native `daslang` language skill adapter was added (50 total).
- Claude-specific MCP/ToolSearch syntax in bundled skill bodies was converted to OpenCode-native direct tool names.
- Seven OpenCode agent definitions are included: six upstream-equivalent subagents plus a daslang primary agent.
- MCP is native OpenCode config: daslang always enabled; Context7 enabled; GitHub and dasHerd configured but safely disabled until runtime prerequisites exist.
- LSP is native OpenCode config. `opencode-daslang` enables OpenCode's experimental native LSP tool.
- Platform ast-grep configs and a parse-tool bootstrap helper are included.
- Unused npm `node_modules` and duplicate empty `opencode.jsonc` were removed.
- `restore.sh` preserves upstream `AGENTS.md`, the user global OpenCode config, existing repo MCP/LSP files, and the checkout compiler; `validate.py` provides reproducible validation.

Important runtime model
-----------------------
This is an OpenCode integration/overlay for a FULL daScript checkout at `/root/daScript`.
It deliberately does not copy the whole repository. MCP/LSP fallback snapshots from the user's backup are included; the broken non-self-contained compiler binary from the original backup is deliberately not installed;
repo-version-specific language references, find-dupe, dasHerd and tree-sitter build products are expected from the full checkout.

The repository `modules/` directory was not inspected or bundled, including dasLLAMA.

Install
-------
1. Put/clone the full daScript repository at `/root/daScript` (or set `DAS_ROOT`). Project MCP/LSP paths are workspace-relative, so the installed project config is portable.
2. From this unpacked bundle run:

       ./validate.py
       ./restore.sh
       "$DAS_ROOT/.opencode/bin/bootstrap-parse-tools"
       "$DAS_ROOT/.opencode/validate.py"

3. Ensure `$HOME/.local/bin` is on PATH.
4. Start OpenCode for daslang work with:

       opencode-daslang

   Running plain `opencode` from the repository root works when `./bin/daslang` is a valid build. The launcher is recommended: it rejects broken compiler binaries, probes standard build locations, enables the experimental native LSP tool, and conditionally activates credential/session MCPs.

Optional integrations
---------------------
- `GITHUB_PERSONAL_ACCESS_TOKEN`: launcher enables GitHub MCP.
- `CONTEXT7_API_KEY`: optional authenticated Context7 access; Context7 is usable without it at provider basic limits.
- `DASHERD_SESSION_ID` (+ the rest of the dasHerd session environment): launcher enables dasHerd MCP.
- `ANTHROPIC_API_KEY`: needed only for the external AI judge behind find-dupe/judge_duplicates.

Validation notes
----------------
`validate.py --bundle ./daslang/.opencode --root ./daslang` validates the archive structure itself.
The compact-bundle validation passes structurally with all 50 skills, 7 agents, and all 43 MCP registrations. Warnings about a compiler, find-dupe, dasHerd, the full upstream language skill, `sg`, or the tree-sitter shared library are expected
when validating the compact bundle rather than an installed full repository. They become real capability checks after restore.

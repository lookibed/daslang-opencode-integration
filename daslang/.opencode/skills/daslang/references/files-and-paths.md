# Files and paths

Authoritative reference: `skills/daslang/references/files-and-paths.md`.

If that file exists, read it and treat it as canonical for the checked-out daslang revision.
This adapter intentionally does not duplicate the full reference so it cannot silently drift
from the compiler version. Scope: fio helpers, path handling, directory walking, subprocesses, and globbing.

If the authoritative file is unavailable, use `daslang_compile_check`, `daslang_eval_expression`,
`daslang_describe_type`, and `daslang_list_module_api` to verify uncertain syntax or semantics
instead of guessing.

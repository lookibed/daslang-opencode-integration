# Memory and lifetime

Authoritative reference: `skills/daslang/references/memory.md`.

If that file exists, read it and treat it as canonical for the checked-out daslang revision.
This adapter intentionally does not duplicate the full reference so it cannot silently drift
from the compiler version. Scope: Const propagation, copy/move/clone, finalization, inscope, delete, contexts, threading, and unsafe operations.

If the authoritative file is unavailable, use `daslang_compile_check`, `daslang_eval_expression`,
`daslang_describe_type`, and `daslang_list_module_api` to verify uncertain syntax or semantics
instead of guessing.

# Structs and classes

Authoritative reference: `skills/daslang/references/structs-and-classes.md`.

If that file exists, read it and treat it as canonical for the checked-out daslang revision.
This adapter intentionally does not duplicate the full reference so it cannot silently drift
from the compiler version. Scope: Initialization, inheritance, virtual/sealed/static behavior, and runtime type checks.

If the authoritative file is unavailable, use `daslang_compile_check`, `daslang_eval_expression`,
`daslang_describe_type`, and `daslang_list_module_api` to verify uncertain syntax or semantics
instead of guessing.

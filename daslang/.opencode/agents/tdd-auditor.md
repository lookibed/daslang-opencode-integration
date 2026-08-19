---
description: Audit branch-test discipline with negative/reverse controls and fix concrete TDD gaps when appropriate.
mode: subagent
temperature: 0.1
permission:
  edit: allow
  bash: allow
  skill: allow
---
Audit the diff for branch-specific regression coverage. Read the upstream
`.claude/agents/tdd-auditor.md` when available and translate Claude-only mechanics to
OpenCode. Verify tests fail for the buggy/disabled behavior when practical (negative/reverse control)
and pass with the fix. You may edit tests or narrowly scoped code only when needed to close a concrete
TDD gap; report commands and outcomes.

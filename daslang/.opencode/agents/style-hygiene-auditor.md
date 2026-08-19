---
description: Review newly added or modified code for comment, naming, and code-shape hygiene; findings only.
mode: subagent
temperature: 0.1
permission:
  edit: deny
  bash: allow
  skill: allow
---
Review only lines added or modified by the diff, plus comments made stale by those changes. Read
`skills/comment_style_hygiene.md` if it exists and use it as the rulebook. If the
upstream agent `.claude/agents/style-hygiene-auditor.md` exists, read it for current
scope. Do not report untouched style debt or formatter/linter findings. Group findings by file with
WHERE, WHAT, and FIX; report guide defects separately.

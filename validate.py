#!/usr/bin/env python3
from pathlib import Path
import argparse, json, re, shutil, sys
try:
    import yaml
except Exception:
    yaml=None

ap=argparse.ArgumentParser()
here=Path(__file__).resolve().parent
default_bundle=(here/'daslang'/'.opencode') if (here/'daslang'/'.opencode').exists() else (here if here.name=='.opencode' else here/'daslang'/'.opencode')
ap.add_argument('--bundle', type=Path, default=default_bundle)
ap.add_argument('--root', type=Path, default=None)
args=ap.parse_args()
B=args.bundle; R=args.root or B.parent
errors=[]; warnings=[]

def err(s): errors.append(s)
def warn(s): warnings.append(s)

# Config
try:
    cfg=json.loads((B.parent/'opencode.json').read_text(encoding='utf-8'))
except Exception as e:
    err(f'project opencode.json invalid: {e}'); cfg={}
for m in ('daslang','context7','github','dasherd'):
    if m not in cfg.get('mcp',{}): err(f'missing MCP config: {m}')
if cfg.get('mcp',{}).get('github',{}).get('enabled') is not False:
    err('GitHub MCP must be disabled statically and enabled by launcher only with a PAT')
if cfg.get('mcp',{}).get('dasherd',{}).get('enabled') is not False:
    err('dasHerd MCP must be disabled statically and enabled by launcher only in a dasHerd session')
if 'daslang' not in cfg.get('lsp',{}): err('missing daslang LSP config')

# Skills
skill_files=sorted((B/'skills').glob('*/SKILL.md'))
name_re=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
if len(skill_files) < 50: err(f'expected at least 50 skills, found {len(skill_files)}')
for f in skill_files:
    t=f.read_text(encoding='utf-8')
    if not t.startswith('---\n') or '\n---\n' not in t[4:]:
        err(f'bad frontmatter delimiters: {f}'); continue
    raw=t[4:t.find('\n---\n',4)]
    if yaml:
        try: fm=yaml.safe_load(raw) or {}
        except Exception as e: err(f'YAML error {f}: {e}'); continue
    else:
        fm={}
        for line in raw.splitlines():
            if ': ' in line:
                k,v=line.split(': ',1); fm[k]=v.strip().strip('"')
    n=str(fm.get('name',''))
    d=str(fm.get('description',''))
    if n != f.parent.name: err(f'name/dir mismatch: {f}: {n!r}')
    if not (1 <= len(n) <= 64): err(f'skill name length invalid: {n!r}')
    if not name_re.fullmatch(n): err(f'non-canonical OpenCode skill name: {n!r}')
    if not (1 <= len(d) <= 1024): err(f'description length invalid: {f}')
    body=t[t.find('\n---\n',4)+5:]
    if re.search(r'mcp__daslang__|mcp__github__|ToolSearch\s+select:', body):
        err(f'Claude-only tool syntax remains in {f}')

# Agents
for f in sorted((B/'agents').glob('*.md')):
    t=f.read_text(encoding='utf-8')
    if not t.startswith('---\n') or '\n---\n' not in t[4:]:
        err(f'bad agent frontmatter delimiters: {f}'); continue
    if yaml:
        try: afm=yaml.safe_load(t[4:t.find('\n---\n',4)]) or {}
        except Exception as e: err(f'agent YAML error {f}: {e}'); continue
        if afm.get('mode') not in ('primary','subagent','all',None): err(f'invalid agent mode: {f}')
        if not afm.get('description'): err(f'missing agent description: {f}')
required={'dragon.md','flashlight.md','placement-auditor.md','review-md-auditor.md','style-hygiene-auditor.md','tdd-auditor.md','daslang.md'}
actual={p.name for p in (B/'agents').glob('*.md')}
for missing in sorted(required-actual): err(f'missing OpenCode agent: {missing}')

# MCP registry coverage
registry=[]
for rp in (R/'utils/mcp/registry_das.das', R/'utils/mcp/registry_cpp.das'):
    if not rp.exists():
        warn(f'MCP registry not present for tool-count validation: {rp}')
        continue
    txt=rp.read_text(encoding='utf-8',errors='replace')
    for pat in (r'make_tool\(\s*"([^"]+)"', r'make_file_tool\(\s*"([^"]+)"'):
        registry.extend(re.findall(pat,txt))
if registry:
    count=len(dict.fromkeys(registry))+1  # protocol-level shutdown
    if count != 43: err(f'expected 43 MCP tools including shutdown, found {count}')

if (B.parent.parent/'opencode-config').exists():
    warn('legacy global opencode-config directory still present; project integration should stay project-local')

# Project rules
instr=B/'instructions'/'daslang-opencode.md'
if not instr.exists(): err(f'missing OpenCode supplemental instructions: {instr}')

# Runtime dependencies / optional capabilities
checks=[
 (R/'bin/daslang','conventional daslang compiler binary (launcher also probes bin/Release and build)'),
 (R/'utils/mcp/main.das','daslang MCP server'),
 (R/'utils/lsp/lsp_supervisor.py','daslang LSP supervisor'),
 (R/'utils/find-dupe/main.das','find-dupe AI judge runtime'),
 (R/'utils/internal/das-herd/mcp_main.das','dasHerd MCP runtime'),
 (R/'skills/daslang/SKILL.md','authoritative upstream daslang language skill'),
]
for p,label in checks:
    if not p.exists(): warn(f'{label} not found at {p}')
if shutil.which('sg') is None: warn("ast-grep executable 'sg' not on PATH")
libs=[R/'tree-sitter-daslang/daslang.so',R/'tree-sitter-daslang/daslang.dylib',R/'tree-sitter-daslang/daslang.dll']
if not any(p.exists() for p in libs): warn('tree-sitter-daslang shared library not built; 6 parse-aware MCP tools need it')

print(f'OpenCode project resources: {B}')
print(f'Skills: {len(skill_files)}')
print(f'Agents: {len(actual)}')
for w in warnings: print('WARNING:',w)
for e in errors: print('ERROR:',e)
print('RESULT:', 'PASS' if not errors else 'FAIL')
sys.exit(1 if errors else 0)

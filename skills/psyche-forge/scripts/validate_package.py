#!/usr/bin/env python3
"""Validate packaged structure and local references, without installing or running anything."""
import json
import re
from pathlib import Path

SKILL=Path(__file__).resolve().parents[1]
ROOT=SKILL.parents[1]

def validate():
    errors=[]
    text=(SKILL/'SKILL.md').read_text()
    front=text.split('---',2)[1] if text.startswith('---\n') else ''
    m=re.search(r'^name: ([a-z0-9-]+)$',front,re.M)
    if not m or m.group(1)!=SKILL.name or len(m.group(1))>64: errors.append('invalid skill name')
    m=re.search(r'^description: (.+)$',front,re.M)
    if not m or not 1<=len(m.group(1))<=1024: errors.append('invalid description')
    if 'https://github.com/psyche-silent/psyche-silent-forge' not in text or 'psyche.silent' not in text: errors.append('attribution missing')
    if 'https://github.com/psyche-silent/psyche-silent-forge' not in (ROOT/'README.md').read_text(): errors.append('attribution missing from README')
    manifest=json.loads((ROOT/'.claude-plugin/plugin.json').read_text())
    if manifest['name']!=SKILL.name or manifest['author']['name']!='psyche.silent': errors.append('manifest mismatch')
    for f in ROOT.rglob('*.md'):
        if f.name=='legacy-520.md': continue # historical example links not active references
        for href in re.findall(r'\]\(([^)\s]+)\)',f.read_text()):
            if '://' in href or href.startswith('#'): continue
            target=(f.parent/href.split('#',1)[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists(): errors.append(f'broken link {f.relative_to(ROOT)}: {href}')
    controls=json.loads((SKILL/'assets/controls.json').read_text())['controls']
    ids=[c['id'] for c in controls]
    if ids!=[f'L{i:03}' for i in range(1,521)]+[f'F{i:03}' for i in range(1,41)]: errors.append('control ID coverage mismatch')
    actual=re.findall(r'^- \*\*#(\d{3}) \[P[012]\]\*\*',(SKILL/'references/legacy-520.md').read_text(),re.M)
    if actual!=[f'{i:03}' for i in range(1,521)]: errors.append('legacy checklist mismatch')
    for i in range(1,20):
        if len(list((SKILL/'references').glob(f'{i:02}-*.md')))!=1: errors.append(f'reference {i} missing/duplicate')
    for f in ROOT.rglob('*.json'): json.loads(f.read_text())
    return errors

if __name__=='__main__':
    errors=validate()
    if errors:
        print('\n'.join(errors)); raise SystemExit(1)
    print('Package validation PASS: 560 controls, 19 playbooks, manifest and local links.')

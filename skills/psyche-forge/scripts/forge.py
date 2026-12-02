#!/usr/bin/env python3
"""Offline scenario planner and evidence ledger. No network or subprocesses."""
import argparse
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = ('LOCAL', 'STAGING', 'RELEASE_REVIEW', 'AUTHORISED_LIVE')
STATUSES = {'NOT_RUN', 'PASS', 'FAIL', 'NA', 'DEFERRED'}


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, obj):
    # Refuse overwrite of existing evidence.
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write('\n')


def registry():
    return read(ROOT / 'assets/controls.json')['controls']


def plan(manifest, cap=500, candidate_cap=20000):
    if not isinstance(cap, int) or not 1 <= cap <= 10000:
        raise ValueError('cap must be 1..10000')
    operations = manifest['operations']
    if not isinstance(operations, list) or not operations or len(operations) > 1000:
        raise ValueError('provide 1..1000 operations')
    seen, output = set(), []
    for op in operations:
        oid = op['id']
        if not isinstance(oid, str) or not oid.strip() or oid in seen:
            raise ValueError('operation IDs must be unique nonempty strings')
        seen.add(oid)
        if not all(isinstance(op.get(k), str) and op[k].strip() for k in ('method','path','policy','oracle')):
            raise ValueError(f'{oid}: method, path, policy and oracle required')
        dims = op['dimensions']
        if not isinstance(dims, list) or not 1 <= len(dims) <= 24:
            raise ValueError(f'{oid}: 1..24 dimensions required')
        names, values, baseline = [], [], []
        for d in dims:
            name, vals, base = d['name'], d['values'], d['baseline']
            if not isinstance(name, str) or not name or name in names or not isinstance(vals,list) or not 1 <= len(vals) <= 50 or not all(isinstance(v,str) and v for v in vals) or len(set(vals)) != len(vals) or base not in vals:
                raise ValueError(f'{oid}: invalid dimension {name}')
            names.append(name); values.append(vals); baseline.append(base)
        baseline = tuple(baseline)
        rows, row_set = [], set()
        def add(row, kind):
            if row in row_set: return
            if len(rows) >= cap: raise ValueError(f'{oid}: cap too small for required/pairwise coverage; raise cap or split dimensions')
            row_set.add(row); rows.append((row, kind))
        add(baseline, 'baseline')
        for i, vals in enumerate(values):
            for val in vals:
                row = list(baseline); row[i] = val; add(tuple(row), 'single-dimension')
        for case in op.get('high_risk', []):
            if not isinstance(case, dict) or set(case) != set(names) or any(case[n] not in vals for n, vals in zip(names,values)):
                raise ValueError(f'{oid}: high-risk case must specify valid values for all dimensions')
            add(tuple(case[n] for n in names), 'high-risk')
        # Pairwise coverage through bounded baseline-anchored combinations.
        # Greedy selection of candidate rows covers uncovered pairs without a Cartesian explosion.
        total_pairs = sum(len(values[i])*len(values[j]) for i,j in itertools.combinations(range(len(names)),2))
        if total_pairs > candidate_cap:
            raise ValueError(f'{oid}: pair budget exceeded; split dimensions into coherent groups')
        def pairs(row):
            return {(i,row[i],j,row[j]) for i,j in itertools.combinations(range(len(row)),2)}
        covered=set().union(*(pairs(row) for row,_ in rows))
        all_pairs={(i,a,j,b) for i,j in itertools.combinations(range(len(names)),2) for a in values[i] for b in values[j]}
        # Each iteration fills one row to cover as many uncovered pairs as possible. Deterministic tie-breaking.
        missing=all_pairs-covered
        while missing:
            i,a,j,b=min(missing)
            row={i:a,j:b}
            for k, vals in enumerate(values):
                if k in row: continue
                def score(v):
                    return sum((min(k,p),v if k<p else q,max(k,p),q if k<p else v) in missing for p,q in row.items())
                row[k]=max(vals,key=score)
            result=tuple(row[k] for k in range(len(names)))
            add(result,'pairwise'); missing-=pairs(result)
        output.append({'operation_id':oid,'method':op['method'],'path':op['path'],'policy':op['policy'],'oracle':op['oracle'],'pairwise_partitions_covered':total_pairs,'cases':[{'id':f'{oid}:{i:04}','kind':kind,'partitions':dict(zip(names,row)),'expected':'DEFINE_FROM_CONTRACT','status':'NOT_RUN'} for i,(row,kind) in enumerate(rows,1)]})
    return {'status':'PLAN_ONLY','warning':'No requests executed. Review infeasible combinations and define case-specific expected results before testing.','operations':output}


def ledger(mode):
    if mode not in MODES: raise ValueError('invalid mode')
    return {'mode':mode,'scope':'','owner':'','controls':[{'id':c['id'],'severity':c['severity'],'status':'NOT_RUN','evidence':[],'reason':'','next_action':'','environment':'','timestamp':'','risk_acceptance':''} for c in registry()]}


def gate(data):
    if data.get('mode') not in MODES: raise ValueError('invalid mode')
    if not isinstance(data.get('scope'),str) or not data['scope'].strip(): raise ValueError('scope is required')
    if not isinstance(data.get('owner'),str) or not data['owner'].strip(): raise ValueError('owner is required')
    expected={c['id']:c for c in registry()}; entries=data['controls']; ids=[c['id'] for c in entries]
    if len(ids)!=len(set(ids)) or set(ids)!=set(expected): raise ValueError('missing, duplicate or unknown controls')
    blocked=[]; deferred=[]; p2=[]; counts={s:0 for s in sorted(STATUSES)}
    for c in entries:
        cid,status=c['id'],c['status']; severity=expected[cid]['severity']
        if c['severity']!=severity or status not in STATUSES: raise ValueError(f'{cid}: invalid severity/status')
        counts[status]+=1
        def present(key): return isinstance(c.get(key),str) and bool(c[key].strip())
        if status=='PASS' and (not isinstance(c.get('evidence'),list) or not c['evidence'] or not all(isinstance(x,str) and x.strip() for x in c['evidence']) or not present('environment') or not present('timestamp')):
            raise ValueError(f'{cid}: PASS needs evidence, environment and timestamp')
        if status in ('NA','DEFERRED','FAIL') and not present('reason'): raise ValueError(f'{cid}: {status} needs reason')
        if status=='DEFERRED' and not present('next_action'): raise ValueError(f'{cid}: deferred needs next action')
        if status=='DEFERRED': deferred.append(cid)
        if severity in ('P0','P1') and status not in ('PASS','NA'):
            # Local deferral is accepted only when explicitly reviewed as a release-only control.
            if not (data['mode']=='LOCAL' and status=='DEFERRED' and c.get('release_only') is True): blocked.append(cid)
        if severity=='P2' and status not in ('PASS','NA'):
            p2.append(cid)
            if data['mode']!='LOCAL' and not present('risk_acceptance'): blocked.append(cid)
    if counts['PASS']==0: blocked.append('NO_PASS_EVIDENCE')
    if blocked: verdict='INCOMPLETE_OR_BLOCKED'
    elif data['mode']=='LOCAL': verdict='LOCAL_COMPLETE_WITH_DEFERRALS' if deferred or p2 else 'LOCAL_COMPLETE'
    elif data['mode']=='STAGING': verdict='STAGING_EVIDENCE_COMPLETE'
    else: verdict='RELEASE_LEDGER_ACCEPTABLE'
    return {'verdict':verdict,'counts':counts,'blocked':blocked,'deferred':deferred,'open_p2':p2,'warning':'Mechanical evidence-field check only. Verify applicability, evidence authenticity, risk acceptance and release permission independently.'}


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    a=sub.add_parser('scenarios'); a.add_argument('manifest'); a.add_argument('--out',required=True); a.add_argument('--cap',type=int,default=500)
    a=sub.add_parser('ledger'); a.add_argument('--mode',choices=MODES,default='LOCAL'); a.add_argument('--out',required=True)
    a=sub.add_parser('gate'); a.add_argument('ledger')
    args=p.parse_args()
    try:
        if args.command=='scenarios': write(args.out,plan(read(args.manifest),args.cap))
        elif args.command=='ledger': write(args.out,ledger(args.mode))
        else:
            result=gate(read(args.ledger)); print(json.dumps(result,indent=2)); return int(bool(result['blocked']))
    except (ValueError,KeyError,TypeError,OSError) as e:
        p.exit(2,f'Error: {e}\n')
    return 0


if __name__=='__main__': raise SystemExit(main())

"""Second derivation of the expected results, written from NSC specification v0.4 section 13.
It covers only what these two contracts use and refuses the rest. It is a check on the fixtures, not the Executor."""
import csv, io, json, sys, hashlib, pathlib
from decimal import Decimal
D = pathlib.Path(__file__).parent
class N(str): pass            # a JSON number, kept as written
MISSING = object()
def load(c):
    art = c['source']['artifacts'][0]; raw = (D/art['name']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == art['sha256'], 'digest'
    t = raw.decode('utf-8')
    if art['name'].endswith('.csv'): return list(csv.DictReader(io.StringIO(t, newline='')))
    return json.loads(t, parse_int=N, parse_float=N)
def ptr(v, p):
    for k in p.split('/')[1:]:
        if isinstance(v, dict) and k in v: v = v[k]
        else: return MISSING
    return v
def ops(v, norm):             # -> [(position, value)]
    if not norm: return [(i, x) for i, x in enumerate(v)] if isinstance(v, list) else [(0, v)]
    assert [o['operation'] for o in norm] == ['split', 'trim'], 'unsupported'
    return [(i, x.strip()) for i, x in enumerate(v.split(norm[0]['separator']))]
def num(s): d = Decimal(s); return str(int(d)) if d == d.to_integral() else str(d.normalize())
def state(a, m):
    loc = a['source']['locator']; v = m.get(loc['expression'], MISSING) if loc['language'] == 'column' else ptr(m, loc['expression'])
    kind = 'missing' if v is MISSING else 'null' if v is None else 'emptyString' if v == '' else 'emptyArray' if v == [] else None
    if kind and a['absence'][kind] != 'preserve': return a['absence'][kind], []
    vs = ops(v, a.get('normalization'))
    if not kind: vs = [x for x in vs if x[1] != '']
    return ([str(x) for _, x in vs], vs) if vs else ('no-value', [])
def run(name):
    c = json.loads((D/f'{name}.contract.json').read_text()); src = load(c)
    ents = {e['id']: e for e in c['entities']}; matches = {e: [] for e in ents}; roots = {}
    for k in c['collections']:
        x = k['locator']['expression']
        if 'parent' in k:
            for at, m in roots[k['parent']]:
                v = ptr(m, x)
                if v in (MISSING, None, '', []): continue
                matches[k['entity']] += [(f'{at} part {i}', s) for i, s in ops(v, k['normalization']) if s != '']
            continue
        if x == '*': got = [(f'row {i}', r) for i, r in enumerate(src, 1)]
        else:
            rest = x[len('$.visits[*]'):].replace('.', '/')
            got = [(f'/visits/{i}{rest}', ptr(v, rest)) for i, v in enumerate(src['visits'])]
            got = [g for g in got if g[1] is not None and g[1] is not MISSING]
        roots[k['id']] = got; matches[k['entity']] += got
    out = dict(counts={}, records={}, rejected=[], collisions=[], references=[]); pend = []
    for eid, e in ents.items():
        recs, rej = {}, []; comp = e['identity']['components']
        for at, m in matches[eid]:
            st = {a['id']: state(a, m) for a in e['attributes'] if 'source' in a}
            for a in e['attributes']:
                if 'match' in a['value']:
                    parts = [st[p['attribute']][0] for p in a['value']['match']]
                    key = None if any(isinstance(p, str) for p in parts) else json.dumps([p[0] for p in parts], separators=(',', ':'))
                    st[a['id']] = ([key], [(0, key)]) if key else ('no-value', [])
            vals = [st[q][0] for q in comp]
            if any(isinstance(v, str) or len(v) != 1 for v in vals): rej.append((at, 'no identifier')); continue
            ident = json.dumps([v[0] for v in vals], separators=(',', ':'), ensure_ascii=False) if e['identity']['strategy'] == 'composite' else vals[0][0]
            recs.setdefault(ident, []).append((at, st))
        kinds = {a['id']: a['value']['kind'] for a in e['attributes']}
        for ident, obs in list(recs.items()):
            bad = []
            for a in kinds:
                seen = [o[1][a][0] for o in obs if o[1][a][0] != 'no-observation']
                norm = {json.dumps([num(v) for v in s] if kinds[a] in ('decimal', 'integer') and isinstance(s, list) else s) for s in seen}
                if len(norm) > 1: bad.append(a.split('.')[1])
            if bad:
                pol = e['identity']['collisionPolicy']
                out['collisions'].append(dict(entity=eid, identifier=ident, policy=pol, observations=len(obs), attributes=bad))
                if pol == 'error': rej += [(o[0], 'collision under error') for o in obs]; del recs[ident]
        order = [m[0] for m in matches[eid]]; rej.sort(key=lambda r: order.index(r[0]))
        out['rejected'] += [dict(entity=eid, at=a, reason=r) for a, r in rej]
        n = sum(map(len, recs.values()))
        out['counts'][eid] = dict(matches=len(order), observations=n, rejected=len(rej), records=len(recs), repeatedObservations=n-len(recs))
        out['records'][eid] = {i: [dict(at=o[0], states={a.split('.')[1]: s[0] for a, s in o[1].items()}) for o in obs] for i, obs in recs.items()}
        kept = sorted((o for obs in recs.values() for o in obs), key=lambda o: order.index(o[0]))
        pend += [(o[0], a, i, k) for o in kept for a in e['attributes'] if a['value']['kind'] == 'reference' for i, k in o[1][a['id']][1]]
    for at, a, i, k in pend:
        out['references'].append({'from': at, 'attribute': a['id'], 'position': i, 'key': str(k), 'resolved': str(k) in out['records'][a['value']['targetEntity']]})
    return out
if __name__ == '__main__':
    ok = True
    for name in ('readings', 'survey'):
        got, want = run(name), json.loads((D/f'{name}.expected.json').read_text())
        for part in want:
            same = got[part] == want[part]; ok &= same
            print(name, part, 'same' if same else f'DIFFERENT\n  derived  {json.dumps(got[part])}\n  expected {json.dumps(want[part])}')
    sys.exit(not ok)

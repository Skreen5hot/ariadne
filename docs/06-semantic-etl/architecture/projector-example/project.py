"""Worked example for the projection standard, draft 4. Not the Projector: it covers only what this example uses.
It reads the Executor's result (derived here by check.py) and a mapping, and writes the outputs the standard defines."""
import hashlib, json, pathlib, uuid, sys
D = pathlib.Path(__file__).resolve().parent; F = D.parent/'executor-fixtures'; sys.path.insert(0, str(F))
import check
NS = 'https://example.org/semantic-etl/'
P = {'cco:': 'https://www.commoncoreontologies.org/', 'obo:': 'http://purl.obolibrary.org/obo/'}
RDF, RDFS, OWL, XSD = 'http://www.w3.org/1999/02/22-rdf-syntax-ns#', 'http://www.w3.org/2000/01/rdf-schema#', 'http://www.w3.org/2002/07/owl#', 'http://www.w3.org/2001/XMLSchema#'
ROLE = {'designates': 'cco:ont00001916', 'describes': 'cco:ont00001982', 'prescribes': 'cco:ont00001942'}
TYPED = {'integer': 'integer', 'decimal': 'decimal', 'boolean': 'boolean', 'date': 'date', 'time': 'time', 'datetime': 'dateTime'}
VERSION = 'projection-standard/draft-4'
J = lambda v: json.dumps(v, separators=(',', ':'), ensure_ascii=False, sort_keys=True)  # RFC 8785 for what occurs here
sha = lambda b: hashlib.sha256(b).hexdigest()
def full(c): return next(v + c[len(k):] for k, v in P.items() if c.startswith(k))
def mint(*parts):
    where = 'p' if parts[0].startswith('property') else 'graph' if parts[0] in ('graph', 'vocabulary') else 'id'
    return f"{NS}{where}/{uuid.uuid5(uuid.uuid5(uuid.NAMESPACE_URL, NS), J(parts))}"
def lit(v, dt=None):
    e = ''.join({'\\': '\\\\', '"': '\\"', '\n': '\\n', '\r': '\\r'}.get(c) or (f'\\u{ord(c):04X}' if c < ' ' or c == '\x7f' else c) for c in v)
    return f'"{e}"' + (f'^^<{XSD}{dt}>' if dt else '')
def build(name, mapping_file):
    raw = (D/mapping_file).read_bytes(); m = json.loads(raw); c = json.loads((F/f'{name}.contract.json').read_text()); r = check.run(name)
    cid, art = c['contractId'], c['source']['artifacts'][0]; assert m['contractId'] == cid, 'wrong contract'
    kinds = {a['id']: a['value']['kind'] for e in c['entities'] for a in e['attributes']}
    maps = {x['key']: x for x in m['mappings']}; cls = {t['key']: t['class'] for t in m['things']}
    cfile = sha((F/f'{name}.contract.json').read_bytes()); prov = dict(c.get('provenance', {})); prov.pop('contractSha256', None)
    csha = sha(J(c | ({'provenance': prov} if 'provenance' in c else {})).encode())  # A18: NSC 6.5's computed digest identifies the contract, the file's digest does not
    ext = sha(J([[art['id'], art['sha256']]]).encode()); rsha = sha(J(r).encode())
    col = {}; [col.setdefault(k['entity'], []).append(k['id']) for k in c['collections']]; assert all(len(v) == 1 for v in col.values())
    g = mint('graph', cid, ext, rsha, sha(raw), VERSION); vocab = mint('vocabulary', cid, csha); Q, T, R = set(), [], []
    def q(s, p, o, graph=g): Q.add(f"<{s}> <{p}> {o if o[0] == chr(34) else f'<{o}>'} <{graph}> .")
    prop = lambda k: mint('property', cid, k); as_written = lambda k: mint('property-as-written', cid, k)
    subj = lambda e, i: mint('thing', cid, e, i); rec = lambda e, at: mint('record', cid, ext, e, col[e][0], art['id'], at)
    def accepted(k, o):  # the accepted values of one field at one place, as the source wrote them
        st = o['states'][k.split('.')[1]]; return [] if isinstance(st, str) else [v for v in st if v not in maps[k]['nullEquivalents']]
    def thing(S, t, eid, o): return mint('other-thing', ext, S, t, [[k, accepted(k, o)] for k in sorted(maps) if maps[k].get('about') == t and maps[k]['owner'] == eid])
    in_record = 'https://skreen5hot.github.io/SemanticDataDictionary/ns/projection#inRecord'
    fields = [dict(entity=e['name'], key=a['id'], kind=a['value']['kind'], name=a['name'], property=prop(a['id']), several=a['value']['cardinality']['max'] != 1) for e in c['entities'] for a in e['attributes'] if a['value']['kind'] != 'reference']
    for f in fields:  # A25: the vocabulary depends on the contract alone
        for P_ in (prop(f['key']), as_written(f['key'])): q(P_, RDF+'type', OWL+'DatatypeProperty', vocab); q(P_, RDFS+'label', lit(f['name']), vocab)
        q(as_written(f['key']), RDFS+'subPropertyOf', NS+'vocab/asWritten', vocab)
    q(in_record, RDF+'type', OWL+'ObjectProperty', vocab)
    for eid, recs in r['records'].items():
        t = maps[eid]
        for ident, obs in recs.items():
            S = subj(eid, ident); q(S, RDF+'type', full(t['referentClass']))
            for o in obs:
                N = rec(eid, o['at']); q(N, RDF+'type', full(t['recordClass'])); q(N, full('cco:ont00001808'), S); T.append(dict(node=N, mapping=eid, at=o['at']))
                for short, st in o['states'].items():
                    k = next(x for x in kinds if x.split('.')[1] == short and x.split('.')[0][4:] == eid[4:]); a = maps.get(k)
                    if not a: R.append(dict(code='not-mapped', key=k, at=o['at'])); continue
                    if a['kind'] == 'reference' and not isinstance(st, str): continue
                    if isinstance(st, str): R.append(dict(code=st, key=k, at=o['at'])); continue
                    for i, v in enumerate(st):
                        if v in a['nullEquivalents']:  # A9: kept with its original text, and nothing says what it is about
                            W, V = as_written(k), mint('value', N, k, i)
                            q(V, W, lit(v)); q(V, in_record, N); T.append(dict(node=V, mapping=k, at=o['at'], position=i, value=v)); R.append(dict(code='null-equivalent', key=k, at=o['at'], position=i, value=v)); continue
                        if a['about'] is None: R.append(dict(code='undecided', key=k, at=o['at'], value=v)); continue
                        L = lit(v, TYPED.get(kinds[k]))
                        if a['about'] == 'record' and not a['iceClass']: q(N, prop(k), L); T.append(dict(node=N, mapping=k, at=o['at'], position=i, value=v)); continue
                        V = mint('value', N, k, i); q(V, prop(k), L); q(V, in_record, N); T.append(dict(node=V, mapping=k, at=o['at'], position=i, value=v))
                        if a['iceClass']: q(V, RDF+'type', full(a['iceClass']))
                        if a['about'] == 'record': continue
                        X = S if a['about'] == eid else thing(S, a['about'], eid, o)
                        q(X, RDF+'type', full(cls[a['about']])); q(V, full(ROLE[a['role']]), X)
                        if a['relation']: q(S, full(a['relation']), X); T.append(dict(subject=S, predicate=full(a['relation']), object=X, mapping=k, at=o['at'], position=i, value=v))
    who = {(e, o['at']): i for e, rs in r['records'].items() for i, ob in rs.items() for o in ob}
    for f in r['references']:
        a = maps[f['attribute']]
        if not f['resolved']: R.append(dict(code='unresolved', key=a['key'], at=f['from'], position=f['position'], value=f['key'])); continue
        S, X = subj(a['owner'], who[a['owner'], f['from']]), subj(a['target'], f['key']); q(S, full(a['relation']), X); t = dict(mapping=a['key'], at=f['from'], position=f['position'], value=f['key'])
        if a['relation'] == 'obo:BFO_0000057':
            O = mint('role', rec(a['owner'], f['from']), a['key'], f['position']); t['node'] = O
            q(O, RDF+'type', full('obo:BFO_0000023')); q(O, RDFS+'label', lit(a['name'])); q(X, full('obo:BFO_0000196'), O); q(O, full('obo:BFO_0000054'), S)
        T.append(dict(subject=S, predicate=full(a['relation']), object=X, **t))
    R += [dict(code='rejected', key=x['entity'], at=x['at'], reason=x['reason']) for x in r['rejected']]
    R += [dict(code='conflict', key=x['entity'], value=x['identifier'], fields=x['attributes']) for x in r['collisions']]
    nq = ''.join(x + '\n' for x in sorted(Q, key=lambda x: x.encode()))
    lines = lambda xs: '[' + ','.join(sorted(J(x) for x in xs)) + ']'
    trace, report = lines(T), lines(R)
    man = dict(layer='claims', standard=VERSION, contractFile=cfile, files={'graph.nq': sha(nq.encode()), 'trace.json': sha(trace.encode()), 'report.json': sha(report.encode())}, ontology='CCO 2.2, commit 0bc7d33', graph=g, vocabulary=vocab, contractId=cid, contract=csha, extract=ext, artifacts=[dict(id=art['id'], sha256=art['sha256'])], executorResult=rsha, mapping=sha(raw), sourceSystem=c['source']['system'], readAt='2026-12-31T00:00:00Z', fields=sorted(fields, key=J))
    return {'graph.nq': nq, 'trace.json': trace, 'report.json': report, 'manifest.json': J(man)}
if __name__ == '__main__':
    out = build('readings', 'mapping.json')
    for n, t in out.items():
        if '--write' in sys.argv: (D/n).write_text(t)
        else: print(n, 'same' if (D/n).read_text() == t else 'DIFFERENT')

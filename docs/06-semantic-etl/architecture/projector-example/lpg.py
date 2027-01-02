"""Worked example for the property graph part of the projection standard, draft 4. It reads Part A's files,
names for the classes and relations, and an edge list standing in for the Relational view's output.
For the example, every relation claimed in the graph is treated as accepted and current."""
import hashlib, json, pathlib, re, sys, uuid
D = pathlib.Path(__file__).resolve().parent
C, O, X = 'https://www.commoncoreontologies.org/', 'http://purl.obolibrary.org/obo/', 'http://www.w3.org/2001/XMLSchema#'
TYPE, LABEL = 'http://www.w3.org/1999/02/22-rdf-syntax-ns#type', 'http://www.w3.org/2000/01/rdf-schema#label'
CLASS = {C+'ont00000037': 'Observation', C+'ont00000569': 'Sensor', O+'BFO_0000029': 'Site'}
EDGE = {O+'BFO_0000057': 'HAS_PARTICIPANT', O+'BFO_0000171': 'LOCATED_IN'}
ABOUT, ROLES, IN = C+'ont00001808', {C+'ont00001916', C+'ont00001982', C+'ont00001942'}, 'https://skreen5hot.github.io/SemanticDataDictionary/ns/projection#inRecord'
sha = lambda b: hashlib.sha256(b).hexdigest()
J = lambda v: json.dumps(v, separators=(',', ':'), ensure_ascii=False, sort_keys=True)
def run():
    Q = []; raw_man = (D/'manifest.json').read_bytes(); man = json.loads(raw_man); msha = sha(raw_man)
    for n, h in man['files'].items(): assert sha((D/n).read_bytes()) == h, n + ' does not match the manifest'
    many = {f['property'] for f in man['fields'] if f['several']}; assert not many, 'lists are not covered by this example'
    for line in (D/'graph.nq').read_text().splitlines():
        s, p, o, g = re.fullmatch(r'<([^>]*)> <([^>]*)> (<[^>]*>|"(?:[^"\\]|\\.)*"(?:\^\^<[^>]*>)?) <([^>]*)> \.', line).groups()
        if o[0] == '<': o = (o[1:-1], None)
        else: t, dt = re.fullmatch(r'("(?:[^"\\]|\\.)*")(?:\^\^<([^>]*)>)?', o).groups(); o = (json.loads(t), dt or X+'string')
        Q.append((s, p, o, g))
    field = {s: o[0] for s, p, o, g in Q if p == LABEL and g == man['vocabulary']}
    raw = {s for s, p, o, g in Q if o[0].endswith('/vocab/asWritten')}
    typ = {}; [typ.setdefault(s, set()).add(o[0]) for s, p, o, g in Q if p == TYPE]
    node = {n for n, t in typ.items() if t & set(CLASS)}; about = {s: o[0] for s, p, o, g in Q if p == ABOUT}
    target = {s: o[0] for s, p, o, g in Q if p in ROLES}; home = {s: o[0] for s, p, o, g in Q if p == IN}
    said, kept, used = {}, {}, set()
    for i, (s, p, o, g) in enumerate(Q):
        if p in raw: kept.setdefault(about[home[s]], {}).setdefault(field[p], []).append((o, s, home[s], g)); used.add(i); continue
        if p in field:
            n = target.get(s) or about[s]; said.setdefault((n, field[p]), []).append((o, s, home.get(s, s), g)); used.add(i)
    nodes, ev = [], []
    for n in sorted(node):
        props, conflicts = {}, []
        for (m, f), xs in sorted(said.items()):
            if m != n: continue
            # Numbers stay text, so no reader rounds them. 12.5 and 12.50 are one value; the first spelling in code-point order is shown (B6).
            from decimal import Decimal
            vals = {Decimal(v) if t in (X+'decimal', X+'integer') else v for (v, t), *_ in xs}
            if len(vals) == 1: props[f] = sorted(v for (v, t), *_ in xs)[0]
            else:  # B6 and SHML C-18: null, and every candidate with who said it and where
                props[f] = None; conflicts.append(dict(field=f, reason='places in one reading disagree', candidates=sorted((dict(value=v, scope=g, asserted_by=man['sourceSystem'], via=s) for (v, t), s, r, g in xs), key=lambda c: (c['value'], c['via']))))
            ev += [dict(node=n, property=f, value=v, datatype=t[len(X):], valueNode=s, record=r, graph=g, manifest=msha) for (v, t), s, r, g in xs]
        if conflicts: props['_conflicts'] = conflicts
        for f, xs in sorted(kept.get(n, {}).items()):  # B11: text that was not an accepted value is still shown, apart
            props.setdefault('_asWritten', {})[f] = sorted({v for (v, t), *_ in xs})
            ev += [dict(node=n, property=f, value=v, asWritten=True, valueNode=s, record=r, graph=g, manifest=msha) for (v, t), s, r, g in xs]
        nodes.append(dict(id=n, labels=sorted(CLASS[t] for t in typ[n] if t in CLASS), properties=props))
    space, places = uuid.uuid5(uuid.NAMESPACE_URL, man['graph'].split('graph/')[0]), {}
    for x in json.loads((D/'trace.json').read_text()):
        if 'predicate' in x: places.setdefault((x['subject'], x['predicate'], x['object']), []).append(dict(at=x['at'], position=x['position']))
    said_rel = sorted((s, p, o[0], g) for s, p, o, g in Q if p in EDGE)
    ident = lambda s, p, o, g: str(uuid.uuid5(space, J(['assertion', g, msha, s, p, o])))  # PDM-01, Section 5.8
    assertions = sorted((dict(id=ident(s, p, o, g), subject=s, predicate=p, object=o, graph=g, manifest=msha, places=sorted(places[s, p, o], key=J)) for s, p, o, g in said_rel), key=lambda a: a['id'])
    edges = [dict(id=f'e{k}', type=EDGE[p], **{'from': s, 'to': o}, evidence=[ident(s, p, o, g)]) for k, (s, p, o, g) in enumerate(said_rel, 1)]
    out, seen = {}, {}
    for i, (s, p, o, g) in enumerate(Q):
        if i in used or p in EDGE or (p == TYPE and s in node) or g == man['vocabulary']: continue
        role = s if O+'BFO_0000023' in typ.get(s, ()) else o[0] if p == O+'BFO_0000196' else None
        k = 'records' if s in about else 'roles' if role else 'values'
        c = out.setdefault(k, dict(nodes=0, statements=0)); c['statements'] += 1; seen.setdefault(k, set()).add(role or s); c['nodes'] = len(seen[k])
    conflicts = [dict(node=n['id'], field=c['field'], reason=c['reason']) for n in nodes for c in n['properties'].get('_conflicts', [])]
    dump = lambda x: '[\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in x) + '\n]\n'
    files = {'nodes.json': dump(nodes), 'edges.json': dump(edges), 'evidence.json': dump(ev), 'assertions.json': dump(assertions), 'left-out.json': json.dumps(out, indent=1) + '\n'}
    labels = {u: n for m in (CLASS, EDGE) for u, n in m.items()}
    view = {'_contract': dict(standard=man['standard'], declarations=None, labels=sha(J(labels).encode())), '_generated_at': man['readAt'], '_evaluated_for': man['readAt'][:10], '_known_by': None, '_identity_view': None, '_derived_from': [dict(graph=man['graph'], manifests=[msha])], '_assertion_index': sha(files['assertions.json'].encode()),
            '_scope_bounded_to': [dict(source=man['sourceSystem'], extract=man['extract'])], '_excluded_scopes': [], '_conflicts': conflicts}  # B14; the example's caller gives the reading time for both dates, and there are no declarations
    return files | {'view.json': json.dumps(view, indent=1) + '\n'}
if __name__ == '__main__':
    for n, t in run().items():
        if '--write' in sys.argv: (D/n).write_text(t)
        else: print(n, 'same' if (D/n).read_text() == t else 'DIFFERENT')

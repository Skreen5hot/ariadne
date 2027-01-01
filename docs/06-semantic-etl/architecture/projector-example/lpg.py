"""Worked example for the property graph part of the projection standard, draft 3. It reads the RDF and nothing else,
except names for the classes and relations, and an edge list standing in for the Relational view's output.
For the example, every relation claimed in the graph is treated as accepted and current."""
import json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
C, O, X = 'https://www.commoncoreontologies.org/', 'http://purl.obolibrary.org/obo/', 'http://www.w3.org/2001/XMLSchema#'
TYPE, LABEL = 'http://www.w3.org/1999/02/22-rdf-syntax-ns#type', 'http://www.w3.org/2000/01/rdf-schema#label'
CLASS = {C+'ont00000037': 'Observation', C+'ont00000569': 'Sensor', O+'BFO_0000029': 'Site'}
EDGE = {O+'BFO_0000057': 'HAS_PARTICIPANT', O+'BFO_0000171': 'LOCATED_IN'}
ABOUT, ROLES, IN = C+'ont00001808', {C+'ont00001916', C+'ont00001982', C+'ont00001942'}, 'https://skreen5hot.github.io/SemanticDataDictionary/ns/projection#inRecord'
def run():
    Q = []; man = json.loads((D/'manifest.json').read_text()); many = {f['property'] for f in man['fields'] if f['several']}; assert not many, 'lists are not covered by this example'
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
            # Numbers stay text, so no reader rounds them. 12.5 and 12.50 are one value.
            from decimal import Decimal
            vals = {Decimal(v) if t in (X+'decimal', X+'integer') else v for (v, t), *_ in xs}
            if len(vals) == 1: props[f] = sorted(v for (v, t), *_ in xs)[0]
            else:  # B6 and SHML C-18: null, and every candidate with who said it and where
                props[f] = None; conflicts.append(dict(field=f, reason='places in one reading disagree', candidates=sorted((dict(value=v, scope=g, asserted_by=man['sourceSystem'], via=s) for (v, t), s, r, g in xs), key=lambda c: (c['value'], c['via']))))
            ev += [dict(node=n, property=f, value=v, datatype=t[len(X):], valueNode=s, record=r, graph=g) for (v, t), s, r, g in xs]
        if conflicts: props['_conflicts'] = conflicts
        for f, xs in sorted(kept.get(n, {}).items()):  # B11: text that was not an accepted value is still shown, apart
            props.setdefault('_asWritten', {})[f] = sorted({v for (v, t), *_ in xs})
            ev += [dict(node=n, property=f, value=v, asWritten=True, valueNode=s, record=r, graph=g) for (v, t), s, r, g in xs]
        nodes.append(dict(id=n, labels=sorted(CLASS[t] for t in typ[n] if t in CLASS), properties=props))
    edges = [dict(id=f'e{k}', type=EDGE[p], **{'from': s, 'to': o[0]}, evidence=[dict(subject=s, predicate=p, object=o[0], graph=g)]) for k, (s, p, o, g) in enumerate(sorted(q for q in Q if q[1] in EDGE), 1)]
    out = {}
    for i, (s, p, o, g) in enumerate(Q):
        if i in used or p in EDGE or (p == TYPE and s in node) or g == man['vocabulary']: continue
        k = 'record nodes' if s in about else 'role nodes' if O+'BFO_0000023' in typ.get(s, ()) or p == O+'BFO_0000196' else 'value nodes'; out[k] = out.get(k, 0) + 1
    view = {'_contract': man['standard'], '_generated_at': man['readAt'], '_evaluated_for': man['readAt'][:10], '_derived_from': [man['graph']], '_scope_bounded_to': [dict(source=man['sourceSystem'], extract=man['extract'])], '_excluded_scopes': []}  # B14; the example's caller gives the reading time for both dates
    dump = lambda x: '[\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in x) + '\n]\n'
    return {'nodes.json': dump(nodes), 'edges.json': dump(edges), 'evidence.json': dump(ev), 'left-out.json': json.dumps(out, indent=1) + '\n', 'view.json': json.dumps(view, indent=1) + '\n'}
if __name__ == '__main__':
    for n, t in run().items():
        if '--write' in sys.argv: (D/n).write_text(t)
        else: print(n, 'same' if (D/n).read_text() == t else 'DIFFERENT')

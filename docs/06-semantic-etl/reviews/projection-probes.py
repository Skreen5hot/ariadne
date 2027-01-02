"""Review oracle for the eight-row example only. Python 3.12 + rdflib 7.6.
No import from the model, no reading of the Executor's expected JSON.
Pass the architecture directory as argument or run in this checkout.
Run without -O. Checks the illustrative interpretation including preserved
empty strings. Reports unresolved normative issues without marking them passed.
"""
import csv
import json
import sys
import uuid
from collections import Counter
from hashlib import sha256
from pathlib import Path

import rdflib
from rdflib import Dataset, Literal, Namespace, URIRef, RDF, RDFS, OWL, XSD

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
rdflib.NORMALIZE_LITERALS = False
base = (Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).resolve().parents[1] / 'architecture')
src, out = base / 'executor-fixtures', base / 'projector-example'
ns = 'https://example.org/semantic-etl/'
cco = Namespace('https://www.commoncoreontologies.org/')
bfo = Namespace('http://purl.obolibrary.org/obo/BFO_')
home = URIRef('https://skreen5hot.github.io/SemanticDataDictionary/ns/projection#inRecord')


def read(name):
    return json.loads((out / (name + '.json')).read_bytes())


def canonical(value):
    # Only the ASCII-key, no-float subset present in these name recipes.
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def iri(kind, *args):
    prefix = {'graph':'graph', 'vocabulary':'graph', 'property':'p',
              'property-as-written':'p'}.get(kind, 'id')
    space = uuid.uuid5(uuid.NAMESPACE_URL, ns)
    return URIRef(ns + prefix + '/' + str(uuid.uuid5(space, canonical([kind, *args]))))


m = read('manifest')
cid = 'nsc:fixture-readings'
data = src / 'readings.csv'
with data.open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 8 and rows[2]['note'] == 'two\nlines'
digest = sha256(data.read_bytes()).hexdigest()
ext = sha256(canonical([['art:readings', digest]]).encode()).hexdigest()
assert ext == m['extract']
raw = (src / 'readings.contract.json').read_bytes()
assert sha256(raw).hexdigest() == m['contract']
logical = sha256(canonical(json.loads(raw)).encode()).hexdigest()
assert logical.startswith('840fb57d') and logical != m['contract']
print('Contract raw and logical:', m['contract'], logical)
assert sha256((out / 'mapping.json').read_bytes()).hexdigest() == m['mapping']
# Bind to the declared Executor result digest. Its trial implementation is absent.
assert str(iri('graph', cid, ext, m['executorResult'], m['mapping'], m['standard'])) == m['graph']
assert str(iri('vocabulary', cid, m['contract'])) == m['vocabulary']

claims, vocab = set(), {(home, RDF.type, OWL.ObjectProperty)}
nodes, relations, records, roles, values, cells = set(), set(), set(), set(), set(), set()
names = {'reading.id':'reading_id', 'reading.taken':'taken_on', 'reading.value':'value',
         'reading.note':'note', 'sensor.code':'sensor', 'sensor.site':'site'}
for field, name in names.items():
    for k in ('property', 'property-as-written'):
        p = iri(k, cid, 'att:' + field)
        vocab.add((p, RDF.type, OWL.DatatypeProperty))
        vocab.add((p, RDFS.label, Literal(name)))
        if k == 'property-as-written':
            vocab.add((p, RDFS.subPropertyOf, URIRef(ns + 'vocab/asWritten')))


def subject(kind, key):
    return iri('thing', cid, 'ent:' + kind, key)


def put_record(kind, key, i):
    r = iri('record', cid, ext, 'ent:' + kind, 'col:' + kind, 'art:readings', 'row ' + str(i))
    s = subject(kind, key)
    records.add(r)
    nodes.add(s)
    cl = cco.ont00000037 if kind == 'reading' else cco.ont00000569
    claims.update([(r, RDF.type, cco.ont00000853), (r, cco.ont00001808, s), (s, RDF.type, cl)])
    return r, s


def put(r, target, k, token, cl=None, dt=None):
    key = 'att:' + k
    raw_only = k == 'reading.note' and token == 'drift'
    prop = iri('property-as-written' if raw_only else 'property', cid, key)
    v = r if k == 'reading.note' and not raw_only else iri('value', r, key, 0)
    claims.add((v, prop, Literal(token, datatype=dt)))
    cells.add((str(v), str(r), names[k], token, str(target)))
    if v != r:
        values.add(v)
        claims.add((v, home, r))
    if cl is not None:
        role = cco.ont00001982 if dt else cco.ont00001916
        claims.update([(v, RDF.type, cl), (v, role, target)])


for i, row in enumerate(rows, 1):
    sensor, reading, site = row['sensor'], row['reading_id'], row['site']
    # Only sensor 2 has incompatible sites. The sensor is still read on row 6.
    if i in (1, 2, 4, 6, 7):
        r, s = put_record('sensor', sensor, i)
        x = iri('other-thing', ext, s, 'th:att:sensor.site', [['att:sensor.site', [site]]])
        nodes.add(x)
        claims.add((x, RDF.type, bfo['0000029']))
        relations.add((s, bfo['0000171'], x))
        put(r, s, 'sensor.code', sensor, cco.ont00000077)
        put(r, x, 'sensor.site', site, cco.ont00001014)
    if i == 6:
        continue
    r, s = put_record('reading', reading, i)
    put(r, s, 'reading.id', reading, cco.ont00000077)
    put(r, s, 'reading.value', row['value'], cco.ont00000853, XSD.decimal)
    put(r, s, 'reading.taken', row['taken_on'], cco.ont00000853, XSD.date)
    put(r, s, 'reading.note', row['note'])
    if i in (1, 2, 4, 7):
        target = subject('sensor', sensor)
        relations.add((s, bfo['0000057'], target))
        role = iri('role', r, 'att:reading.sensor', 0)
        roles.add(role)
        claims.update([(role, RDF.type, bfo['0000023']), (role, RDFS.label, Literal('sensor')),
                       (target, bfo['0000196'], role), (role, bfo['0000054'], s)])
claims.update(relations)
ds = Dataset()
ds.parse(data=(out / 'graph.nq').read_bytes(), format='nquads')
for name, expected in [('graph', claims), ('vocabulary', vocab)]:
    actual = set(ds.graph(URIRef(m[name])))
    print(name, len(expected), 'expected', len(actual), 'observed')
    assert actual == expected, (next(iter(expected - actual), None), next(iter(actual - expected), None))
lines = (out / 'graph.nq').read_bytes().splitlines(keepends=True)
assert lines == sorted(set(lines)) and len(lines) == len(claims) + len(vocab)
assert all(line.endswith(b' .\n') for line in lines)
assert {URIRef(n['id']) for n in read('nodes')} == nodes
assert len(read('nodes')) == len(nodes) == 11
expected_edges = {(str(s), str(o), 'HAS_PARTICIPANT' if p == bfo['0000057'] else 'LOCATED_IN')
                  for s, p, o in relations}
edges = read('edges')
assert {(e['from'], e['to'], e['type']) for e in edges} == expected_edges and len(edges) == 5
ev = read('evidence')
assert {(e['valueNode'],e['record'],e['property'],e['value'],e['node']) for e in ev} == cells
assert len(ev) == len(cells) == 38 and all(e['graph'] == m['graph'] for e in ev)
t = read('trace')
assert {str(v) for v in records | roles | values} <= {r.get('node') for r in t}
assert all(any(r.get('subject') == e['from'] and r.get('object') == e['to']
               and r.get('predicate') == e['evidence'][0]['predicate'] for r in t) for e in edges)
props = {n['properties']['reading_id']:n['properties'] for n in read('nodes')
         if 'reading_id' in n['properties']}
assert props['R-001']['value'] is None
assert {x['value'] for x in props['R-001']['_conflicts'][0]['candidates']} == {'9007199254740992','9007199254740993'}
assert props['R-004']['_asWritten'] == {'note':['drift']}
assert Counter(r['code'] for r in read('report')) == {'conflict':2, 'rejected':4, 'unresolved':2, 'null-equivalent':1}
print('Matched', len(nodes), 'nodes,', len(edges), 'edges,', len(ev), 'property evidence rows')
print('Actual record/value/role node counts:', len(records), len(values), len(roles))
print('Omission file:', read('left-out'))
print('Trace rows with explicit position:', sum('position' in row for row in t), 'of', len(t))
print('B6 illustration: two equal decimals where the first record has the longer spelling')
equal = [('r1','12.50'),('r2','12.5')]
print('By record:', min(equal)[1], 'by text:', min(v for _,v in equal))
print('No draft 3 service, full SDD, identity view or assertion set is tested here.')

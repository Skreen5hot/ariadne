"""Checks the hand-over between two drafts: the RDF claims of the projection example become assertions (PDM-01 Section 5.8),
and the reference evaluator turns them into edges. Invented data. Run: python3 check_handover.py (needs rdflib)."""
import json, pathlib, sys, uuid, hashlib
from datetime import date
from rdflib import Dataset, Graph, URIRef, RDFS
here = pathlib.Path(__file__).resolve().parent; EXAMPLE = here.parent/"architecture"/"projector-example"
sys.path[:0] = [str(here), str(EXAMPLE)]
import project, lpg
from pra_reference_evaluator import A, Decl, Store, Extract
BFO, CCO = "http://purl.obolibrary.org/obo/BFO_", "https://www.commoncoreontologies.org/ont"
PARTICIPANT, LOCATED = BFO + "0000057", BFO + "0000171"
DESCRIBES = CCO + "00001982"; ROLES = {URIRef(CCO + x) for x in ("00001916", "00001982", "00001942")}
SPACE = uuid.uuid5(uuid.NAMESPACE_URL, project.NS)

def reading(day, salt=None):
    """One run of Part A. A salt stands for a later extract with the same rows: other bytes, so another digest."""
    plain = project.sha
    if salt: project.sha = lambda b: plain(b + salt if b.startswith(b'[["') else b)
    try: out = project.build("readings", "mapping.json")
    finally: project.sha = plain
    man = json.loads(out["manifest.json"]); man["readAt"] = day + "T00:00:00Z"; out["manifest.json"] = project.J(man)
    ds = Dataset(); ds.parse(data=out["graph.nq"], format="nquads"); return man, json.loads(out["trace.json"]), ds.graph(URIRef(man["graph"])), out

def assertions(man, trace, g, out, recorded):
    """PDM-A23. One assertion for each relation and reading, with every place that stated it."""
    fields = {f["key"] for f in man["fields"]}; places = {}
    for t in trace:
        if "predicate" in t: places.setdefault((t["subject"], t["predicate"], t["object"]), []).append(t)
    for (s, p, o), ts in sorted(places.items()):
        assert (URIRef(s), URIRef(p), URIRef(o)) in g, "traced relation is not in the graph"
        described = None
        if ts[0]["mapping"] in fields:                      # an ordinary field, so the object is an X (PDM-A24)
            described = json.dumps(sorted((str(q), str(v)) for n in {n for r in ROLES for n in g.subjects(r, URIRef(o))} for q, v in g.predicate_objects(n) if str(q).startswith(project.NS + "p/")))
        digest = hashlib.sha256(out["manifest.json"].encode()).hexdigest()
        yield A(str(uuid.uuid5(SPACE, project.J(["assertion", man["graph"], digest, s, p, o]))), s, p, o, supports=tuple(sorted(t["at"] for t in ts)), recordedAt=recorded,
                extract=Extract(man["extract"], man["sourceSystem"], date.fromisoformat(man["readAt"][:10])), described=described)

def view(readings, trusted=("invented",), day="2027-01-15", again=True):
    decls = [Decl(PARTICIPANT, presumes="permanent", accept_on_record=frozenset(trusted)), Decl(LOCATED, presumes="holds_at_time", reconfirm_days=365, accept_on_record=frozenset(trusted))]
    st = Store(decls)
    for r in readings:
        for a in assertions(*r, recorded=date(2027, 1, 10)):
            if not again: a.described = None
            st.add(a)
    st.evaluate(date.fromisoformat(day)); return st, {st.key(a) for a in st.current()}

first = reading("2026-12-31"); later = reading("2027-01-10", b"later extract"); results = []
def check(name, ok, detail): results.append(ok); print("%s  %s\n      -> %s" % ("pass" if ok else "FAIL", name, detail))

claimed = {tuple(map(str, t)) for t in first[2] if str(t[1]) in (PARTICIPANT, LOCATED)}
st, edges = view([first])
check("Every relation in the claims graph is traced and becomes one assertion", {(a.s, a.p, a.o) for a in st.A} == claimed and len(st.A) == len(claimed), "%d relations, %d assertions" % (len(claimed), len(st.A)))
check("Each assertion names its source, extract, reading date and places", all(a.source == "invented" and a.extract.id == first[0]["extract"] and str(a.observedAt) == "2026-12-31" and a.supports for a in st.A), "places per assertion: %s" % sorted(len(a.supports) for a in st.A))
check("The evaluator and the property graph example give the same edges", edges == {(e["from"], {"HAS_PARTICIPANT": PARTICIPANT, "LOCATED_IN": LOCATED}[e["type"]], e["to"]) for e in json.loads(lpg.run()["edges.json"])}, "%d edges" % len(edges))
check("Both files name the assertions alike", {a.id for a in st.A} == {a["id"] for a in json.loads(lpg.run()["assertions.json"])}, "PDM-01 Section 5.8 and projection B9")
st, none = view([first], trusted=())
check("With no accepted source, the claims stay and no edge appears", not none and {a.status for a in st.A} == {"Recorded"}, "%d assertions, 0 edges" % len(st.A))
check("Nothing is current before the reading", not view([first], day="2026-12-30")[1], "0 edges on 2026-12-30")
st, both = view([first, later]); _, doubled = view([first, later], again=False)
check("A second extract with the same rows adds claims, not edges", len(both) == len(edges) and len(st.A) == 2 * len(edges), "%d assertions, %d edges; without PDM-A24, %d edges" % (len(st.A), len(both), len(doubled)))
_, past = view([first, later], day="2027-01-05")
check("The earlier date still gives the earlier answer", past == edges, "%d edges on 2027-01-05" % len(past))

# RPM-A21 and PDM-A25: a position found by its field name, and a start date from a declared field
taken = next(f["property"] for f in first[0]["fields"] if f["key"] == "att:reading.taken")
q = """PREFIX bfo: <http://purl.obolibrary.org/obo/BFO_> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?act ?who ?on WHERE { ?r rdfs:label "sensor" ; bfo:0000054 ?act . ?who bfo:0000196 ?r . OPTIONAL { ?v <%s> ?on ; <%s> ?act } }""" % (taken, DESCRIBES)
q = q.replace("bfo:0000054", "<%s0000054>" % BFO).replace("bfo:0000196", "<%s0000196>" % BFO)
rows = {tuple(map(str, r)) for r in first[2].query(q)}; acts = {s for s, p, o in claimed if p == PARTICIPANT}
check("A rule can find the participant by field name, and the act's date by its declared field", {r[:2] for r in rows} == {(s, o) for s, p, o in claimed if p == PARTICIPANT} and all(r[2][:5] == "2026-" for r in rows), "%d acts, dates %s" % (len(acts), sorted({r[2] for r in rows})))
wrong = q.replace("?r <%s0000054> ?act" % BFO, "?act <%s0000055> ?r" % BFO).replace("; <%s0000054> ?act" % BFO, ". ?act <%s0000055> ?r" % BFO)
check("The inverse, realizes, finds nothing, because no inverse is written", wrong != q and not list(first[2].query(wrong)), "0 rows")
print("%d of %d pass" % (sum(results), len(results))); sys.exit(not all(results))

# Independent replay of Projection C5

**Result.** The [draft 3 worked example](../architecture/projector-example/) passed the [C5 consistency check](../architecture/projection-standard-draft-3.md#conformance) on a fresh run. Both intentionally altered graphs failed with HermiT's `InconsistentOntologyException`, as expected. The controls change separate copies of the same data.

| Input | Changes in the copy supplied to HermiT | Triples with ontology | Observed |
|---|---|---:|---|
| Positive | Preserve the 188 claim and 31 vocabulary statements, with 7 dates presented as strings per C5 | 14,115 | `owl:Thing` satisfiable, exit 0 |
| Wrong value predicate | Replace 31 field predicates carrying string values with CCO `ont00001765` (has text value). Leave decimals alone to avoid testing a datatype mismatch. | 14,115 | Inconsistent, exit 1 |
| Wrong site type | Add CCO `ont00000958` (Information Content Entity) to each of the 3 existing BFO sites | 14,118 | Inconsistent, exit 1 |

An information content entity is a generically dependent continuant. The domain of *has text value* is an information bearing entity, an independent continuant. A site is also an independent continuant. BFO disjointness makes both deliberate combinations inconsistent. The check supports Projection C1 and SHML C-04 on this example. Keep both variants as negative controls.

## Reproduce

I used Python 3.12.14, rdflib 7.6.0, OpenJDK 21.0.13 and HermiT 1.3.8.1099 from Owlready2 0.51. The merged CCO 2.2 Turtle includes BFO 2020. Add the 21 pairwise `owl:disjointWith` statements in SDD's BFO extract derived from BFO release 2024-01-29. The ontology union has 13,896 triples. No external ontology imports are fetched.

In a new scratch directory with Python and Java, obtain these exact inputs. The Python block verifies file digests before reasoning.

```sh
curl -fLsS https://raw.githubusercontent.com/CommonCoreOntology/CommonCoreOntologies/0bc7d33e1bc09fd4693366119ab4e03cb0340042/src/cco-merged/CommonCoreOntologiesMerged.ttl -o cco.ttl
curl -fLsS https://raw.githubusercontent.com/Skreen5hot/SemanticDataDictionary/aa7b6f9639a0868b8404152174f3fe1e9cddb55e/vendor/ontology-template/bfo-disjointness.ttl -o bfo-disjointness.ttl
curl -fLsS https://raw.githubusercontent.com/Skreen5hot/ariadne/90370cf09bff1bab45d00a67a3bb9ea2e8da98d2/docs/06-semantic-etl/architecture/projector-example/graph.nq -o graph.nq
python3 -m venv .venv
.venv/bin/python -m pip install rdflib==7.6.0
.venv/bin/python -m pip download --no-deps --no-binary owlready2 owlready2==0.51
tar -xzf owlready2-0.51.tar.gz owlready2-0.51/hermit/HermiT.jar
```

Save the following as `check.py` there and run `.venv/bin/python check.py`. Each consistency check uses a single temporary RDF/XML ontology prepared from a union of the two named graphs and ontology axioms. Any generic Java error fails the check unless HermiT specifically identifies an inconsistent ontology in a negative control.

```python
import hashlib, subprocess
from pathlib import Path
from rdflib import Dataset, Graph, Literal, Namespace, URIRef, RDF, OWL, XSD

def checked(path, digest):
    p = Path(path)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    return p

cco = checked("cco.ttl", "a9453382b25b40781c181d6ba44981f228abb76d90d548846713adba9baadb42")
bfo = checked("bfo-disjointness.ttl", "a4447e93b2024d8f93c06800cf0e35580ec097246fe08f984593272c43bdbfa5")
nq = checked("graph.nq", "f732888f73c0bfaab2dd5a5b761708679f2a2a040279faa08e9b923dc700a572")
jar = checked("owlready2-0.51/hermit/HermiT.jar", "97e53f519720a0a2e328556e03b806aa239347c85e57637a935e6433ed2ad3a8")
base = Graph().parse(cco, format="turtle")
disjoint = list(Graph().parse(bfo, format="turtle").triples((None, OWL.disjointWith, None)))
for t in disjoint:
    base.add(t)
assert len(disjoint) == 21 and not list(base.triples((None, OWL.imports, None)))
ds = Dataset()
ds.parse(nq, format="nquads")
triples = [(s, p, o) for s, p, o, g in ds.quads()]
print("closure", len(base), "graph sizes", sorted(len(g) for g in ds.graphs()))
assert len(triples) == 219
C = Namespace("https://www.commoncoreontologies.org/")
site = URIRef("http://purl.obolibrary.org/obo/BFO_0000029")
for case in ["positive", "wrong-value", "wrong-site"]:
    g = Graph()
    g += base
    dates = changes = 0
    for s, p, o in triples:
        if isinstance(o, Literal) and o.datatype in (XSD.date, XSD.time, XSD.dateTime):
            dates += 1
            o = Literal(str(o), datatype=XSD.string)
        if case == "wrong-value" and str(p).startswith("https://example.org/semantic-etl/p/") and isinstance(o, Literal) and o.datatype in (None, XSD.string):
            p = C.ont00001765
            changes += 1
        if case == "wrong-site" and p == RDF.type and o == site:
            g.add((s, RDF.type, C.ont00000958))
            changes += 1
        g.add((s, p, o))
    dest = Path(case + ".owl")
    g.serialize(destination=dest, format="xml")
    result = subprocess.run(["java", "-Xmx1g", "-cp", str(jar),
        "org.semanticweb.HermiT.cli.CommandLine", "-k", dest.resolve().as_uri()],
        capture_output=True, text=True, timeout=90)
    print(case, len(g), dates, changes, result.returncode, result.stdout, result.stderr[:600])
    if case == "positive":
        assert result.returncode == 0 and "owl#Thing is satisfiable." in result.stdout
    else:
        assert result.returncode != 0 and "InconsistentOntologyException" in result.stderr
```

## Scope

The exercise tests logical consistency for one synthetic example. It does not check date datatype semantics, field completeness, the meaning of an accepted mapping, independent construction of expected output, graph isolation, provenance, or conformance of any production service. The merged graph used for reasoning is disposable. Keep the original named graphs, manifests and typed values intact.

"""Reproduce observations in 08-completeness.md on CS-003. No production inputs.

python3 completeness-probes.py /path/to/service-checkouts [path/to/docs/06-semantic-etl]
Requires rdflib 7.6, Node 24, nsc and SemanticDataDictionary at the manifest pins.
A passing check reproduces the observed behavior, including the defects.
"""
from hashlib import sha256
import json
from pathlib import Path
from shutil import copytree
import subprocess
import sys
from tempfile import TemporaryDirectory

from rdflib import Dataset, Literal, RDFS, URIRef

services = Path(sys.argv[1]).resolve()
root = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parents[1]
example = root / "architecture/projector-example"
fixtures = root / "architecture/executor-fixtures"


def check(label, got, expected):
    print(label, got)
    if got != expected:
        raise ValueError(f"Expected {expected!r}, got {got!r}")


def read(path):
    return json.loads(path.read_bytes())


def dataset(path):
    ds = Dataset(default_union=False)
    ds.parse(data=(path / "graph.nq").read_bytes(), format="nquads")
    return ds, ds.graph(URIRef(read(path / "manifest.json")["graph"]))


ds, graph = dataset(example)
query = """SELECT ?act ?who WHERE {
 ?r <http://www.w3.org/2000/01/rdf-schema#label> "sensor" ;
    <http://purl.obolibrary.org/obo/BFO_0000054> ?act .
 ?who <http://purl.obolibrary.org/obo/BFO_0000196> ?r .
}"""
check("3 default / selected claims", [len(ds.query(query)), len(graph.query(query))], [0, 4])
for role in list(graph.subjects(RDFS.label, Literal("sensor"))):
    graph.set((role, RDFS.label, Literal("instrument")))
check("4 same query after changing display labels in memory", len(graph.query(query)), 0)

index = example / "assertions.json"
digest = lambda data: sha256(data).hexdigest()
compact = json.dumps(read(index), separators=(",", ":"), ensure_ascii=False).encode()
check("B14 supplied index digest / same JSON compacted",
      [digest(data) == read(example / "view.json")["_assertion_index"]
       for data in (index.read_bytes(), compact)], [True, False])

with TemporaryDirectory() as tmp:
    copytree(fixtures, Path(tmp) / fixtures.name)
    work = copytree(example, Path(tmp) / example.name)
    path = work / "mapping.json"
    mapping = read(path)
    next(m for m in mapping["mappings"] if m["key"] == "att:sensor.code")["nullEquivalents"] = ["1"]
    path.write_text(json.dumps(mapping), encoding="utf-8")
    subprocess.run([sys.executable, "-I", "project.py", "--write"], cwd=work, check=True,
                   stdout=subprocess.PIPE)
    flagged = sorted(e["at"] for e in read(work / "report.json")
                     if e["code"] == "null-equivalent" and e["key"] == "att:sensor.code")
    check("20 flagged locations", flagged, ["row 1", "row 7"])
    _, claims = dataset(work)
    describes = URIRef("https://www.commoncoreontologies.org/ont00001808")
    records = {r["at"]: URIRef(r["node"]) for r in read(work / "trace.json")
               if r["mapping"] == "ent:sensor"}
    subjects = [claims.value(records["row " + i], describes, any=False) for i in ("1", "7", "2")]
    check("20 all present / shared 1 / separate 01", [all(subjects), subjects[0] == subjects[1],
          subjects[0] != subjects[2]], [True, True, True])
    participant = URIRef("http://purl.obolibrary.org/obo/BFO_0000057")
    check("20 distinct acts linked to the shared sensor", len(set(claims.subjects(participant, subjects[0]))), 1)

    for case in ("control", "same name", "reserved escape", "unit"):
        contract = read(fixtures / "readings.contract.json")
        attrs = contract["entities"][0]["attributes"]
        if case == "same name":
            attrs[3]["name"] = attrs[2]["name"]
        if case == "reserved escape":
            attrs[2]["name"], attrs[3]["name"] = "_x", "field__x"
        if case == "unit":
            attrs[3]["value"]["unit"] = "kg"
        probe = Path(tmp) / "test.json"
        probe.write_text(json.dumps(contract), encoding="utf-8")
        run = subprocess.run(["node", services / "nsc/cli/nsc-validate.mjs", probe], capture_output=True)
        report = json.loads(run.stdout)
        errors = [(d["code"], d["path"]) for d in report["diagnostics"] if d["class"] == "validity"]
        check("NSC " + case, (run.returncode, errors),
              (1, [("NSC-S01", "/entities/0/attributes/3/value")]) if case == "unit" else (0, []))

sdd = """
import {acceptMappings} from './src/core/accept.mjs';
import {detectFormat} from './src/core/parse.mjs';
import {readFileSync} from 'node:fs';
for (const path of process.argv.slice(1)) {
  try { console.log(detectFormat(readFileSync(path))); }
  catch (e) { console.log(e.code); }
}
const decisionsBytes = new TextEncoder().encode(JSON.stringify({by:'review',decisions:[]}));
try { acceptMappings({at:'2026-01-01T00:00:00Z', decisionsBytes, checked:[]}); }
catch (e) { console.log(e.message); }
"""
message = subprocess.check_output(["node", "--input-type=module", "-e", sdd,
                                  fixtures / "readings.contract.json", fixtures / "survey.contract.json"],
                                  cwd=services / "SemanticDataDictionary", text=True)
check("17/18 two contracts and C-S6 guard", message.splitlines(),
      ["E-USAGE", "E-USAGE", "accept needs at least one --checked <report> <paste> pair"])

sys.path.insert(0, str(root / "relational"))
from pra_semantic_fixtures import D, E, RESULTS, Store, mem, member_decl

check("relational baseline", [len(RESULTS), sum(r[3] == "pass" for r in RESULTS)], [99, 99])
feb = D("2026-02-01")
counts = []
for pairs in ([], [(E("hr_104"), E("agent_91"))]):
    st = Store([member_decl()], identity=pairs, view="paired" if pairs else "apart")
    st.add(mem("a", "hr_104", "meeting_note", "2026-01-01"))
    st.add(mem("b", "agent_91", "project_charter", "2026-01-02"))
    counts.append(len(st.edges(feb, feb)))
check("23 Feb edges with no match / supplied match", counts, [0, 1])

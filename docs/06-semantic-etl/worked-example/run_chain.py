"""The worked example: invented source files carried to a property graph, step by step, and compared with expected.json.
It joins the small models that stand beside the specifications. It is not one of the services.
Run: python3 run_chain.py (needs rdflib, pyoxigraph, jsonschema). --write DIR saves the files of stage 1; --contracts DIR the contracts."""
import copy, json, pathlib, sys, uuid
here = pathlib.Path(__file__).resolve().parent; ETL = here.parent
sys.path[:0] = [str(ETL/p) for p in ("relational-view/example", "intake", "values-and-types", "architecture/projector-example", "relational")]
import check_example as rv, check_intake as intake, check_values as values, project
from check_result import SCHEMA, fits, text, typ
from rdflib import Dataset, URIRef, RDF
J, sha, EX = project.J, rv.sha, "https://example.org/"
class Refused(Exception): pass

# ---- 1. contracts and dictionaries. An accepted SDD is stood in for by the members the projection standard reads ----
def contract(system, source, labels=("party", "party"), cid=None):
    A = lambda i, name, kind="string", **v: dict(id="att:" + i, name=name, discoveryStatus="declared", source=dict(locator=dict(language="json-pointer", expression="/" + name.split("|")[0], confidence="authoritative")),
        value=dict(kind=kind, cardinality=dict(min=0, max=1), **v), absence=dict(missing="no-observation", null="no-value", emptyString="no-value", emptyArray="no-value"))
    ref = dict(kind="reference", targetEntity="ent:party", containment="referenced")
    party = [A("party.code", "code"), A("party.name", "name"), A("party.mail", "mail"), A("party.group", "group", **ref)]; order = [A("order.no", "no"), A("order.buyer", "buyer", **ref), A("order.seller", "seller", **ref), A("order.on", "on", "date")]
    order[1]["name"], order[2]["name"] = labels; party[0]["value"]["cardinality"]["min"] = order[0]["value"]["cardinality"]["min"] = 1
    E = lambda n, key, atts: dict(id="ent:" + n, name=n, discoveryStatus="declared", identity=dict(strategy="direct", components=["att:" + key], collisionPolicy="report"), attributes=atts)
    C = lambda n, path: dict(id="col:" + n, entity="ent:" + n, locator=dict(language="jsonpath", expression=f"$.{path}[*]", confidence="authoritative"), discoveryStatus="declared", artifact="art:file")
    return dict(contractVersion="1.1", kind="normalized-source-contract", profile="nsc-exec/2", contractId=cid or "nsc:example:" + system, source=dict(system=system, extractKind="json", artifacts=[dict(id="art:file", role="instance-snapshot", name=system + ".json", mediaType="application/json", encoding="utf-8", sha256=sha(source))]),
        collections=[C("party", "parties"), C("order", "orders")], entities=[E("party", "party.code", party), E("order", "order.no", order)],
        validation=dict(failOnUnknownEntity=False, failOnUnknownAttribute=False, failOnUnresolvedReference=False, failOnIdentityCollision=False, accounting=dict(inputUnit="object", requireCompleteAccounting=True, silentDropAllowed=False, classifications=["observation", "rejected"])),
        provenance=dict(generator="semantic-etl-worked-example", generatedAt="2027-01-02T00:00:00Z"))
def dictionary(c, party="Organization", nothing=()):
    f = lambda k, role, ice, **x: dict(key="att:" + k, kind="attribute", owner="ent:" + k.split(".")[0], name=k, about="ent:" + k.split(".")[0], role=role, relation=None, iceClass="cco:" + ice, nullEquivalents=list(nothing) if k == "party.code" else [], **x)
    r = lambda k, rel: dict(key="att:" + k, kind="reference", owner="ent:" + k.split(".")[0], name=next(a["name"] for e in c["entities"] for a in e["attributes"] if a["id"] == "att:" + k), target="ent:party", relation=rel)
    t = lambda k, cls: dict(key="ent:" + k, kind="type", recordClass="cco:ont00000853", referentClass="ex:" + cls)
    return dict(contractId=c["contractId"], things=[{"key": "ent:party", "class": "ex:" + party}, {"key": "ent:order", "class": "ex:ActOfBuying"}], mappings=[t("party", party), t("order", "ActOfBuying"), f("party.code", "designates", "ont00000077"), f("party.name", "designates", "ont00000077"), f("party.mail", "describes", "ont00000853"),
        r("party.group", "rel:partOf"), f("order.no", "designates", "ont00000077"), r("order.buyer", "obo:BFO_0000057"), r("order.seller", "obo:BFO_0000057"), f("order.on", "describes", "ont00000853")])

# ---- 2. Executor: only what these files use, in the layout of executor-result/draft-1 ----
def execute(c, source):
    if sha(source) != c["source"]["artifacts"][0]["sha256"]: raise Refused("EXE-02")
    data = json.loads(source); kind = {a["id"]: a["value"]["kind"] for e in c["entities"] for a in e["attributes"]}; recs, refs, F, ncol, nent = [], [], [], [], []
    for e in c["entities"]:
        col = next(k for k in c["collections"] if k["entity"] == e["id"]); path = col["locator"]["expression"][2:-3]; got = data[path]; group = {}
        reads = {a["source"]["locator"]["expression"][1:] for a in e["attributes"]}; unread = {}
        for i, m in enumerate(got):
            st = {}
            for a in e["attributes"]:
                v = m.get(a["source"]["locator"]["expression"][1:])
                if v is None: st[a["id"]] = dict(absence="missing", means="no-observation"); continue
                assert isinstance(v, str) and v and fits(v, a["value"]["kind"]), "not covered"
                st[a["id"]] = dict(source=dict(type=typ(v), text=text(v)), values=[dict(position=0, status="accepted", value=v)])
            for k in m.keys() - reads: unread[k] = unread.get(k, 0) + 1
            group.setdefault(st[e["identity"]["components"][0]]["values"][0]["value"], []).append(dict(artifact="art:file", collection=col["id"], at=f"/{path}/{i}", states=st))
        F += [dict(code="NSC-E08", severity="warning", path=f"/{path}/*/{k}", count=n, unknown="attribute") for k, n in sorted(unread.items())]
        recs += [dict(entity=e["id"], identifier=i, observations=o) for i, o in sorted(group.items())]
        ncol.append(dict(collection=col["id"], matches=len(got), observations=len(got), transportArtifacts=0, rejected=0)); nent.append(dict(entity=e["id"], records=len(group), repeatedObservations=len(got) - len(group), recordsInCollision=0))
    parties = {r["identifier"] for r in recs if r["entity"] == "ent:party"}
    for r in recs:
        for o in r["observations"]:
            refs += [dict(entity=r["entity"], at=o["at"], attribute=a, position=0, key=s["values"][0]["value"], resolved=s["values"][0]["value"] in parties) for a, s in o["states"].items() if kind[a] == "reference" and "values" in s]
    out = dict(kind="executor-result", version="executor-result/draft-1", inputs=dict(contract=dict(id=c["contractId"], sha256=intake.digest(c), fileSha256=sha(json.dumps(c))), artifacts=[dict(id="art:file", sha256=sha(source))], targets=[], nsc="0.4", unicode="17.0", unicodeDependent=False, executor="model", validator="1.2.0"),
        publishable=True, reasons=[], records=recs, references=sorted(refs, key=J), rejected=[], transportArtifacts=[], collisions=[], findings=F, partialRecords=dict(count=0, list=[]), counts=dict(collections=ncol, entities=nent, references=dict(resolved=sum(r["resolved"] for r in refs), unresolved=sum(not r["resolved"] for r in refs), absent=0, noObservation=0)),
        fieldLosses=[dict(attribute=a, rejected=0, misfits=0, unresolved=sum(r["attribute"] == a and not r["resolved"] for r in refs)) for a in sorted(kind)])
    SCHEMA.validate(out); return out

# ---- 3. Projector: the projection standard's example code, given this result ----
def projector(c, d, result, run, added):
    if intake.accept_run(run, c): raise Refused("PRJ-01")
    if d["contractId"] != c["contractId"] or result["inputs"]["contract"]["sha256"] != intake.digest(c): raise Refused("PRJ-02")
    none = {m["key"]: set(m.get("nullEquivalents", [])) for m in d["mappings"]}; keys = {e["identity"]["components"][0]: e["id"] for e in c["entities"]}
    clash = sorted({r["identifier"] for r in result["records"] for k, e in keys.items() if r["entity"] == e and r["identifier"] in none[k]})
    if clash: raise Refused("PRJ-06", clash)
    old = dict(records={e["id"]: {} for e in c["entities"]}, rejected=[], collisions=[], references=[{"from": r["at"], **{k: r[k] for k in ("attribute", "position", "key", "resolved")}} for r in result["references"]])
    for r in result["records"]: old["records"][r["entity"]][r["identifier"]] = [dict(at=o["at"], states={a.split(".")[1]: [v["value"] for v in s["values"]] if "values" in s else s["means"] for a, s in o["states"].items()}) for o in r["observations"]]
    class Dir:                                                 # stands in for the example's folders
        def __init__(s, t): s.t = t
        def __truediv__(s, _): return s
        def read_bytes(s): return s.t.encode()
        def read_text(s): return s.t
    was = project.D, project.F, project.check.run, dict(project.P)
    project.D, project.F, project.check.run = Dir(J(d)), Dir(J(c)), lambda _: old; project.P.update({"ex:": EX + "class/", "rel:": EX + "rel/"})
    try: out = project.build("", "")
    finally: project.D, project.F, project.check.run = was[:3]; project.P.clear(); project.P.update(was[3])
    m = json.loads(out["manifest.json"]); m["readAt"] = intake.counts_from(run["taken"]); m["receivedAt"] = run["receivedAt"]; out["manifest.json"] = J(m)
    ds = Dataset(); ds.parse(data=out["graph.nq"], format="nquads")
    return dict(man=m, id=sha(out["manifest.json"]), trace=json.loads(out["trace.json"]), g=ds.graph(URIRef(m["graph"])), nq=out["graph.nq"], added=added, files=out)
def read(c, d, source, day, added=None, received=None):
    t = day + "T08:00:00Z"; rec = lambda x: (x + "T09:00:00Z") if x else None
    run = dict(kind="run-record", version="intake/draft-1", contract=intake.digest(c), sourceSystem=c["source"]["system"], taken=dict(at=t), receivedAt=rec(received) or t, namespace=project.NS)
    return projector(c, d, execute(c, source), run, rec(added) or rec(received) or t)

# ---- 4. declarations, and the Relational view's model ----
def part_of(trusted=("shop",), origins=()):
    return rv.accept(dict(kind="relation-declaration", format=rv.V, predicate=EX + "rel/partOf", version="1.0.0", label="part of", definition="A party belongs to a group of companies.", definitionStatus="primitive", domain=[EX + "class/Organization"], range=[EX + "class/Organization"], grounding="formal-or-structural", strategy="stored",
        truthCondition="The source lists the party under the group.", cardinality="many", persistence=dict(presumes="continues-until-terminated", closedWorldFor=["shop", "registry", "mirror"]), admission=dict(acceptOnRecord=list(trusted), sameOrigin=[list(o) for o in origins])))
def purchased(c):
    d = json.loads((ETL/"relational-view/example/declaration.purchased-from.json").read_text())
    for b in d["bindings"]: b["contract"] = c["contractId"]
    d["bindings"][2]["field"] = "att:order.on"; return rv.accept(d)
def request(day, cut=None, ask="then"): return dict(kind="relational-view-request", version=rv.V, date=day, cutOff=cut, asKnown=ask if cut else None, namespace=rv.NS, deciders=[dict(name="Robin")])
def view(readings, decls, req, decisions=(), match=None):
    """`match` stands in for an identity view: pairs, the readings it used, and its cut-off."""
    if match and (not set(match["readings"]) <= {r["id"] for r in rv.in_use(readings, req)} or req["cutOff"] and (not match["cutOff"] or match["cutOff"] > req["cutOff"])): raise Refused("RVW-04")
    outs = [rv.run(readings, d, req, decisions=decisions, same=match["pairs"] if match else ()) for d in decls]
    get = lambda n: [x for o in outs for x in json.loads(o[n])]
    return dict(relations=get("relations.json"), evaluation=get("evaluation.json"), assertions=get("assertions.json"), identity=sha(J(match)) if match else None, req=req, outs=outs)

# ---- 5. property graph: labels (PT2), values (PV1 to PV7), edges ----
def graph(readings, v, match=None, newest=False):
    if (sha(J(match)) if match else None) != v["identity"]: raise Refused("nothing written")
    used = rv.in_use(readings, v["req"]); rep = {n: min(p) for p in (match["pairs"] if match else ()) for n in p}; r_ = lambda n: rep.get(n, n); said, types, names = {}, {}, {}
    for r in used:
        inner = {t["node"] for t in r["trace"] if "node" in t}; f = {x["property"]: x for x in r["man"]["fields"]}
        for s, c in r["g"].subject_objects(RDF.type):
            if str(s) not in inner: types.setdefault((str(s), r["man"]["sourceSystem"]), []).append((r["man"]["readAt"], [str(c).rsplit("/", 1)[-1]]))
        for s, p, o in r["g"]:
            if str(p) in f:
                x = next(str(x) for role in project.ROLE.values() for x in r["g"].objects(s, URIRef(project.full(role)))); said.setdefault((x, f[str(p)]["key"]), set()).add(values.Val(str(o), r["man"]["readAt"][:10])); names[f[str(p)]["key"]] = f[str(p)]["name"]
    nodes = {}
    for (n, _), xs in sorted(types.items()): node = nodes.setdefault(r_(n), dict(id=r_(n), labels=set(), properties={})); node["labels"] |= set(values.types(xs))
    for (n, k), vs in sorted(said.items()): got = values.show(vs, "9999-12-31" if newest else v["req"]["date"])[0]; nodes[r_(n)]["properties"][names[k]] = got if got else None
    return dict(nodes=[{**n, "labels": sorted(n["labels"])} for n in nodes.values()], edges=[{"type": e["predicate"].rsplit("/", 1)[-1], "from": e["subject"], "to": e["object"], "start": e["start"], "evidence": e["assertions"]} for e in v["relations"]])

# ---- the stages ----
def main():
    src = {p.stem: p.read_text() for p in (here/"sources").glob("*.json")}; want = json.loads((here/"expected.json").read_text()); got = {}
    c = contract("shop", src["shop-january"]); d = dictionary(c); saved = [c]
    thing = lambda s, code: f"{project.NS}id/{uuid.uuid5(rv.space(project.NS), J(['thing', 'nsc:example:' + s, 'ent:party', code]))}"
    name = {thing(s, x): f"{s} {x}" for s, xs in (("shop", ("1", "2", "01")), ("registry", ("A-9", "G-1")), ("mirror", ("A-9", "G-1"))) for x in xs}
    edges = lambda v: sorted([name[e["subject"]], e["predicate"].rsplit("/", 1)[-1], name[e["object"]], e["start"]] for e in v["relations"]); states = lambda v: sorted(e["status"] for e in v["evaluation"] if e["state"])
    def refused(f):
        try: f(); return dict(refused=None)
        except Refused as x: return dict(refused=x.args[0], **(dict(where=x.args[1]) if len(x.args) > 1 else {}))
    P = part_of(); now = request("2027-01-15")

    r1 = read(c, d, src["shop-january"], "2027-01-05"); v = view([r1], [P], now); a = [x for x in v["assertions"] if x["predicate"] == P["predicate"]]; nobody = view([r1], [part_of(())], now)
    got["stage 1"] = {"one asserted relation": dict(edges=edges(v)), "its evidence": dict(assertions=len(a), source=a[0]["source"], places=[p["at"] for p in a[0]["places"]]),
        "nobody is accepted on record": dict(edges=edges(nobody), statuses=states(nobody), refused=None), "a dictionary for another contract": refused(lambda: read(c, {**d, "contractId": "nsc:example:other"}, src["shop-january"], "2027-01-05"))}
    if "--write" in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index("--write") + 1]); out.mkdir(exist_ok=True); g = graph([r1], v)
        for n, x in {"1-contract.json": J(c), "2-dictionary.json": J(d), "3-executor-result.json": J(execute(c, src["shop-january"])), **{"4-" + n: x for n, x in r1["files"].items()}, "5-declaration.json": J(P), **{"6-" + n: x for n, x in v["outs"][0].items()}, "7-nodes.json": J([{**n, "properties": {k: x[0] if x and len(x) == 1 else None for k, x in n["properties"].items()}} for n in g["nodes"]]), "7-edges.json": J(g["edges"])}.items(): (out/n).write_text(x)

    swap = contract("shop", src["shop-january"], labels=("seller", "buyer")); bad = contract("shop", src["shop-sentinel"]); loose = read(bad, dictionary(bad), src["shop-sentinel"], "2027-01-05"); saved += [swap, bad]
    count = lambda code: sum(URIRef(thing("shop", code)) == s for s in set(loose["g"].subjects(RDF.type, URIRef(EX + "class/Organization"))))
    got["stage 2"] = {"buyer and seller have one label": dict(edges=edges(view([r1], [purchased(c)], now))), "their labels are swapped": dict(edges=edges(view([read(swap, dictionary(swap), src["shop-january"], "2027-01-05")], [purchased(swap)], now))),
        "'N/A' means no value, and was used as a key": refused(lambda: read(bad, dictionary(bad, nothing=["N/A"]), src["shop-sentinel"], "2027-01-05")), "the same file, when 'N/A' is not declared": {f"things with code '{x}'": count(x) for x in ("N/A", "N/A ")}}

    renew = lambda f: intake.renew(c, {"art:file": (f + ".json", src[f])}, "2027-03-10T07:00:00Z"); cm, ca = renew("shop-march"), renew("shop-april-renamed"); saved += [cm, ca]
    r1b = read(c, d, src["shop-january"], "2027-01-12"); r3 = read(cm, d, src["shop-march"], "2027-03-10"); res1, res3, res4 = execute(c, src["shop-january"]), execute(cm, src["shop-march"]), execute(ca, src["shop-april-renamed"])
    twice = view([r1, r1b], [P], now); mail = lambda g: next(n["properties"].get("mail") for n in g["nodes"] if n["id"] == thing("shop", "1")); label = lambda g, x="1": next(n["labels"] for n in g["nodes"] if n["id"] == thing("shop", x))
    at = lambda day, **k: mail(graph([r1, r3], view([r1, r3], [P], request(day)), **k)); rep = intake.compare(res3, res4)
    d0 = dictionary(c, party="Person"); p1 = read(c, d0, src["shop-january"], "2027-01-05"); p2 = read(c, d, src["shop-january"], "2027-01-05", added="2027-03-15", received="2027-01-05"); hist = [p1, p2, r3]; fixed = view([p1, p2], [P], now)
    got["stage 3"] = {"identical bytes read twice": {"graphs": len({r["man"]["graph"] for r in (r1, r1b)}), "readings": len({r["id"] for r in (r1, r1b)}), "assertions": sum(x["predicate"] == P["predicate"] for x in twice["assertions"]), "edges": edges(twice), "without an accepted source": edges(view([r1, r1b], [part_of(())], now))},
        "one value changed": {"holds": intake.compare(res1, res3)["holds"], "mail on 2027-04-01": at("2027-04-01"), "mail on 2027-02-01": at("2027-02-01"), "mail on 2027-02-01, if the review's default is chosen": at("2027-02-01", newest=True)},
        "a column renamed": {"holds": [" ".join(h.values()) for h in rep["holds"]], "unread": rep["unread"], "claims made": intake.go_on(rep, res4)},
        "a mapping corrected": {"graphs for one extract": len({r["man"]["graph"] for r in (p1, p2)}), "graphs that count": len(rv.in_use([p1, p2], now)), "edges": edges(fixed), "without an accepted source": edges(view([p1, p2], [part_of(())], now))}}

    def state(req): v = view(hist, [P], req); g = graph(hist, v); return {"label of shop 1": label(g), "mail": mail(g), "edges": edges(v)}
    march = lambda *rs: dict(pairs=[(thing("shop", "1"), thing("shop", "01"))], readings=[r["id"] for r in rs], cutOff="2027-03-20")
    both = [r1, r1b]; claim = {r["id"]: next(x["id"] for x in twice["assertions"] if x["predicate"] == P["predicate"] and x["manifest"] == r["id"]) for r in both}
    dec = lambda i, r: dict(id=i, kind="retract", target=dict(assertion=claim[r["id"]]), scope="this-reading", reason="The group was sold.", by="Robin", at="2027-03-01T00:00:00Z"); one, two, undo = dec("d1", r1), dec("d2", r1b), dict(id="d3", kind="withdraw", target=dict(decision="d2"), reason="It was not.", by="Robin", at="2027-03-02T00:00:00Z")
    W = lambda *ds: view(both, [P], request("2027-02-01"), decisions=ds); later = W(one, two); undone = W(one, two, undo); moved = view([p1, p2], [P], now, decisions=[dict(one, target=dict(assertion=next(x["id"] for x in view([p1], [P], now)["assertions"] if x["predicate"] == P["predicate"])))]); turned = W(undo, two, one); m = march(p2, r3); joined = graph(hist, view(hist, [P], request("2027-02-01"), match=m), m)
    got["stage 4"] = {"1 February, as we could say then": state(request("2027-02-01", "2027-02-01")), "1 February, reprocessed": state(request("2027-02-01", "2027-02-01", "reprocessed")), "1 February, with all we know now": state(request("2027-02-01")),
        "a match made in March, for February then": refused(lambda: view(hist, [P], request("2027-02-01", "2027-02-01"), match=march(p1))), "a match made in March, with all we know now": {"nodes for shop 1 and shop 01": sum(n["id"] in (thing("shop", "1"), thing("shop", "01")) for n in joined["nodes"])},
        "one of two readings withdrawn": dict(edges=edges(W(one))), "both withdrawn": dict(edges=edges(later), statuses=states(later)), "one withdrawal withdrawn": dict(edges=edges(undone), statuses=states(undone)), "the same decisions in the other order": dict(edges=edges(turned), statuses=states(turned)),
        "a withdrawal, and then a corrected mapping": dict(edges=edges(moved), statuses=states(moved))}

    reg = {s: contract(s, src["registry"]) for s in ("registry", "mirror")}; saved += reg.values(); rr = {s: read(k, dictionary(k), src["registry"], "2027-01-06") for s, k in reg.items()}
    same = lambda *rs, pairs: dict(pairs=pairs, readings=[r["id"] for r in rs], cutOff=None); T = thing; cross = [(T("registry", "A-9"), T("mirror", "A-9")), (T("registry", "G-1"), T("mirror", "G-1"))]; sr = [(T("shop", "1"), T("registry", "A-9")), (T("shop", "2"), T("registry", "G-1"))]
    pair = lambda v: [[" = ".join(sorted({name[n] for p in sr for n in p if x in p for n in p})) for x in (e["subject"], e["object"])] for e in v["relations"]]
    Q = part_of((), origins=[("registry", "mirror")]); mm, ms = same(*rr.values(), pairs=cross), same(r1, rr["registry"], pairs=sr); copyv = view(list(rr.values()), [Q], now, match=mm); ind = [r1, rr["registry"]]; agree = view(ind, [Q], now, match=ms)
    gname = lambda *ts: project.mint("graph", "nsc:example:shop", r1["man"]["extract"], r1["man"]["executorResult"], r1["man"]["mapping"], project.VERSION, sorted(ts)); t1, t2, other = ["nsc:example:x", "a", "sdd-1", "r"], ["nsc:example:x", "a", "sdd-2", "r"], ["nsc:example:y", "b", "sdd-1", "r"]   # IN21
    got["stage 5"] = {"registry and its mirror agree": dict(edges=edges(copyv), statuses=states(copyv)), "shop and registry agree": dict(edges=pair(agree), statuses=states(agree)), "shop and registry, with no match": dict(edges=edges(view(ind, [Q], now))),
        "another identity view for the property graph": refused(lambda: graph(ind, agree, mm)), "a corrected dictionary of a target contract": {"graph names": len({gname(t1, other), gname(t2, other)}), "graph names with the targets in another order": len({gname(t1, other), gname(other, t1)})}}

    if "--contracts" in sys.argv: [(pathlib.Path(sys.argv[sys.argv.index("--contracts") + 1])/f"{i}.json").write_text(json.dumps(x)) for i, x in enumerate(saved)]
    good = n = 0
    for s in (k for k in want if k != "note"):
        for k, w in want[s].items():
            n += 1; ok = got[s].get(k) == w; good += ok; print(f"{'pass' if ok else 'FAIL'}  {s}  {k}" + ("" if ok else f"\n      got      {json.dumps(got[s].get(k))}\n      expected {json.dumps(w)}"))
    print(f"{good} of {n} steps as expected"); return good == n
if __name__ == "__main__": sys.exit(not main())

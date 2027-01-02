"""Worked example for the Relational view specification, draft 1. Not the service: it covers only what this example uses.
The claims are made by the projection standard's example code from invented orders. Statuses come from the reference evaluator.
Run: python3 check_example.py (needs rdflib, pyoxigraph, jsonschema). With --write it writes the five output files."""
import json, pathlib, re, sys, uuid
from datetime import date
here = pathlib.Path(__file__).resolve().parent; ETL = here.parent.parent
sys.path[:0] = [str(ETL/"relational"), str(ETL/"architecture"/"projector-example")]
import project, pyoxigraph
from jsonschema import Draft202012Validator
from rdflib import Dataset, Graph, Literal, URIRef, RDF, XSD
from pra_reference_evaluator import A, Decl, Extract, Rule, Store
J, sha = project.J, lambda s: project.sha(s.encode())
SCHEMA = json.loads((here.parent/"relational-view.schema.json").read_text())
def valid(name, v): Draft202012Validator({**SCHEMA, "$ref": "#/$defs/" + name}).validate(v); return v
V, BIND, EX, CID = "relational-view/draft-1", "urn:semantic-etl:bind:", "https://example.org/", "nsc:example:shop"
REL, BUYING = EX + "rel/purchasedFrom", EX + "class/ActOfBuying"
NS = EX + "view/"; space = lambda ns: uuid.uuid5(uuid.NAMESPACE_URL, ns); ident = lambda ns, v: str(uuid.uuid5(space(ns), J(v)))

# ---- invented claims. Both party columns are called "party", so a label cannot tell them apart ----
att = lambda e, n, name, kind, **k: dict(id=f"att:{e}.{n}", name=name, value=dict(kind=kind, cardinality=dict(max=1)), **k)
CONTRACT = dict(contractId=CID, source=dict(system="shop", artifacts=[dict(id="art:orders", sha256="")]),
    collections=[dict(id="col:order", entity="ent:order"), dict(id="col:party", entity="ent:party")],
    entities=[dict(id="ent:order", name="order", attributes=[att("order", "id", "order", "string"), att("order", "buyer", "party", "reference"), att("order", "seller", "party", "reference"), att("order", "date", "ordered_on", "date")]),
              dict(id="ent:party", name="party", attributes=[att("party", "code", "code", "string")])])
field = lambda o, n, rel=None, **k: dict(key=f"att:{o}.{n}", kind="attribute", owner="ent:" + o, name=n, about="ent:" + o, relation=rel, nullEquivalents=[], **k)
link = lambda n: dict(key=f"att:order.{n}", kind="reference", owner="ent:order", name="party", target="ent:party", relation="obo:BFO_0000057")
MAPPING = dict(contractId=CID, things=[{"key": "ent:order", "class": "ex:ActOfBuying"}, {"key": "ent:party", "class": "ex:Organization"}], mappings=[
    dict(key="ent:order", kind="type", recordClass="cco:ont00000853", referentClass="ex:ActOfBuying"), dict(key="ent:party", kind="type", recordClass="cco:ont00000853", referentClass="ex:Organization"),
    field("order", "id", role="designates", iceClass="cco:ont00000077"), link("buyer"), link("seller"),
    field("order", "date", role="describes", iceClass="cco:ont00000853"), field("party", "code", role="designates", iceClass="cco:ont00000077")])
def result(orders):
    R = dict(records={"ent:order": {}, "ent:party": {}}, references=[], rejected=[], collisions=[])
    for i, (oid, buyer, seller, day) in enumerate(orders, 1):
        R["records"]["ent:order"][oid] = [dict(at=f"row {i}", states=dict(id=[oid], buyer=[buyer], seller=[seller] if seller else "no-value", date=[day]))]
        for n, x in (("buyer", buyer), ("seller", seller)):
            if x: R["references"].append({"from": f"row {i}", "attribute": "att:order." + n, "position": 0, "key": x, "resolved": True}); R["records"]["ent:party"].setdefault(x, [dict(at=f"row {i}", states=dict(code=[x]))])
    return R
def reading(orders, day, added, received=None):
    """One run of Part A over these orders."""
    tmp = pathlib.Path(project.__file__).parent; c = json.loads(J(CONTRACT)); c["source"]["artifacts"][0]["sha256"] = sha(J(orders))
    class Dir:                                                 # stands in for the example's folders
        def __init__(s, text): s.text = text
        def __truediv__(s, _): return s
        def read_bytes(s): return s.text.encode()
        def read_text(s): return s.text
    old = project.D, project.F, project.check.run, dict(project.P)
    project.D, project.F, project.check.run = Dir(J(MAPPING)), Dir(J(c)), lambda _: result(orders); project.P["ex:"] = EX + "class/"
    try: out = project.build("shop", "m")
    finally: project.D, project.F, project.check.run = old[:3]; project.P.clear(); project.P.update(old[3])
    m = json.loads(out["manifest.json"]); m["readAt"] = day + "T00:00:00Z"; m["receivedAt"] = received or added; out["manifest.json"] = J(m)
    ds = Dataset(); ds.parse(data=out["graph.nq"], format="nquads")
    return dict(man=m, id=sha(out["manifest.json"]), trace=json.loads(out["trace.json"]), g=ds.graph(URIRef(m["graph"])), nq=out["graph.nq"], added=added)

same_reading = lambda m: (m["extract"], m["readAt"])            # RV16: a corrected mapping does not make another reading

# ---- RV7 to RV10: the facts graph ----
def facts(reading, decl, gone=()):
    """Types of things and raw bindings of one reading. `gone` holds what RV15 and RV16 withdraw."""
    m, g = reading["man"], reading["g"]; out, noted = set(), set(); inner = {t["node"] for t in reading["trace"] if "node" in t}
    for s, c in g.subject_objects(RDF.type):
        if str(s) not in inner: out.add(("type", s, RDF.type, c))
    hit = lambda k: next((x for x in (k, k + (same_reading(reading["man"]),)) if x in gone), None)   # RV16: every reading, or this one
    for b in decl.get("bindings", []):
        if b["contract"] != m["contractId"]: continue
        if "mapping" in b:
            for t in reading["trace"]:
                if t["mapping"] == b["mapping"] and "object" in t:
                    k = (m["sourceSystem"], m["contractId"], t["mapping"], t["subject"], t["object"])
                    if hit(k): noted.add(hit(k)); continue
                    x, y = (t["subject"], t["object"]) if b["from"] == "subject" else (t["object"], t["subject"]); out.add((b["name"], URIRef(x), URIRef(BIND + b["name"]), URIRef(y)))
        else:
            p = URIRef(next(f["property"] for f in m["fields"] if f["key"] == b["field"]))
            for v, val in g.subject_objects(p):
                for role in project.ROLE.values():
                    for x in g.objects(v, URIRef(project.full(role))):
                        k = (m["sourceSystem"], m["contractId"], b["field"], str(x), str(val))
                        if hit(k): noted.add(hit(k)); continue
                        out.add((b["name"], x, URIRef(BIND + b["name"]), Literal(str(val)[:10], datatype=XSD.date)))
    return out, noted
def latest(readings, decl, gone):
    """Latest answers only, for values and for the names that `positions` lists (RV10)."""
    single = {b["name"] for b in decl.get("bindings", []) if "field" in b} | {n for p in decl.get("positions", []) for n in p["required"] + p.get("optional", [])}
    got = [(r, *facts(r, decl, gone)) for r in readings]; best = {}
    for r, fs, _ in got:
        for n, s, p, o in fs:
            if n in single: k = (r["man"]["sourceSystem"], n, s); best[k] = max(best.get(k, ""), r["man"]["readAt"])
    return [(r, {(s, p, o) for n, s, p, o in fs if n not in single or best[r["man"]["sourceSystem"], n, s] == r["man"]["readAt"]}, noted) for r, fs, noted in got]
def query(g, text, engine):
    """One SELECT as sorted rows of text, in either engine."""
    if engine == "rdflib": rows = [{str(k): str(v) for k, v in r.asdict().items()} for r in g.query(text)]
    else:
        st = pyoxigraph.Store(); st.load(g.serialize(format="nt").encode(), format=pyoxigraph.RdfFormat.N_TRIPLES); res = st.query(text); names = [v.value for v in res.variables]
        rows = [{n: r[n].value for n in names if r[n] is not None} for r in res]
    return sorted(rows, key=J)

class View(Store):
    """The reference evaluator, reading facts graphs and naming results as RV19 does."""
    def __init__(self, decl, engine, **k):
        self.spec, self.engine = decl, engine
        p = decl["persistence"]; names = {"holds-at-a-time": "holds_at_time", "continues-until-terminated": "continues_until_terminated"}
        super().__init__([Decl(decl["predicate"], presumes=names.get(p["presumes"], p["presumes"]), closed_world_for=frozenset(p.get("closedWorldFor", [])), reconfirm_days=p.get("reconfirmDays"), cardinality="functional" if decl["cardinality"] == "one-object" else "many",
            accept_on_record=frozenset(decl["admission"]["acceptOnRecord"]), same_origin=tuple(map(tuple, decl["admission"]["sameOrigin"])), rules=tuple(Rule(r["id"], r["query"]) for r in decl.get("rules", [])))], **k)
    def prepared(self, parts, report=False):
        x = Graph(); m = lambda t: URIRef(self.rep(t)) if isinstance(t, URIRef) else t
        for gr in parts:
            for s, p, o in gr: x.add((m(s), p, m(o) if p != RDF.type else o))
        for spec in self.spec.get("positions", []):
            names = spec["required"] + spec.get("optional", [])
            for act in sorted(x.subjects(RDF.type, URIRef(spec["class"]))):
                vals = {n: set(x.objects(act, URIRef(BIND + n))) for n in names}; bad = [("position-ambiguous", n) for n in names if len(vals[n]) > 1] + [("position-missing", n) for n in spec["required"] if not vals[n]]
                bad += [("positions-not-distinct", "/".join(d)) for d in spec.get("distinct", []) if vals[d[0]] & vals[d[1]]]
                for code, n in bad if report else (): self.issue(code, str(act), n)
                for n in names if bad else (): x.remove((act, URIRef(BIND + n), None))
        return x
    def matches(self, G, rule, now):
        return {(r["s"], r["o"], tuple(r[k] for k in sorted(r) if k.startswith("support")), date.fromisoformat(r["eff"]) if "eff" in r else None) for r in query(G, rule.query, self.engine)}
    def derived(self, dc, rule, match, now):
        s, o, sup, eff = match; i = ident(NS, ["derived", dc.pred, rule.id, sha(rule.query), s, o, sorted(sup), str(eff) if eff else None])
        a = next((a for a in self.A if a.id == i), None)
        if not a: a = A(i, s, dc.pred, o, basis="Derived", rule=rule.id, supports=sup, effectiveFrom=eff, recordedAt=now); self.A.append(a)
        return a

def accept(d, by="Robin", at="2027-01-02T00:00:00Z"):
    body = {k: v for k, v in d.items() if k != "acceptance"}; return {**body, "acceptance": dict(by=by, at=at, sha256=sha(J(body)))}
def usable(d):
    """RV5 and RV6: None, or the report code."""
    if not d["acceptance"] or d["acceptance"]["sha256"] != sha(J({k: v for k, v in d.items() if k != "acceptance"})): return "not-accepted"
    for r in d.get("rules", []):
        for t in r["tests"]:
            g = Graph(); [g.add((URIRef(s), URIRef(p), URIRef(o))) for s, p, o in t["facts"]]
            if any((x["s"], x["o"]) == (t["subject"], t["object"]) for x in query(g, r["query"], "rdflib")) != t["holds"]: return "defective"
def in_use(readings, request):
    """RV1 and RV2: for each reading, the graph added last, or added last by the cut-off."""
    cut = request["cutOff"] or "9999"; day = {"then": lambda r: r["added"]}.get(request["asKnown"], lambda r: r["man"]["receivedAt"]); pick = {}
    for r in sorted((r for r in readings if day(r)[:10] <= cut), key=lambda r: (r["added"], r["id"])):
        k = r["man"]["contractId"], r["man"]["extract"], r["man"]["readAt"]; assert k not in pick or pick[k]["added"] < r["added"], "RVW-03"; pick[k] = r
    return sorted(pick.values(), key=lambda r: r["id"])
def run(readings, decl, request, decisions=(), statements=(), same=(), engine="rdflib"):
    valid("request", request); valid("declaration", decl); valid("decisions", dict(kind="decisions", version=V, decisions=list(decisions))); valid("statements", dict(kind="statements", version=V, statements=list(statements)))
    valid("readings", dict(kind="readings-in-use", version=V, readings=[dict(manifest=r["id"], addedAt=r["added"]) for r in readings]))
    cut = request["cutOff"] or "9999"; given, readings = readings, in_use(readings, request); REL = decl["predicate"]
    decisions = [d for d in decisions if d["at"][:10] <= cut]; statements = [s for s in statements if s["madeAt"][:10] <= cut]; report = []; asserted = {}; claim = {}; named = {}
    whole = {}                                                 # a decision may name a claim of a graph that no longer counts
    for r in given:
        m = r["man"]; whole[r["id"]] = m; ns = m["graph"].split("graph/")[0]; counts = r in readings
        for t in r["trace"]:
            if "object" not in t: continue
            i = ident(ns, ["assertion", m["graph"], r["id"], t["subject"], t["predicate"], t["object"]]); claim.setdefault(i, set()).add((m["sourceSystem"], m["contractId"], t["mapping"], t["subject"], t["object"]))
            named[i] = m
            if not counts: continue
            a = asserted.setdefault(i, dict(id=i, subject=t["subject"], predicate=t["predicate"], object=t["object"], basis="Asserted", source=m["sourceSystem"], graph=m["graph"], manifest=r["id"], extract=m["extract"], places=[], observedAt=m["readAt"][:10], recordedAt=r["added"], start=None, declaration=None))
            a["places"].append(dict(at=t["at"], position=t["position"]))
    value = {}                                                 # value node -> what it says
    for r in given:
        keys = {f["property"]: f["key"] for f in r["man"]["fields"]}
        for v, p, val in r["g"]:
            if str(p) in keys:
                for role in project.ROLE.values():
                    for x in r["g"].objects(v, URIRef(project.full(role))): value[str(v)] = (r["man"]["sourceSystem"], r["man"]["contractId"], keys[str(p)], str(x), str(val))
    who = {x["name"]: x for x in request["deciders"]}; lift = {d["target"]["decision"]: d for d in decisions if d["kind"] == "withdraw" and d["by"] in who}; gone, why = set(), {}
    stands = lambda i: not (i in lift and stands(lift[i]["id"]))                     # a withdrawal can be withdrawn
    def may(d, ks): w = who[d["by"]]; return all(k[0] in w.get("sources", [k[0]]) for k in ks) and ("predicates" not in w or d["kind"] != "reject" or REL in w["predicates"])
    for d in decisions:
        if d["by"] not in who: report.append(dict(code="decision-not-applied", decision=d["id"])); continue
        if d["kind"] != "retract" or not stands(d["id"]): continue
        ks = claim.get(d["target"].get("assertion"), set()) | ({value[d["target"]["value"]]} if d["target"].get("value") in value else set())
        if not ks or not may(d, ks): ks = set(); report.append(dict(code="decision-not-applied", decision=d["id"]))
        if d.get("scope", "this-reading") == "this-reading":
            m = whole[d["target"]["manifest"]] if "manifest" in d["target"] else named[d["target"]["assertion"]]; ks = {k + (same_reading(m),) for k in ks}
        gone |= ks; why.update({k: d for k in ks})
    fault = usable(decl) or ("not-accepted" if request["asKnown"] == "then" and decl["acceptance"]["at"][:10] > cut else None); st = View(decl, engine, identity=same)
    if fault: report.append(dict(code=fault, predicate=REL))
    for r, fs, noted in latest(readings, decl, gone):
        g = Graph(); [g.add(f) for f in fs]; st.layers.append((Extract(r["id"], r["man"]["sourceSystem"], date.fromisoformat(r["man"]["readAt"][:10])), g))
        for k in noted:
            if len(k) == 5 and r["man"]["readAt"] > why[k]["at"]: report.append(dict(code="retracted-repeated", decision=why[k]["id"], manifest=r["id"]))
    cause = lambda i: next((why[x] for k in claim.get(i, ()) for x in (k, k + (same_reading(named[i]),)) if x in why), None)
    for i, a in list(asserted.items()):                        # what a source claims outright
        if a["predicate"] != REL or fault: continue
        a["declaration"] = decl["version"]; e = Extract(a["manifest"], a["source"], date.fromisoformat(a["observedAt"])); st.add(A(i, a["subject"], REL, a["object"], extract=e, recordedAt=date.fromisoformat(a["recordedAt"][:10]), status="Rejected" if cause(i) else "Recorded"))
    nodes = {x for a in asserted.values() for x in (a["subject"], a["object"])}
    for s in statements:
        if not {s["subject"], s["object"]} <= nodes: report.append(dict(code="statement-unknown-thing", person=s["person"])); continue
        i = ident(NS, ["statement", s["person"], s["subject"], s["predicate"], s["object"], s["madeAt"][:10], s.get("start"), s.get("end")])
        st.add(A(i, s["subject"], s["predicate"], s["object"], source="person:" + s["person"], observedAt=date.fromisoformat(s["madeAt"][:10]), recordedAt=date.fromisoformat(s["madeAt"][:10]), effectiveFrom=date.fromisoformat(s["start"]) if "start" in s else None))
        asserted[i] = dict(id=i, subject=s["subject"], predicate=s["predicate"], object=s["object"], basis="Asserted", source="person:" + s["person"], observedAt=s["madeAt"][:10], recordedAt=s["madeAt"], start=s.get("start"), declaration=decl["version"])
    edges = {}; ev = []
    if not fault: st.evaluate(date.fromisoformat(request["date"]))
    for a in st.A:
        if a.basis == "Derived": asserted[a.id] = dict(id=a.id, subject=a.s, predicate=a.p, object=a.o, basis="Derived", rule=a.rule, supports=sorted(a.supports), start=str(a.effectiveFrom) if a.effectiveFrom else None, declaration=decl["version"])
        ev.append(dict(assertion=a.id, status=a.status, state=None if fault else {"not_yet": "Not yet"}.get(a.timing, (a.timing or "").capitalize()), end=None, reasons=["retracted: " + cause(a.id)["id"]] if a.basis == "Asserted" and "manifest" in asserted[a.id] and cause(a.id) else [], **({"restsOn": sorted(a.supports)} if a.basis == "Derived" else {})))
        if not fault and a.timing == "current" and a.status == "Accepted": edges.setdefault(st.key(a), []).append(a)
    for i, a in asserted.items():
        if a["predicate"] != REL or fault and "manifest" in a:
            d = cause(i); ev.append(dict(assertion=i, status="Rejected" if d else "Recorded", state=None, end=None, reasons=["retracted: " + d["id"]] if d else []))
    for p in sorted({a["predicate"] for a in asserted.values()} - {REL}): report.append(dict(code="no-declaration", predicate=p))
    report += [dict(code=c, thing=x, name=n) for c, x, n in st.issues]; rel = []
    for (s, p, o), sup in edges.items():
        starts = {str(a.effectiveFrom) for a in sup if a.effectiveFrom}
        if len(starts) > 1: report.append(dict(code="starts-disagree", subject=s, object=o, starts=sorted(starts)))
        rel.append(dict(subject=s, predicate=p, object=o, start=starts.pop() if len(starts) == 1 else None, assertions=sorted(a.id for a in sup), **({"omits": decl["projectionNote"]} if "projectionNote" in decl else {})))
    order = lambda xs: sorted(xs, key=J)
    for a in asserted.values():
        if "places" in a: a["places"] = order(a["places"])
    out = {"assertions.json": order(asserted.values()), "evaluation.json": order(ev), "relations.json": order(rel), "entailed.json": []}
    for n, v in out.items(): valid(n[:-5], v)
    texts = {n: J(v) for n, v in out.items()}; h = lambda v: sha(J(v))
    man = dict(layer="relations", version=V, date=request["date"], cutOff=request["cutOff"], asKnown=request["asKnown"], graphs=sorted({r["man"]["graph"] for r in readings}), matched=order(sorted(c) for c in {frozenset(c) for c in st.cluster.values()}), report=order(report), files={n: sha(t) for n, t in texts.items()}, engine=engine,
               inputs=dict(request=h(request), readings=h(sorted([r["id"], r["added"]] for r in given)), declarations=[h(decl)], decisions=h(decisions) if decisions else None, statements=h(statements) if statements else None, identityView=h(same) if same else None))
    return {**texts, "manifest.json": J(valid("manifest", man))}

# ---- the example ----
def main():
    FIRST = [["O-1", "ACME", "GLOBEX", "2026-11-02"], ["O-2", "ACME", "ACME-LTD", "2026-11-03"], ["O-3", "INITECH", None, "2026-11-04"], ["O-4", "INITECH", "GLOBEX", "2026-11-05"], ["O-5", "HOOLI", "ACME", "2026-11-06"]]
    LATER = [["O-1", "ACME", "GLOBEX", "2026-11-02"], ["O-4", "INITECH", "GLOBEX", "2026-11-05"], ["O-5", "HOOLI", "ACME", "2026-11-16"]]
    r1, r2 = reading(FIRST, "2027-01-03", "2027-01-03T08:00:00Z"), reading(LATER, "2027-01-10", "2027-01-10T08:00:00Z"); both = [r1, r2]
    party = lambda c: f"{project.NS}id/{uuid.uuid5(space(project.NS), J(['thing', CID, 'ent:party', c]))}"; order_ = lambda c: f"{project.NS}id/{uuid.uuid5(space(project.NS), J(['thing', CID, 'ent:order', c]))}"
    decl = accept(json.loads((here/"declaration.purchased-from.json").read_text()))
    req = lambda day="2027-01-15", cut=None, who=("Robin",), ask="then": dict(kind="relational-view-request", version=V, date=day, cutOff=cut, asKnown=ask if cut else None, namespace=NS, deciders=[w if isinstance(w, dict) else dict(name=w) for w in who])
    def edges(out): return {(next(c for c in CODES if party(c) == e["subject"]), next(c for c in CODES if party(c) == e["object"]), e["start"]) for e in json.loads(out["relations.json"])}
    CODES = ["ACME", "ACME-LTD", "GLOBEX", "HOOLI", "INITECH"]; codes = lambda out: [r["code"] for r in json.loads(out["manifest.json"])["report"]]
    same = [(party("ACME"), party("ACME-LTD"))]; rep = min(party("ACME"), party("ACME-LTD")); ACME = next(c for c in CODES if party(c) == rep)
    buyer4 = next(t for t in r1["trace"] if t["mapping"] == "att:order.buyer" and t["subject"] == order_("O-4"))
    claim4 = ident(project.NS, ["assertion", r1["man"]["graph"], r1["id"], buyer4["subject"], buyer4["predicate"], buyer4["object"]])
    wrong = dict(id="dec-1", kind="retract", target=dict(assertion=claim4), scope="this-source", reason="The buyer was entered by mistake.", by="Robin", at="2027-01-05T09:00:00Z")
    date5 = next(t["node"] for t in r2["trace"] if t["mapping"] == "att:order.date" and t["value"] == "2026-11-16")
    baddate = dict(id="dec-2", kind="retract", target=dict(value=date5, manifest=r2["id"]), scope="this-reading", reason="The new date is a typing error.", by="Robin", at="2027-01-11T09:00:00Z")
    says = lambda who: dict(person=who, subject=party("INITECH"), predicate=REL, object=party("HOOLI"), madeAt="2027-01-12T09:00:00Z", start="2026-12-01")
    results = []
    def check(name, ok, detail=""): results.append(bool(ok)); print("%s  %s%s" % ("pass" if ok else "FAIL", name, "\n      -> " + str(detail) if detail != "" else ""))

    plain = run(both, decl, req()); q = decl["rules"][0]["query"]; raw = Dataset(); raw.parse(data=r1["nq"], format="nquads")
    labelled = {str(x) for x in r1["g"].objects(None, URIRef(project.RDFS + "label"))}
    check("The rule finds nothing in the projected file as it stands (gap 3)", not query(r1["g"], q, "rdflib") and not query(raw, q, "rdflib"))
    check("Buyer and seller have one label, and the mapping still tells them apart (gap 4)", labelled == {"party"} and ("ACME", "GLOBEX", "2026-11-02") in edges(plain), edges(plain))
    check("A missing seller gives no edge, and no edge is turned round", not any("INITECH" in e[0] and e[1] != "GLOBEX" for e in edges(plain)) and not any(e[0] == "GLOBEX" for e in edges(plain)))
    check("A corrected date replaces the old one, in the same source", ("HOOLI", "ACME", "2026-11-16") in edges(plain) and ("HOOLI", "ACME", "2026-11-06") in edges(run([r1], decl, req())))
    check("The first claims stay on record after the correction", {a["manifest"] for a in json.loads(plain["assertions.json"]) if "manifest" in a} == {r1["id"], r2["id"]})
    m = run(both, decl, req(), same=same)
    check("A match makes one party of two, so order 2 has one party as buyer and seller", "positions-not-distinct" in codes(m) and ("ACME", "ACME-LTD", "2026-11-03") in edges(plain) and len(edges(m)) == len(edges(plain)) - 1 and (ACME, "GLOBEX", "2026-11-02") in edges(m), sorted(edges(m)))
    t = run(both, decl, req(), decisions=[wrong])
    check("A retraction removes the edge, stands against the repeat, and is reported (RV16)", not any(e[0] == "INITECH" for e in edges(t)) and "retracted-repeated" in codes(t))
    check("The retracted claims stay on record as Rejected, with the decision", sum(e["status"] == "Rejected" and e["reasons"] == ["retracted: dec-1"] for e in json.loads(t["evaluation.json"])) == 2)
    undo = dict(id="dec-3", kind="withdraw", target=dict(decision="dec-1"), reason="The buyer was right after all.", by="Robin", at="2027-01-13T09:00:00Z")
    check("Withdrawing the retraction brings the edge back", edges(run(both, decl, req(), decisions=[wrong, undo])) == edges(plain))
    check("As known on 12 January, the retraction still applies", not any(e[0] == "INITECH" for e in edges(run(both, decl, req("2027-01-12", "2027-01-12"), decisions=[wrong, undo]))))
    check("As known on 4 January, it was not yet made", any(e[0] == "INITECH" for e in edges(run(both, decl, req("2027-01-04", "2027-01-04"), decisions=[wrong, undo]))))
    once = {**wrong, "id": "dec-4", "scope": "this-reading"}; v = run(both, decl, req(), decisions=[once])
    check("A retraction of one reading leaves the later reading to count (RV16)", edges(v) == edges(plain) and "retracted-repeated" not in codes(v) and sum(e["status"] == "Rejected" for e in json.loads(v["evaluation.json"])) == 1)
    silent = {k: x for k, x in once.items() if k != "scope"}
    check("One that does not state its scope means that reading (RV16)", edges(run(both, decl, req(), decisions=[silent])) == edges(plain))
    again = {**undo, "id": "dec-5", "target": dict(decision="dec-3"), "at": "2027-01-14T09:00:00Z"}
    check("A withdrawal can itself be withdrawn, in any order of the file (RV17)", all(edges(run(both, decl, req(), decisions=ds)) == edges(t) for ds in ([wrong, undo, again], [again, undo, wrong])))
    check("A person named for another source cannot retract this one's claim (RV17)", edges(run(both, decl, req(who=[dict(name="Robin", sources=["crm"])]), decisions=[wrong])) == edges(plain))
    n = run(both, decl, req(who=()), decisions=[wrong])
    check("A decision by someone the request does not name is not applied, and is reported (RV17)", edges(n) == edges(plain) and "decision-not-applied" in codes(n))
    check("A retracted value gives way to the one before it (RV15)", ("HOOLI", "ACME", "2026-11-06") in edges(run(both, decl, req(), decisions=[baddate])))
    robin, sam = (run(both, decl, req(), statements=[says(w)]) for w in ("Robin", "Sam"))
    check("A person's statement counts only if the declaration accepts that person (RV18)", ("INITECH", "HOOLI", "2026-12-01") in edges(robin) and edges(sam) == edges(plain) and any(a.get("source") == "person:Sam" for a in json.loads(sam["assertions.json"])))
    changed = {**decl, "cardinality": "one-object"}; x = run(both, changed, req())
    check("A declaration changed after it was accepted gives no edge (RV5)", not edges(x) and "not-accepted" in codes(x))
    turned = accept({**decl, "rules": [{**decl["rules"][0], "query": q.replace("bind:buyer ?s", "bind:buyer ?o").replace("bind:seller ?o .", "bind:seller ?s .")}]}); x = run(both, turned, req())
    check("A rule that turns the relation round fails its own tests (RV6)", not edges(x) and "defective" in codes(x))
    full = dict(decisions=[wrong, baddate], statements=[says("Robin")], same=same); one = run(both, decl, req(), **full)
    two = run(both[::-1], decl, req(), decisions=full["decisions"][::-1], statements=full["statements"], same=same)
    body = ("assertions.json", "evaluation.json", "relations.json", "entailed.json")
    check("The order of the readings and decisions changes no output", all(one[k] == two[k] for k in body) and codes(one) == codes(two))
    ox = run(both, decl, req(), engine="pyoxigraph", **full)
    check("A second SPARQL engine gives the same bytes", all(one[k] == ox[k] for k in body) and codes(one) == codes(ox))
    a, b = (run(both, decl, req(d), **full)["assertions.json"] for d in ("2027-01-15", "2027-02-15"))
    check("The same claims are on record whatever date is asked about", a == b)
    if "--write" in sys.argv:
        for k, v in one.items(): (here/k).write_text(v)
    elif (here/"manifest.json").exists(): check("The files beside this script are what it gives", all((here/k).read_text() == v for k, v in one.items()))
    print("%d of %d pass" % (sum(results), len(results))); return all(results)

if __name__ == "__main__": sys.exit(not main())

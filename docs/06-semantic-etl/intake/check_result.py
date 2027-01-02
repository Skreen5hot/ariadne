"""A second, small derivation of the acceptance cases. Not the Executor: one entity, and only what the cases use.
Run: python3 check_result.py (needs jsonschema). --contracts DIR writes each contract, to check it with the NSC validator."""
import csv, hashlib, io, json, pathlib, re, sys
from datetime import date
from decimal import Decimal
from jsonschema import Draft202012Validator
here = pathlib.Path(__file__).resolve().parent; SCHEMA = Draft202012Validator(json.loads((here/"executor-result.schema.json").read_text()))
J = lambda v: json.dumps(v, separators=(",", ":"), ensure_ascii=False, sort_keys=True); sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
class Num(str): pass                                            # a JSON number as written
MISSING = object()
class Refused(Exception): pass

def contract(r):
    L = lambda e: dict(language="column", expression=e) if r.get("csv") else dict(language="json-pointer", expression="/" + e)
    def att(short, o):
        v = dict(kind=o.get("kind", "string"), cardinality=dict(min=o.get("min", 0), max=o.get("max", 1)))
        if v["kind"] == "reference": v.update(targetEntity="ent:item", containment="referenced")
        if "unit" in o: v["unit"] = o["unit"]
        a = dict(id="att:item." + short, name=short, discoveryStatus="declared", source=dict(locator=dict(L(short), confidence="authoritative")), value=v, absence={**dict(missing="no-observation", null="no-value", emptyString="no-value", emptyArray="no-value"), **o.get("absence", {})})
        for k in ("normalization", "constraints"):
            if k in o: a[k] = o[k]
        return a
    atts = [att("id", dict(min=1, **r.get("id", {}))), *(att(m["short"], {"min": int(m["short"] in r.get("key", [])), **m}) for m in r.get("more", [])), att("x", r.get("x", {}))]; key = r.get("key", ["id"])
    col = dict(id="col:item", entity="ent:item", locator=dict(language="rows", expression="*", confidence="authoritative") if r.get("csv") else dict(language="jsonpath", expression="$.items[*]", confidence="authoritative"), discoveryStatus="declared", artifact="art:data")
    rc = {**({"transportArtifactRules": r["rules"]} if "rules" in r else {}), **({"partialRecordPolicy": r["partialRecordPolicy"]} if "partialRecordPolicy" in r else {})}
    if rc: col["recordClassification"] = rc
    kinds = ["observation", "rejected"] + (["transport-artifact"] if "rules" in r else [])
    c = dict(contractVersion="1.2" if "unit" in r.get("x", {}) else "1.1", kind="normalized-source-contract", profile="nsc-exec/2", contractId="nsc:example:cases",
        source=dict(system="invented", extractKind="csv" if r.get("csv") else "json", artifacts=[dict(id="art:data", role="instance-snapshot", name="data.csv" if r.get("csv") else "data.json", mediaType="text/csv" if r.get("csv") else "application/json", encoding="utf-8", sha256="0" * 64 if r.get("broken") == "digest" else sha(r["source"]))]),
        collections=[col], entities=[dict(id="ent:item", name="item", discoveryStatus="declared", attributes=atts, identity=dict(strategy="composite" if len(key) > 1 else "direct", components=["att:item." + k for k in key], collisionPolicy=r.get("collisionPolicy", "report")))],
        validation={**dict(failOnUnknownEntity=False, failOnUnknownAttribute=False, failOnUnresolvedReference=False, failOnIdentityCollision=False), **r.get("flags", {}), "accounting": dict(inputUnit="row" if r.get("csv") else "object", requireCompleteAccounting=True, silentDropAllowed=False, classifications=kinds)},
        provenance=dict(generator="semantic-etl-cases", generatedAt="2027-01-02T00:00:00Z"))
    if "failurePolicy" in r: c["normalization"] = dict(deterministic=True, closedOperationVocabulary=True, failurePolicy=r["failurePolicy"])
    if r.get("broken") == "contract": del c["entities"]
    if "dialect" in r: c["source"]["artifacts"][0]["dialect"] = r["dialect"]
    return c

# ---- reading, forms and operations ----
def once(pairs):
    if len({k for k, _ in pairs}) < len(pairs): raise Refused("EXE-03")
    return dict(pairs)
def text(v): return str(v) if isinstance(v, str) else "true" if v is True else "false" if v is False else "{" + ",".join(json.dumps(k) + ":" + inner(x) for k, x in v.items()) + "}" if isinstance(v, dict) else "[" + ",".join(inner(x) for x in v) + "]"
def inner(v): return "null" if v is None else str(v) if isinstance(v, Num) else json.dumps(v, ensure_ascii=False) if isinstance(v, str) else text(v)
typ = lambda v: "number" if isinstance(v, Num) else "string" if isinstance(v, str) else "boolean" if isinstance(v, bool) else "list" if isinstance(v, list) else "object"
FORM = dict(integer=r"0|-?[1-9][0-9]*", decimal=r"0(\.[0-9]+)?|-?[1-9][0-9]*(\.[0-9]+)?|-?0\.[0-9]*[1-9][0-9]*", boolean="true|false")
def fits(v, kind):
    if isinstance(v, Num): return kind in ("string", "decimal") or kind == "integer" and Decimal(v) == Decimal(v).to_integral()
    if isinstance(v, bool): return kind in ("string", "boolean")
    if not isinstance(v, str): return kind == "object"
    if kind in FORM: return bool(re.fullmatch(FORM[kind], v, re.A))
    if kind == "date":
        try: return bool(re.fullmatch(r"\d{4}-\d\d-\d\d", v, re.A)) and bool(date.fromisoformat(v))
        except ValueError: return False
    return kind in ("string", "reference")
def operate(op, v):
    """The new value, or None when the operation cannot run."""
    if not isinstance(v, str) or isinstance(v, Num): return None
    if op["operation"] == "trim": return v.strip()
    if op["operation"] == "coalesce": return v or next(a for a in op["arguments"] if a not in (None, ""))
    assert op["operation"] == "parse-date" and op["format"] == "DD/MM/YYYY", "not covered"
    m = re.fullmatch(r"(\d\d)/(\d\d)/(\d{4})", v, re.A)
    try: return date(int(m[3]), int(m[2]), int(m[1])).isoformat() if m else None
    except ValueError: return None
def find(m, loc): return m.get(loc["expression"].lstrip("/"), MISSING)
empty = lambda v: "missing" if v is MISSING else "null" if v is None else "emptyString" if v == "" else "emptyArray" if v == [] else None

def execute(r):
    c = contract(r); raw = r["source"]; nsc = r.get("nsc", "0.4 with revision draft 2")
    if "limit" in r and len(raw.encode()) > r["limit"]: raise Refused("EXE-05")
    if "entities" not in c or c["contractVersion"] == "1.2" and nsc == "0.4": raise Refused("EXE-01")      # NSC v0.4 itself refuses value.unit (NSC-S01)
    if len(c["source"]["artifacts"][0].get("dialect", {}).get("delimiter", ",")) != 1: raise Refused("EXE-04")   # valid for NSC, and E6 has no rule for it
    if sha(raw) != c["source"]["artifacts"][0]["sha256"]: raise Refused("EXE-02")
    if r.get("csv"): got = [(f"row {i}", x) for i, x in enumerate(csv.DictReader(io.StringIO(raw, newline="")), 1)]
    else: got = [(f"/items/{i}", x) for i, x in enumerate(json.loads(raw, parse_int=Num, parse_float=Num, object_pairs_hook=once)["items"])]
    ent = c["entities"][0]; col = c["collections"][0]; rc = col.get("recordClassification", {}); W = lambda at: dict(artifact="art:data", collection=col["id"], at=at); F = []
    def note(code, severity="error", **k): F.append(dict(code=code, severity=severity, **k))
    transport, obs, rejected, unread = [], [], [], {}
    for at, m in got:
        def holds(t):
            vs = [find(m, l) for l in t["locators"]]; op = t["operator"]
            if op == "all-empty": return all(empty(v) for v in vs)
            if op == "any-empty": return any(empty(v) for v in vs)
            if op == "exists": return all(v is not MISSING for v in vs)
            if op == "matches": return all(typ(v) == "string" and re.search(t["pattern"], v) for v in vs)
            same = {int: "number", float: "number", str: "string", bool: "boolean"}[type(t["value"])]; return all(v is not MISSING and typ(v) == same and text(v) == str(t["value"]) for v in vs)
        rule = next((i for i, t in enumerate(rc.get("transportArtifactRules", [])) if holds(t)), None)
        if rule is not None: transport.append(dict(rule=rule, content=text(m), **W(at))); continue
        known = {a["source"]["locator"]["expression"].lstrip("/") for a in ent["attributes"]}
        for k, v in m.items():
            if k in known: continue
            for p in ([f"/{k}/*/{q}" for e in v for q in e] if isinstance(v, list) else ["/" + k]): unread[p] = unread.get(p, 0) + 1
        st = {}; why = []
        for a in ent["attributes"]:
            k = a["value"]["kind"]; card = a["value"]["cardinality"]; key = a["id"] in ent["identity"]["components"]; w = dict(attribute=a["id"], artifact="art:data", at=at); v = find(m, a["source"]["locator"]); absent = empty(v); act = a["absence"][absent] if absent else None
            if act and (act != "preserve" or absent in ("missing", "null")):
                st[a["id"]] = dict(absence=absent, means="no-observation" if act == "no-observation" or act == "preserve" and absent == "missing" else "no-value")
                if act in ("error", "not-applicable") and not (key and act == "error"): note("NSC-E07", "error" if act == "error" else "warning", **w)
                if card["min"] and not key: note("NSC-E04", **w)
                if key: why.append(dict(reason="absence-error" if act == "error" else "no-identifier", attribute=a["id"]))
                continue
            vals = []
            for i, x in enumerate(v if isinstance(v, list) else [v]):
                pos = dict(position=i); ew = {**w, **(pos if isinstance(v, list) else {})}
                if isinstance(v, list) and x == "" and a["absence"]["emptyString"] != "preserve":
                    vals.append(dict(status="gap", absence="emptyString", means="no-observation" if a["absence"]["emptyString"] == "no-observation" else "no-value", **pos))
                    if a["absence"]["emptyString"] == "error": note("NSC-E07", **ew)
                    continue
                supplied = False; failed = None; y = x
                for n, op in enumerate(a.get("normalization", [])):
                    z = operate(op, y)
                    if z is None: failed = dict(operation=n, given=text(y)); break
                    supplied |= op["operation"] == "coalesce" and y == ""; y = z
                extra = dict(supplied=True) if supplied else {}
                if failed: vals.append(dict(status="misfit", text=text(x), failed=failed, **pos, **extra)); note("NSC-E05", operation=failed["operation"], **ew); continue
                if not fits(y, k): vals.append(dict(status="misfit", text=text(y), **pos, **extra)); note("NSC-E02", kind=k, **ew); continue
                vals.append(dict(status="accepted", value=text(y), **pos, **extra))
                top = a.get("constraints", {}).get("maximum")
                if top is not None and Decimal(text(y)) > top: note("NSC-E03", **ew)
                if supplied and (key or k == "reference"): note("NSC-E09", **ew)
            st[a["id"]] = dict(source=dict(type=typ(v), text=text(v)), values=vals); count = sum(x["status"] != "gap" for x in vals)
            if not key and (count < card["min"] or card["max"] != "*" and count > card["max"]): note("NSC-E04", **w)
            if key and not (len(vals) == 1 and vals[0]["status"] == "accepted" and not vals[0].get("supplied")):
                why.append(dict(reason="identity-misfit" if any(x["status"] == "misfit" for x in vals) else "identity-supplied" if any(x.get("supplied") for x in vals) else "no-identifier", attribute=a["id"]))
        for a in ent["attributes"]:
            u = a["value"].get("unit")
            if not u or "values" not in st[a["id"]]: continue
            if "attribute" in u:
                ok = [x for x in st[u["attribute"]].get("values", []) if x["status"] == "accepted" and not x.get("supplied")]; u = dict(text=ok[0]["value"]) if len(ok) == 1 else dict(unknown=True)
                if "unknown" in u: note("NSC-E10", "warning", attribute=a["id"], artifact="art:data", at=at)
            for x in st[a["id"]]["values"]: x["unit"] = u
        if why: rejected.append(dict(entity=ent["id"], reasons=why, states=st, **W(at))); continue
        ids = [st[i]["values"][0]["value"] for i in ent["identity"]["components"]]; obs.append((ids[0] if len(ids) == 1 else J(ids), at, st))
    recs = {}; [recs.setdefault(i, []).append((at, st)) for i, at, st in obs]; collisions = []; kind = {a["id"]: a["value"]["kind"] for a in ent["attributes"]}
    def said(a, s):                                            # what counts for agreement: None says nothing
        if "values" not in s: return None if s["means"] == "no-observation" else "no value"
        return J([[x["status"], str(Decimal(x["value"]).normalize()) if x["status"] == "accepted" and kind[a] in ("integer", "decimal") else x.get("value", x.get("text", ""))] for x in s["values"]])
    for i, os_ in sorted(recs.items()):
        fields = []
        for a in sorted(kind):
            by = {}
            for at, st in os_:
                s = said(a, st[a])
                if s is not None: by.setdefault(s, []).append((at, st[a]))
            if len(by) > 1: fields.append(dict(attribute=a, outcomes=sorted((dict(places=[dict(artifact="art:data", at=at) for at, _ in xs], **(dict(values=xs[0][1]["values"]) if "values" in xs[0][1] else dict(means="no-value"))) for xs in by.values()), key=lambda o: o["places"][0]["at"])))
        if fields:
            pol = ent["identity"]["collisionPolicy"]; collisions.append(dict(entity=ent["id"], identifier=i, policy=pol, fields=fields)); note("NSC-E01", "error" if pol == "error" else "warning", entity=ent["id"], identifier=i)
    bad = {x["identifier"] for x in collisions if x["policy"] == "error"}
    for i in bad: rejected += [dict(entity=ent["id"], reasons=[dict(reason="collision")], states=st, **W(at)) for at, st in recs.pop(i)]
    refs = []; nref = dict(resolved=0, unresolved=0, absent=0, noObservation=0)
    for i, os_ in recs.items():
        for at, st in os_:
            for a in (a for a in kind if kind[a] == "reference"):
                if "values" not in st[a]: nref["noObservation" if st[a]["means"] == "no-observation" else "absent"] += 1; continue
                for x in st[a]["values"]:
                    if x["status"] != "accepted" or x.get("supplied"): nref["absent"] += 1; continue
                    hit = x["value"] in recs; nref["resolved" if hit else "unresolved"] += 1; refs.append(dict(entity=ent["id"], at=at, attribute=a, position=x["position"], key=x["value"], resolved=hit))
    for p, n in unread.items(): note("NSC-E08", "warning", path=p, count=n, unknown="entity" if "*" in p else "attribute")
    least = {a["id"]: a["value"]["cardinality"]["min"] for a in ent["attributes"]}
    partial = sorted(i for i, os_ in recs.items() if any(any(x["status"] == "misfit" for x in s.get("values", [])) or sum(x["status"] != "gap" for x in s.get("values", [])) < least[a] for _, st in os_ for a, s in st.items()))
    pol = rc.get("partialRecordPolicy", "report"); V = c["validation"]; codes = {f["code"] for f in F if f["severity"] == "error"} & {"NSC-E02", "NSC-E03", "NSC-E04", "NSC-E05", "NSC-E07", "NSC-E09"}; why = []
    if c.get("normalization", {}).get("failurePolicy") == "fail" and codes: why.append(dict(rule="failurePolicy", codes=sorted(codes)))
    if pol == "error" and partial: why.append(dict(rule="partialRecordPolicy"))
    if V["failOnIdentityCollision"] and collisions: why.append(dict(rule="failOnIdentityCollision", codes=["NSC-E01"]))
    if V["failOnUnresolvedReference"] and nref["unresolved"]: why.append(dict(rule="failOnUnresolvedReference"))
    for flag, u in (("failOnUnknownAttribute", "attribute"), ("failOnUnknownEntity", "entity")):
        if V[flag] and any(f.get("unknown") == u for f in F): why.append(dict(rule=flag, codes=["NSC-E08"]))
    nobs = len(got) - len(transport) - len(rejected); assert nobs == sum(map(len, recs.values())), "the counts do not add up"; order = lambda xs: sorted(xs, key=J)
    loss = [dict(attribute=a, rejected=sum(a in x["states"] for x in rejected), misfits=sum(x["status"] == "misfit" for os_ in recs.values() for _, st in os_ for x in st[a].get("values", [])), unresolved=sum(x["attribute"] == a and not x["resolved"] for x in refs)) for a in sorted(kind)]
    out = dict(kind="executor-result", version="executor-result/draft-1", inputs=dict(contract=dict(id=c["contractId"], sha256=sha(J(c)), fileSha256=sha(json.dumps(c, indent=1 if r.get("reformat") else None))), artifacts=[dict(id="art:data", sha256=sha(raw))], targets=[], nsc=nsc, unicode="17.0", unicodeDependent=False, executor="model", validator="none"),
        publishable=not why, reasons=order(why), records=[dict(entity=ent["id"], identifier=i, observations=[dict(states=st, **W(at)) for at, st in os_]) for i, os_ in sorted(recs.items())], references=sorted(refs, key=lambda x: (x["at"], x["attribute"], x["position"])), rejected=sorted(rejected, key=lambda x: x["at"]), transportArtifacts=transport, collisions=collisions,
        findings=F, partialRecords=dict(count=len(partial), **({} if pol == "accept" else dict(list=[dict(entity=ent["id"], identifier=i) for i in partial]))),
        counts=dict(collections=[dict(collection=col["id"], matches=len(got), observations=nobs, transportArtifacts=len(transport), rejected=len(rejected))], entities=[dict(entity=ent["id"], records=len(recs), repeatedObservations=nobs - len(recs), recordsInCollision=len(collisions))], references=nref), fieldLosses=loss)
    SCHEMA.validate(out); return out

def differs(want, got, at=""):
    if isinstance(want, dict):
        if not isinstance(got, dict): return [f"{at}: {got!r}"]
        return [d for k, v in want.items() for d in (differs(v, got[k], f"{at}.{k}") if k in got else [f"{at}.{k} is missing"])]
    if isinstance(want, list): return [f"{at}: {len(got)} entries, expected {len(want)}: {J(got)[:300]}"] if len(want) != len(got) else [d for i, (w, g) in enumerate(zip(want, got)) for d in differs(w, g, f"{at}[{i}]")]
    return [] if want == got and type(want) == type(got) else [f"{at}: {got!r}, expected {want!r}"]
if __name__ == "__main__":
    good = runs = 0; cases = json.loads((here/"acceptance-cases.json").read_text())["cases"]; out = pathlib.Path(sys.argv[2]) if "--contracts" in sys.argv else None
    for c in cases:
        if c.get("notRun"): print(f"not run  {c['case']}  {c['about']}"); continue
        for n, r in enumerate(c["runs"], 1):
            runs += 1; want = dict(r["expect"]); gone = want.pop("absent", [])
            if out: (out/f"{c['case']}-{n}.json").write_text(json.dumps(contract(r)))
            try: got = execute(r)
            except Refused as x: got = dict(refusal=str(x))
            if "sameComputedDigest" in want: a, b = (execute({**r, "reformat": x})["inputs"]["contract"] for x in (True, False)); got = dict(sameComputedDigest=a["sha256"] == b["sha256"], sameFileDigest=a["fileSha256"] == b["fileSha256"])
            if "findings" in want and "findings" in got: got["findings"] = sorted([f for f in got["findings"] if f["code"] != "NSC-E01"], key=lambda f: (f["code"], f.get("path", ""), f.get("at", "")))
            bad = differs(want, got) + [f"{g} is there" for g in gone if g.split(".")[1] in got[g.split(".")[0]]]; good += not bad
            print(f"{'FAIL' if bad else 'pass'}     {c['case']}.{n}  {c['about']}" + "".join("\n           " + b for b in bad))
    print(f"{good} of {runs} runs pass; {sum(bool(c.get('notRun')) for c in cases)} cases not run"); sys.exit(good != runs)

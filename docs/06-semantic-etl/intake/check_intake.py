"""A small model of intake-and-repeat-extracts-draft-1.md, on invented data. Not the service.
Run: python3 check_intake.py (needs jsonschema). --contracts DIR writes a contract and its renewal, to check them with the NSC validator."""
import copy, json, pathlib, sys
from jsonschema import Draft202012Validator
here = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from check_result import J, contract, execute, sha
RUN = Draft202012Validator(json.loads((here/"run-record.schema.json").read_text()))

def digest(c): c = copy.deepcopy(c); c["provenance"].pop("contractSha256", None); return sha(J(c))
def accept_run(rec, c):
    """IN1 to IN5: None, or INT-01."""
    s = c["source"]; name = s["system"] + ("/" + s["instance"] if "instance" in s else ""); t = rec.get("taken", {})
    ok = RUN.is_valid(rec) and s["system"] != "unknown" and rec["sourceSystem"] == name and rec["contract"] == digest(c)
    return None if ok and t.get("at", t.get("notAfter")) <= rec["receivedAt"] and (t.get("notBefore") or "") <= t.get("notAfter", "9") else "INT-01"
# IN3: each use takes the end that claims less
first = lambda t: t.get("at", t.get("notBefore")); last = lambda t: t.get("at", t.get("notAfter"))
counts_from = last
def later(a, b): return bool(first(a)) and first(a) > last(b)
def age_from(t): return first(t)
def renew(c, files, time, targets=None):
    """IN6 and IN7."""
    n = copy.deepcopy(c); arts = n["source"]["artifacts"]; assert {a["id"] for a in arts} == set(files), "another set of files"
    p = n["provenance"]; p.setdefault("inputs", copy.deepcopy(c["source"]["artifacts"])); p.pop("acceptance", None); p["generatedAt"] = time
    for a in arts: a["name"], body = files[a["id"]]; a["sha256"] = sha(body)
    for e in n["entities"]:
        for a in e["attributes"]:
            t = a["value"].get("targetEntity")
            if isinstance(t, dict): t["contract"]["sha256"] = (targets or {}).get(t["contract"]["contractId"], t["contract"]["sha256"])
    p["contractSha256"] = digest(n); return n
def compare(old, new, header=None, reads=()):
    """IN10 to IN13. `header` and `reads` are for the first run of a CSV file."""
    def look(r):
        f = {}; ents = {}
        for x in r["records"]: ents.setdefault(x["entity"], set()).add(x["identifier"])
        for s in [o["states"] for x in r["records"] for o in x["observations"]] + [x["states"] for x in r["rejected"]]:
            for a, v in s.items():
                here_ = f.setdefault(a, dict(present=0, accepted=0, misfit=0)); here_["present"] += v.get("absence") != "missing"
                for y in v.get("values", []): here_["accepted"] += y["status"] == "accepted"; here_["misfit"] += y["status"] == "misfit"
        return f, ents, {c["collection"]: c["matches"] for c in r["counts"]["collections"]}, {x["path"] for x in r["findings"] if "path" in x}
    f2, e2, n2, u2 = look(new)
    if not old: gone = [c for c in reads if header is not None and c not in header]; return dict(holds=[dict(code="column-gone", field=c) for c in gone], unread=sorted(u2))
    f1, e1, n1, u1 = look(old); holds = []
    holds += [dict(code="nothing-found", collection=c) for c in n1 if n1[c] and not n2.get(c)]
    holds += [dict(code="column-gone", field=a) for a in f1 if f1[a]["present"] and a in f2 and not f2[a]["present"]]
    holds += [dict(code="all-misfit", field=a) for a in f1 if f1[a]["accepted"] and a in f2 and f2[a]["misfit"] and not f2[a]["accepted"]]
    holds += [dict(code="no-common-record", entity=e) for e in e1 if len(e1[e]) >= 5 and len(e2.get(e, ())) >= 5 and not e1[e] & e2[e]]
    return dict(holds=holds, unread=sorted(u2 - u1))
def go_on(report, result, releases=()): return not report["holds"] or any(r["result"] == sha(J(result)) and r["by"] and r["reason"] for r in releases)

results = []
def check(name, got, want): results.append(got == want); print("%s  %s%s" % ("pass" if got == want else "FAIL", name, "" if got == want else f"\n      got {got}, expected {want}"))
if __name__ == "__main__":
    def month(items, x=None, **k): return dict(source=json.dumps({"items": items}), x=x or {}, **k)
    jan = month([dict(id=f"{i:03}", x="2027-01-05", dept="a") for i in range(1, 7)], dict(kind="date")); c = contract(jan); c["provenance"]["acceptance"] = dict(acceptedBy="Robin", acceptedAt="2027-01-02T00:00:00Z")
    rec = lambda c, **k: {**dict(kind="run-record", version="intake/draft-1", contract=digest(c), sourceSystem="invented", taken=dict(at="2027-03-01T06:00:00Z"), receivedAt="2027-06-10T09:00:00Z", namespace="https://example.org/"), **k}
    check("IN1  A complete run record is taken", accept_run(rec(c), c), None)
    check("IN2  A file cannot reach us before it was made", accept_run(rec(c, receivedAt="2027-02-01T00:00:00Z"), c), "INT-01")
    check("IN4  Another name than the contract's is refused", accept_run(rec(c, sourceSystem="hr"), c), "INT-01")
    inst = copy.deepcopy(c); inst["source"]["instance"] = "eu"; check("IN4  The instance is part of the name", (accept_run(rec(inst), inst), accept_run(rec(inst, sourceSystem="invented/eu"), inst)), ("INT-01", None))
    unk = copy.deepcopy(c); unk["source"]["system"] = "unknown"; check("IN5  'unknown' is refused", accept_run(rec(unk, sourceSystem="unknown"), unk), "INT-01")
    fuzzy, sure, mar = dict(notBefore=None, notAfter="2027-06-10T09:00:00Z"), dict(notBefore="2027-04-01T00:00:00Z", notAfter="2027-06-10T09:00:00Z"), dict(at="2027-03-01T06:00:00Z")
    check("IN3  An undated file does not replace a dated one, nor the other way", (later(fuzzy, mar), later(mar, fuzzy)), (False, False))
    check("IN3  A range that begins after the other reading does", later(sure, mar), True)
    check("IN3  It counts from its latest day, and its age from the earliest", (counts_from(sure), age_from(sure), age_from(fuzzy)), ("2027-06-10T09:00:00Z", "2027-04-01T00:00:00Z", None))

    feb = month([dict(id=f"{i:03}", x="2027-02-05", dept="a") for i in range(2, 8)], dict(kind="date")); r = renew(c, {"art:data": ("feb.json", feb["source"])}, "2027-03-01T07:00:00Z")
    meaning = lambda k: {**{m: v for m, v in k.items() if m not in ("source", "provenance")}, "source": {m: v for m, v in k["source"].items() if m != "artifacts"}}
    check("IN6  Renewing changes the digest, and nothing that carries meaning", (meaning(r) == meaning(c), r["contractId"] == c["contractId"], digest(r) != digest(c), r["source"]["artifacts"][0]["sha256"] == sha(feb["source"])), (True,) * 4)
    check("IN6  The old acceptance goes, and the first file stays named", ("acceptance" in r["provenance"], r["provenance"]["inputs"][0]["sha256"] == sha(jan["source"]), r["provenance"]["contractSha256"] == digest(r)), (False, True, True))
    check("IN7  The given contract is not changed", "acceptance" in c["provenance"] and "inputs" not in c["provenance"], True)
    if "--contracts" in sys.argv: [(pathlib.Path(sys.argv[2])/n).write_text(json.dumps(v)) for n, v in (("before.json", c), ("renewed.json", r))]

    one = execute(jan); codes = lambda b, a=one: [h["code"] for h in compare(a, b)["holds"]]; items = lambda f: [f(i) for i in range(1, 7)]; D = dict(kind="date")
    check("IN10 An ordinary next month goes on", codes(execute(feb)), [])
    moved = execute(month(items(lambda i: dict(id=f"{i:03}", xDate="2027-02-05", dept="a")), D)); rep = compare(one, moved)
    check("IN10 A renamed column holds the run, and the new name stands beside it (IN13)", ([h["code"] for h in rep["holds"]], rep["unread"]), (["column-gone"], ["/xDate"]))
    check("IN10 Without the check, that run may be published", moved["publishable"], True)
    check("IN10 A column that is there and empty does not", codes(execute(month(items(lambda i: dict(id=f"{i:03}", x="", dept="a")), D))), [])
    check("IN10 A new date format does", codes(execute(month(items(lambda i: dict(id=f"{i:03}", x="05/02/2027", dept="a")), D))), ["all-misfit"])
    check("IN10 One bad date among good ones does not", codes(execute(month(items(lambda i: dict(id=f"{i:03}", x="TBD" if i == 1 else "2027-02-05", dept="a")), D))), [])
    check("IN10 Keys written in a new way do", codes(execute(month(items(lambda i: dict(id=str(i), x="2027-02-05", dept="a")), D))), ["no-common-record"])
    check("IN10 Four new records in a small list do not", codes(execute(month([dict(id=f"n{i}", x="2027-02-05", dept="a") for i in range(4)], D))), [])
    check("IN10 An empty file does", codes(execute(month([], D))), ["nothing-found"])
    check("IN11 The first time, the header is compared with the contract", compare(None, one, ["id", "when"], ["id", "x"])["holds"], [dict(code="column-gone", field="x")])
    rel = dict(by="Robin", at="2027-03-02T00:00:00Z", reason="HR stopped sending it.", result=sha(J(moved)))
    check("IN12 A release lets this result go on, and no other", (go_on(rep, moved), go_on(rep, moved, [rel]), go_on(rep, one, [rel])), (False, True, False))
    check("IN12 The question does not come back next month", codes(moved, moved), [])
    dep = lambda *ops: any(o["operation"] in ("uppercase", "lowercase") or "\\p" in o.get("pattern", "").lower() for o in ops)
    check("IN16 Only letter case and \\p depend on Unicode", (dep(dict(operation="trim"), dict(operation="split", separator=";")), dep(dict(operation="uppercase")), dep(dict(operation="regex-extract", pattern="^(\\p{L}+)"))), (False, True, True))
    print("%d of %d pass" % (sum(results), len(results))); sys.exit(not all(results))

"""A small model of the rules in plain-values-and-types-draft-1.md, on invented data. Not the service.
Statuses of relations come from the reference evaluator. Run: python3 check_values.py (needs rdflib, jsonschema)."""
import itertools, json, pathlib, sys
from dataclasses import dataclass
from datetime import date
here = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(here.parent/"relational"))
from jsonschema import Draft202012Validator
from pra_reference_evaluator import A, Decl, Extract, Store, g
D = date.fromisoformat; day = lambda x: D(x) if x else None

# ---- values (PV1 to PV7): one source, field and thing ----
@dataclass(frozen=True)
class Val:
    value: str; read: str; observed: str = None; start: str = None; end: str = None
    @property
    def told(s): return s.observed if s.observed and s.observed <= s.read else s.read
def show(vals, on, changes="over-time", reconfirm=None, cut=None, gone=()):
    """(property, ended, lapsed). A property of several values is a conflict."""
    vals = [v for v in vals if v not in gone and (not cut or v.read <= cut)]
    counts = [v for v in vals if changes == "never" or (v.start or v.told) <= on]
    def replaces(c, b):
        if (c.told, c.read) > (b.told, b.read): return not (c.start and b.start and c.start < b.start)
        return (c.told, c.read) == (b.told, b.read) and bool(c.start and b.start and c.start > b.start)
    left = [b for b in counts if not any(replaces(c, b) for c in counts)]
    ended = [v for v in left if v.end and v.end <= on]; left = [v for v in left if v not in ended]
    old = [v for v in left if reconfirm is not None and (D(on) - D(v.told)).days > reconfirm]; left = [v for v in left if v not in old]
    names = lambda vs: sorted({v.value for v in vs}); return names(left), names(ended), names(old)

# ---- flags (PV8 to PV14) ----
IN = "http://example.org/inDept"; E = lambda x: "http://example.org/" + x
LISTS = dict(holding=["active", "on leave"], ended=["left"], notBegun=["starting"])
ENDING = "SELECT ?e WHERE { ?f ex:flagS $s ; ex:flagO $o ; ex:flagOn ?e }"
def relation(rows, on, accepted=("hr",), flags=True):
    """rows: source, day, person, department or None, status or None. Gives the current edges, the states and the report."""
    st = Store([Decl(IN, accept_on_record=frozenset(accepted), closed_world_for=frozenset({"hr", "crm"}), ending=ENDING)]); report = set(); answer = {}; own = {}
    for src, d, who, dept, status in sorted(rows, key=str):
        if d > on or not status or not flags: continue
        kind = next((k for k, v in LISTS.items() if status in v), None)
        if not kind: report.add("flag-unknown"); continue
        for o in [dept] if dept else {r[3] for r in rows if r[0] == src and r[2] == who and r[3]}: answer.setdefault((src, who, o), {}).setdefault(d, set()).add(kind)
    for (src, who, o), by in answer.items():
        d = max(by)
        if len(by[d]) > 1: report.add("flag-disagrees"); continue
        if by[d] == {"ended"}:
            own[src, who, o] = d
            st.load(Extract(f"{src}-{d}-flags", src, D(d)), f"ex:f_{who}_{o} ex:flagS ex:{who} ; ex:flagO ex:{o} ; ex:flagOn '{d}'^^xsd:date .")
    for n, (src, d, who, dept, status) in enumerate(rows):
        if not dept or (flags and status in LISTS["ended"] + LISTS["notBegun"]): continue     # PV12
        end = own.get((src, who, dept)); st.add(A(f"a{n}", E(who), IN, E(dept), extract=Extract(f"{src}-{d}", src, D(d)), effectiveTo=day(end) if end and d <= end else None))
    return st.edges(D(on)), {a.id: a.timing for a in st.A}, report

# ---- types (PT1, PT2) ----
def types(readings): top = max(r for r, _ in readings); return sorted({t for r, ts in readings if r == top for t in ts})

def main():
    results = []
    def check(name, got, want): results.append(got == want); print("%s  %s%s" % ("pass" if got == want else "FAIL", name, "" if got == want else f"\n      got {got}, expected {want}"))
    V = Val; jan, mar = V("analyst", "2027-01-10"), V("manager", "2027-03-10")
    check("PV2  February shows January's title, not March's", show([jan, mar], "2027-02-01")[0], ["analyst"])
    check("PV2  A value first read in March is not shown for February", show([mar], "2027-02-01")[0], [])
    check("PV2  It is, when the source says it began by then", show([jan, V("manager", "2027-03-10", start="2027-02-01")], "2027-02-01")[0], ["manager"])
    check("PV2  A future start waits", show([V("analyst", "2027-01-10", start="2025-01-01"), V("manager", "2027-01-10", start="2027-03-01")], "2027-02-01")[0], ["analyst"])
    check("PV2  A birth date first read in March counts for February", show([V("1990-05-01", "2027-03-10")], "2027-02-01", changes="never")[0], ["1990-05-01"])
    check("PV2  The cut-off still leaves it out", show([V("1990-05-01", "2027-03-10")], "2027-02-01", changes="never", cut="2027-02-01")[0], [])
    check("PV3  The later answer replaces the earlier", show([jan, mar], "2027-04-01")[0], ["manager"])
    check("PV3  A sighting from 2001, read today, does not replace a newer one", show([jan, V("intern", "2027-03-10", observed="2001-01-01")], "2027-04-01")[0], ["analyst"])
    check("PV3  A list of past titles in one reading gives the latest", show([V("analyst", "2027-01-10", start="2020-01-01"), V("manager", "2027-01-10", start="2024-01-01")], "2027-02-01")[0], ["manager"])
    check("PV3  A later answer that began earlier leaves a conflict", show([V("manager", "2027-01-10", start="2024-01-01"), V("analyst", "2027-03-10", start="2020-01-01")], "2027-04-01")[0], ["analyst", "manager"])
    check("PV4  An ended value is set apart, and the earlier one stays away", show([jan, V("manager", "2027-03-10", end="2027-03-20")], "2027-04-01"), ([], ["manager"], []))
    check("PV5  Without a period, a ten-year-old value is shown", show([V("blue", "2017-01-01")], "2027-01-01")[0], ["blue"])
    check("PV5  With one, it is set apart", show([V("blue", "2017-01-01")], "2027-01-01", reconfirm=365), ([], [], ["blue"]))
    check("PV6  Two values in one reading are a conflict", show([jan, V("clerk", "2027-01-10")], "2027-02-01")[0], ["analyst", "clerk"])
    check("RV15 A retracted value leaves nothing for February", show([jan, mar], "2027-02-01", gone=[jan])[0], [])
    check("PV3  The order of the values does not matter", {str(show(p, "2027-04-01")) for p in itertools.permutations([jan, mar, V("intern", "2027-02-10"), V("clerk", "2026-01-10", start="2026-01-01")])}, {"(['manager'], [], [])"})

    lee = ("lee", "in", "sales"); J_, N, S = ("hr", "2027-01-10", "lee", "sales", "active"), ("hr", "2027-06-10", "lee", "sales", "left"), ("hr", "2027-09-10", "lee", "sales", "active")
    ed = lambda rows, on, **k: {(a, c) for a, _, c in relation(rows, on, **k)[0]}
    check("       Without the flag, Lee stays in Sales after leaving", ed([J_, N], "2027-07-01", flags=False), {("lee", "sales")})
    check("PV10 From the day HR says so, the relation is over, and January's claim with it", (ed([J_, N], "2027-07-01"), relation([J_, N], "2027-07-01")[1]), (set(), {"a0": "terminated"}))
    check("PV9  In March nobody had said so yet", ed([J_, N], "2027-03-01"), {("lee", "sales")})
    check("PV12 A first reading that says left gives no edge", ed([N], "2027-07-01"), set())
    check("PV8  An emptied department ends the one stated before", ed([J_, ("hr", "2027-06-10", "lee", None, "left")], "2027-07-01"), set())
    check("PV8  It ends only the department in that record", ed([J_, ("hr", "2027-01-10", "lee", "legal", "active"), N], "2027-07-01"), {("lee", "legal")})
    check("PV13 Active again in September, and still ended in July", (ed([J_, N, S], "2027-10-01"), ed([J_, N, S], "2027-07-01")), ({("lee", "sales")}, set()))
    check("PV9  A later record with no status leaves the ending in place, and is contested", ed([J_, N, ("hr", "2027-09-10", "lee", "sales", None)], "2027-10-01"), set())
    check("PV11 Starting is not current", ed([("hr", "2027-01-10", "lee", "sales", "starting")], "2027-02-01"), set())
    check("PV14 An unknown word changes nothing and is reported", (ed([J_, ("hr", "2027-06-10", "lee", "sales", "seconded")], "2027-07-01"), relation([J_, ("hr", "2027-06-10", "lee", "sales", "seconded")], "2027-07-01")[2]), ({("lee", "sales")}, {"flag-unknown"}))
    check("PV9  Two records for one day that disagree end nothing and are reported", relation([J_, N, ("hr", "2027-06-10", "lee", "sales", "active")], "2027-07-01")[0::2], ({lee[:1] + ("inDept",) + lee[2:]}, {"flag-disagrees"}))
    crm = ("crm", "2027-02-10", "lee", "sales", "left")
    check("PV10 A source that is not accepted cannot end what HR says", ed([J_, crm], "2027-07-01"), {("lee", "sales")})
    check("PV10 One that is accepted can", ed([J_, crm], "2027-07-01", accepted=("hr", "crm")), set())
    check("PT2  A corrected mapping replaces the type", types([("2027-01-10", ["Agent"]), ("2027-03-10", ["Person"])]), ["Person"])

    X = Draft202012Validator(json.loads((here/"field-declaration.schema.json").read_text())); f = lambda **k: dict(kind="field-declaration", format="plain-values/draft-1", contract="nsc:example:staff", version="1.0.0", fields=[k], acceptance=None)
    check("       The schema takes a field with a period, and refuses a period on one that never changes", (X.is_valid(f(field="att:person.title", changes="over-time", reconfirmDays=365)), X.is_valid(f(field="att:person.born", changes="never", reconfirmDays=365))), (True, False))
    print("%d of %d pass" % (sum(results), len(results))); return all(results)

if __name__ == "__main__": sys.exit(not main())

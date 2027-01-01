"""Reference evaluator for PRA-01 / PDM-01 / RPM-01, draft 2. Correctness fixtures only; not the service.

evaluate(now) recomputes every status and state from the claims, extracts, grounding, identity view and
decisions the store holds. Nothing computed for one date, or in one order, carries into another."""
import hashlib, re
from dataclasses import dataclass, field
from datetime import date
from rdflib import Graph, Namespace, RDF, URIRef, Literal
from rdflib.namespace import XSD
from rdflib.plugins.sparql import prepareQuery
from functools import lru_cache

EX = Namespace("http://example.org/"); CCO = Namespace("http://example.org/cco/"); PRA = Namespace("http://example.org/pra/"); BIND = Namespace("http://example.org/bind/")
PFX = "PREFIX bind: <http://example.org/bind/> PREFIX ex: <http://example.org/> PREFIX cco: <http://example.org/cco/> PREFIX pra: <http://example.org/pra/> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
TTL = "@prefix bind: <http://example.org/bind/> . @prefix ex: <http://example.org/> . @prefix cco: <http://example.org/cco/> . @prefix pra: <http://example.org/pra/> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
ASSERTION = "urn:assertion:"

def g(ttl=""):
    x = Graph(); x.parse(data=TTL + ttl, format="turtle"); return x
prepare = lru_cache(maxsize=4096)(prepareQuery)
def d(lit): return date.fromisoformat(str(lit))
def n(x): return str(x).rsplit("/", 1)[-1]

@dataclass(frozen=True)
class Extract:
    """One reading of one source system (PDM-A14). What a later reading lacks changes nothing (PDM-A15)."""
    id: str
    source: str                     # the source system, not the file
    readAt: date

@dataclass
class Rule:
    id: str
    query: str                      # SELECT ?s ?o ?support [?support2 ...] [?eff]
    kind: str = "sufficient"        # sufficient | candidate
    rtype: str = None               # event | ongoing | consequence ; None for rules with no occurrent
    unchecked: tuple = ()           # conditions a candidate rule does not check
    termination: str = None         # SELECT ?end ; names $support when it reads the end of this very support
    conflict: str = None            # ASK: evidence that contradicts the relation
    over: str = "grounding"         # grounding | operational
    # Queries may use $s, $o, $support and $now, bound before execution.

@dataclass
class Decl:
    pred: str
    cardinality: str = "many"       # many | functional
    presumes: str = "continues_until_terminated"  # atemporal | permanent | holds_at_time | continues_until_terminated | while_process | while_subject_exists
    closed_world_for: frozenset = frozenset()
    reconfirm_days: int = None
    accept_on_record: frozenset = frozenset()
    same_origin: tuple = ()         # groups of sources that copy one another and count as one (PDM-A16)
    source_reading: str = None      # at_some_time | at_all_times_subject_exists | at_stated_time | atemporal | unstated
    rules: tuple = ()
    ending: str = None              # SELECT ?end for ($s,$o): events that end the relation itself (PDM-A17)
    entailed: object = None         # function(assertion) -> turtle of entailed entities

@dataclass
class A:
    id: str; s: str; p: str; o: str
    basis: str = "Asserted"         # Asserted | Derived
    source: str = None; rule: str = None; supports: tuple = ()
    observedAt: date = None; recordedAt: date = None
    effectiveFrom: date = None; effectiveTo: date = None
    status: str = "Recorded"        # Recorded | Accepted | Contested | Superseded | Rejected
    log: list = field(default_factory=list)
    extract: Extract = None
    described: str = None           # for an object known only by description: its mapping and values (PDM-A24)
    def __post_init__(self):
        if self.extract:
            self.source = self.extract.source; self.observedAt = self.observedAt or self.extract.readAt
        self.stated_to = self.effectiveTo; self.decision = None; self.computed = None; self.timing = None

class Store:
    def __init__(self, decls, grounding=None, bindings=None, identity=(), distinct=(), split=(), view=None):
        self.decl = {x.pred: x for x in decls}; self.A = []; self.issues = []; self.bindings = bindings or {}
        self.G = grounding if grounding is not None else g()   # local grounding, admitted for every predicate
        self.layers = []                                       # grounding by extract
        self.view = view; self.cluster = {}                    # identity view: SAME pairs of one named policy (PDM-A18)
        self.distinct = {frozenset(p) for p in distinct}       # pairs the view determined DISTINCT; any other pair is undetermined
        for a, b in identity:
            if a in split or b in split: continue              # a split node is not joined on as a whole
            members = self.cluster.get(a, {a}) | self.cluster.get(b, {b})
            for m in members: self.cluster[m] = members

    # ---- inputs ----
    def rep(self, node): return min(self.cluster.get(str(node), {str(node)}))
    def known_distinct(self, a, b):
        return any(frozenset((x, y)) in self.distinct for x in self.cluster.get(a, {a}) for y in self.cluster.get(b, {b}))
    def key(self, a): return (self.rep(a.s), a.p, self.rep(a.o))
    def load(self, extract, ttl=""):
        self.layers.append((extract, g(ttl)))
    def add(self, a):
        self.A.append(a)
        for b in self.A:                                       # admission before any date is chosen
            if b.basis == "Asserted" and b.status == "Recorded" and self.admitted(b, [c for c in self.A if c.basis == "Asserted" and c.status not in ("Rejected", "Superseded")]):
                b.status = b.computed = "Accepted"
        return a

    # ---- admission (PDM-R8) ----
    def origins(self, dc, sources):
        def one(s): return next(("group%d" % i for i, grp in enumerate(dc.same_origin) if s in grp), s)
        return {one(s) for s in sources if s is not None}
    def admitted(self, a, pool, extra=()):
        dc = self.decl[a.p]
        if a.source in dc.accept_on_record: return True
        return len(self.origins(dc, {b.source for b in pool if self.key(b) == self.key(a)} | set(extra))) >= 2

    # ---- grounding at a date, for one predicate (RPM-A14, RPM-A15) ----
    def grounding(self, dc, now, only=None, lapse=True):
        """only=None: everything; "admitted": local grounding and sources accepted on record; else one source."""
        parts = [self.G] if only in (None, "admitted") else []
        for e, gr in self.layers:
            if only == "admitted" and e.source not in dc.accept_on_record: continue
            if only not in (None, "admitted") and e.source != only: continue
            if lapse and dc.presumes not in ("atemporal", "permanent") and e.source not in dc.closed_world_for and (now - e.readAt).days > (dc.reconfirm_days or 0): continue
            parts.append(gr)
        return self.prepared(parts, report=only is None and lapse)
    def prepared(self, parts, report=False):
        x = Graph(); m = lambda t: URIRef(self.rep(t)) if isinstance(t, URIRef) else t
        entailed = {s for gr in parts for s in gr.subjects(PRA.status, PRA.Entailed)}   # never evidence for a rule (RPM-A17)
        for gr in parts:
            for s, p, o in gr:
                if s not in entailed and o not in entailed: x.add((m(s), p, m(o)))
        return x + self.canonical(x, report)

    # ---- participant binding contract (RPM-R5) ----
    def canonical(self, G, report):
        B = Graph()
        for cls, spec in self.bindings.items():
            for act in sorted(set(G.subjects(RDF.type, URIRef(cls)))):
                vals = {}; bad = []
                for pos, frag in spec["positions"].items():
                    v = {str(r[0]) for r in G.query(prepare(PFX + "SELECT ?v WHERE { BIND(<%s> AS ?act) %s }" % (act, frag.replace("?" + pos, "?v"))))}
                    if len(v) > 1: bad.append((n(act), pos, "ambiguous"))
                    elif len(v) == 1: vals[pos] = v.pop()
                    elif pos in spec.get("required", ()): bad.append((n(act), pos, "missing"))
                for p1, p2 in spec.get("distinct", ()):
                    if p1 in vals and vals.get(p1) == vals.get(p2): bad.append((n(act), p1 + "/" + p2, "not distinct"))
                for i in bad if report else (): self.issue(*i)
                if not bad:
                    for pos, v in vals.items(): B.add((act, BIND[pos], URIRef(v)))
        return B
    def issue(self, *i):
        if i not in self.issues: self.issues.append(i)

    # ---- queries ----
    def run(self, G, text, now, s=None, o=None, support=None):
        vals = {"now": '"%s"^^xsd:date' % now, "s": "<%s>" % s, "o": "<%s>" % o, "support": "<%s>" % support}
        text = re.sub(r"\$(now|support|s|o)\b", lambda m: vals[m.group(1)], text.replace("{s}", "$s").replace("{o}", "$o"))
        return G.query(prepare(PFX + text))
    def matches(self, G, rule, now):
        out = set()
        for r in self.run(G, rule.query, now):
            row = r.asdict()
            out.add((str(r.s), str(r.o), tuple(str(row[k]) for k in sorted(row) if k.startswith("support")), d(row["eff"]) if "eff" in row else None))
        return out

    # ---- projection (RPM-R1): one derived assertion per rule, relation, support and start ----
    def derived(self, dc, rule, match, now):
        s, o, sup, eff = match
        for a in self.A:
            if a.rule == rule.id and (a.s, a.o, a.supports, a.effectiveFrom) == match: return a
        ident = hashlib.sha256(repr((rule.id, s, o, sup, str(eff))).encode()).hexdigest()[:12]
        a = A("d_" + ident, s, dc.pred, o, basis="Derived", rule=rule.id, supports=sup, effectiveFrom=eff, recordedAt=now)
        self.A.append(a); return a

    # ---- ends (RPM-R9): effectiveTo comes only from a statement of the source or a dated ending event ----
    def ends(self, a, now):
        dc = self.decl[a.p]; G = self.adm[a.p]; dates = [a.stated_to] if a.stated_to else []; clash = False
        rule = next((r for r in dc.rules if r.id == a.rule), None)
        for text in filter(None, (rule and rule.termination, dc.ending)):
            own = "$support" in text
            for r in self.run(G, text, now, self.rep(a.s), self.rep(a.o), a.supports[0] if a.supports else None):
                e = d(r[0]); start = a.effectiveFrom
                if a.basis == "Asserted":
                    if a.observedAt and e >= a.observedAt: dates.append(e)
                    elif start and e >= start: clash = clash or e <= now        # still reported after it is said to have ended
                elif start is None or e > start or (own and e == start): dates.append(e)
                elif own: self.issue(a.id, "end", "before start")
                elif e == start: clash = clash or e <= now                      # same day, order unknown
        new = min(dates) if dates else None
        if new != a.effectiveTo: a.effectiveTo = new; a.log.append(("effectiveTo", new, now))
        return clash

    # ---- currency (PDM-R10): what time and support alone say, before admission ----
    def when(self, a, now):
        dc = self.decl[a.p]; start = a.effectiveFrom or (a.observedAt if a.basis == "Asserted" else self.seen.get(a.id))
        if dc.presumes != "atemporal" and start and start > now: return "not_yet"
        if a.effectiveTo and a.effectiveTo <= now: return "terminated"
        if a.basis == "Derived":
            if a.id not in self.fires: return "lapsed" if a.id in self.stale else "unsupported"
            return "current" if start or dc.presumes in ("atemporal", "permanent") or a.id in self.over else "undated"
        if dc.presumes in ("atemporal", "permanent"): return "current"
        if dc.presumes == "while_subject_exists":
            ev = [d(o) for o in self.adm[a.p].objects(URIRef(self.rep(a.s)), PRA.existenceEvidencedAt)]
            return "current" if any(0 <= (now - e).days <= (dc.reconfirm_days or 0) for e in ev) else "undated"
        if a.observedAt is None: return "undated"
        if a.source in dc.closed_world_for: return "current"
        return "lapsed" if (now - a.observedAt).days > (dc.reconfirm_days or 0) else "current"

    # ---- the whole evaluation, for one date ----
    def evaluate(self, now):
        self.issues = []; self.fires = {}; self.stale = set(); self.seen = {}; self.over = set(); was = {id(a): a.status for a in self.A}
        self.adm = {p: self.grounding(dc, now, "admitted") for p, dc in self.decl.items()}
        for a in self.A:
            if a.status in ("Rejected", "Superseded") and a.status != a.computed: a.decision = a.status
        for dc in self.decl.values():
            grounded = [r for r in dc.rules if r.over == "grounding"]
            if not grounded: continue
            sources = sorted({e.source for e, _ in self.layers})
            views = [("admitted", self.adm[dc.pred]), (None, self.grounding(dc, now))] + [(s, self.grounding(dc, now, s)) for s in sources]
            old = self.grounding(dc, now, lapse=False)
            for rule in grounded:
                for name, G in views:
                    for m in self.matches(G, rule, now): self.fires.setdefault(self.derived(dc, rule, m, now).id, set()).add(name)
                for m in self.matches(old, rule, now):
                    a = self.derived(dc, rule, m, now); self.stale.add(a.id)
                    if a.effectiveFrom is None:                # first known to hold when enough had been read
                        for e, _ in sorted(self.layers, key=lambda x: x[0].readAt):
                            if m in self.matches(self.prepared([self.G] + [gr for x, gr in self.layers if x.readAt <= e.readAt]), rule, now): self.seen[a.id] = e.readAt; break
        clash = {id(a) for a in self.A if self.ends(a, now)}
        for a in self.A: a.timing = self.when(a, now)
        # admission
        live = [a for a in self.A if a.timing == "current" and not a.decision]
        said = {}                                              # derived claims of each source, whatever their age
        for dc in self.decl.values():
            for rule in (r for r in dc.rules if r.over == "grounding"):
                for s in sorted({e.source for e, _ in self.layers if e.readAt <= now}):
                    for m in self.matches(self.grounding(dc, now, s, lapse=False), rule, now): said.setdefault(self.derived(dc, rule, m, now).id, set()).add(s)
        # a claim keeps confirming others until it is contradicted; lapse alone does not stop it (PDM-A16)
        known = [a for a in self.A if a.timing in ("current", "lapsed") and not a.decision and not self.replaced(a, now)]
        for a in self.A:
            dc = self.decl[a.p]
            if a.decision: a.status = a.decision; continue
            rule = next((r for r in dc.rules if r.id == a.rule), None)
            if rule and (rule.over == "operational" or a.id not in self.fires):
                a.status = "Accepted" if a.status in ("Contested", "Superseded") else a.status; continue
            pool = [b for b in known if b.basis == "Asserted"]
            extra = {s for b in known if b.basis == "Derived" and self.key(b) == self.key(a) and self.sufficient(b) for s in said.get(b.id, ())}
            ok = "admitted" in self.fires[a.id] if rule else False
            a.status = "Recorded" if rule and rule.kind == "candidate" else "Accepted" if ok or self.admitted(a, pool, extra) else "Recorded"
        # a source's later statement for a functional predicate replaces its earlier one (PDM-A19)
        for a in self.current():
            if self.decl[a.p].cardinality == "functional" and a.basis == "Asserted" and any(
                b.basis == "Asserted" and b.source == a.source and self.key(b)[:2] == self.key(a)[:2] and self.key(b)[2] != self.key(a)[2] and b.observedAt > a.observedAt
                and (b.effectiveFrom or b.observedAt) >= (a.effectiveFrom or a.observedAt) for b in live if b.status in ("Accepted", "Superseded")): a.status = "Superseded"
        # a description the same source states again replaces its earlier self (PDM-A24)
        for a in self.current():
            if a.described and any(b.described == a.described and b.source == a.source and self.key(b)[:2] == self.key(a)[:2] and b.observedAt > a.observedAt for b in live if b.status in ("Accepted", "Superseded")): a.status = "Superseded"
        # contests
        for a in self.current():
            rule = next((r for r in self.decl[a.p].rules if r.id == a.rule), None)
            if id(a) in clash or (rule and rule.conflict and self.run(self.adm[a.p], rule.conflict, now, a.s, a.o, a.supports[0]).askAnswer): a.status = "Contested"
        self.functional(); self.close(now); self.functional()
        for a in self.A:
            if a.id in self.over and not all(b.timing == "current" and b.status == "Accepted" for b in self.A if b.id in a.supports): a.timing = "unsupported"
            a.computed = a.status
            if a.status != was.get(id(a), a.status): a.log.append(("status", a.status, now))
        return self

    def replaced(self, a, now):
        """Its own source later named another object, where only one is possible (PDM-A19)."""
        return self.decl[a.p].cardinality == "functional" and a.basis == "Asserted" and any(
            b.basis == "Asserted" and not b.decision and b.source == a.source and self.key(b)[:2] == self.key(a)[:2] and self.key(b)[2] != self.key(a)[2]
            and a.observedAt and b.observedAt and a.observedAt < b.observedAt <= now and (b.effectiveFrom or b.observedAt) >= (a.effectiveFrom or a.observedAt) for b in self.A)
    def sufficient(self, a): return next(r for r in self.decl[a.p].rules if r.id == a.rule).kind == "sufficient"
    def current(self): return [a for a in self.A if a.timing == "current" and a.status == "Accepted"]
    def functional(self):
        cur = [a for a in self.A if a.timing == "current" and a.status in ("Accepted", "Contested") and self.decl[a.p].cardinality == "functional"]
        for a in cur:
            rivals = [b for b in cur if self.key(b)[:2] == self.key(a)[:2] and self.key(b)[2] != self.key(a)[2]]
            if rivals: a.status = "Contested"
            for b in rivals:
                if not self.known_distinct(a.o, b.o): self.issue(*sorted((n(a.o), n(b.o))), "identity undetermined")

    # ---- rules over current relations, applied until nothing new follows (RPM-A18) ----
    def close(self, now):
        rules = [(dc, r) for dc in self.decl.values() for r in dc.rules if r.over == "operational"]
        found = {}                                             # (rule, s, o) -> sets of premise assertions
        while rules:
            G = self.operational_graph(now); byid = {a.id: a for a in self.A}; new = False
            for dc, rule in rules:
                for s, o, sup, eff in sorted(self.matches(G, rule, now), key=repr):
                    base = set()
                    for x in sup:
                        q = byid.get(x[len(ASSERTION):]) if x.startswith(ASSERTION) else None
                        base |= set(q.supports) if q is not None and q.id in self.over else {q.id if q is not None else x}
                    have = found.setdefault((rule.id, s, o), [])
                    if any(h <= base for h in have): continue
                    have.append(base); new = True
                    a = self.derived(dc, rule, (s, o, tuple(sorted(base)), None), now)
                    self.over.add(a.id); self.fires[a.id] = {"admitted"}
                    a.status = a.decision or ("Accepted" if rule.kind == "sufficient" else "Recorded"); a.timing = "current"
            if not new: break
        for (rid, s, o), sets in found.items():                # keep only the smallest sets of premises
            for a in self.A:
                if a.rule == rid and (a.s, a.o) == (s, o) and any(h < set(a.supports) for h in sets): a.timing = "unsupported"

    def operational_graph(self, now):
        x = Graph()
        for a in self.current():
            s, p, o = (URIRef(t) for t in self.key(a)); u = URIRef(ASSERTION + a.id)
            for t in ((s, p, o), (u, PRA.subject, s), (u, PRA.predicate, p), (u, PRA.object, o)): x.add(t)
        return x

    # ---- results ----
    def derive(self, now): self.evaluate(now)
    def state(self, a, now):
        self.evaluate(now)
        if a.decision: return a.decision.lower()
        return a.timing if a.timing != "current" else "current" if a.status == "Accepted" else a.status.lower()
    def edges(self, now):
        self.evaluate(now); return {tuple(n(t) for t in self.key(a)) for a in self.current()}

    # ---- entailed expansion (RPM-R6) ----
    def expand(self, a):
        fn = self.decl[a.p].entailed
        return g(fn(a)) if fn else g()

def instances_of_any(graph, classes):
    return [s for c in classes for s in graph.subjects(RDF.type, c)]

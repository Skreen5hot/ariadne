from datetime import date
from pra_reference_evaluator import *
import itertools, json, sys, traceback
D = date.fromisoformat
E = lambda x: "http://example.org/" + x
RESULTS = []
def test(tid, category, name):
    def deco(fn):
        try:
            detail = fn(); RESULTS.append((tid, category, name, "pass", detail or ""))
        except AssertionError as e:
            RESULTS.append((tid, category, name, "FAIL", str(e) or traceback.format_exc(limit=1)))
        except Exception as e:
            RESULTS.append((tid, category, name, "ERROR", repr(e)))
        return fn
    return deco

# ---------- declarations ----------
# The queries below are the ones printed in RPM-01 Section 5. check_docs.py compares the two.
MEMBER_QUERY = """
SELECT ?s ?o ?support ?eff WHERE {
  ?s       ex:bearer_of ?support .
  ?support a ex:MembershipRole ;
           ex:within ?o .
  OPTIONAL { ?j ex:establishes ?support ; ex:occurred_on ?eff }
  FILTER NOT EXISTS {
    ?end ex:terminates ?support .
    OPTIONAL { ?end ex:occurred_on ?t }
    FILTER (!BOUND(?t) || ?t <= $now)
  }
}"""
MEMBER_END = """
SELECT ?endedOn WHERE { ?end ex:terminates $support ; ex:occurred_on ?endedOn }"""
MEMBER_ENDING = """
SELECT ?endedOn WHERE {
  { ?l a ex:ActOfLeaving ; ex:has_agent $s ; ex:leaves $o ; ex:occurred_on ?endedOn }
  UNION
  { ?l a ex:ActOfTeamDissolution ; ex:dissolves $o ; ex:occurred_on ?endedOn }
}"""
MEMBER_RULE = Rule("member_of_projection", MEMBER_QUERY, termination=MEMBER_END)
def member_entailed(a):
    return "<%s> ex:bearer_of ex:role_%s . ex:role_%s a ex:MembershipRole ; ex:within <%s> ; pra:status pra:Entailed ; pra:entailedBy ex:%s ." % (a.s, a.id, a.id, a.o, a.id)
def member_decl():
    return Decl(E("member_of"), accept_on_record=frozenset({"hr_system", "team_wiki"}), closed_world_for=frozenset({"hr_system"}),
                reconfirm_days=180, rules=(MEMBER_RULE,), ending=MEMBER_ENDING, entailed=member_entailed)
REPORTS = lambda: Decl(E("reports_to"), cardinality="functional", accept_on_record=frozenset({"hr_system", "org_chart"}), closed_world_for=frozenset({"hr_system", "org_chart"}))

OWNS_ENDING = """
SELECT ?endedOn WHERE {
  { ?l a cco:ActOfBuying   ; bind:seller $s ; bind:good $o ; pra:completedOn ?endedOn }
  UNION
  { ?l a cco:ActOfDonating ; bind:donor  $s ; bind:good $o ; pra:completedOn ?endedOn }
  UNION
  { ?l a ex:Destruction    ; bind:good   $o ; pra:completedOn ?endedOn }
}"""
OWNS_BUY_QUERY = """
SELECT ?s ?o ?support ?eff WHERE {
  ?support a cco:ActOfBuying ;            # buying, not purchasing in general
           bind:buyer      ?s ;
           bind:good       ?o ;
           pra:completedOn ?eff .
}"""
OWNS_CONFLICT = """
ASK {
  { # someone buys the good later, and no disposal by this owner is on record
    $support pra:completedOn ?t1 .
    ?l a cco:ActOfBuying ; bind:good $o ; pra:completedOn ?t2 .
    FILTER (?t2 > ?t1 && ?t2 <= $now)
    FILTER NOT EXISTS {
      ?x bind:good $o ; pra:completedOn ?t3 .
      { ?x bind:seller $s } UNION { ?x bind:donor $s }
      FILTER (?t3 > ?t1 && ?t3 <= ?t2)
    }
  } UNION { # someone else bought the good earlier, and no disposal by them is on record
    $support pra:completedOn ?t1 .
    ?e a cco:ActOfBuying ; bind:good $o ; bind:buyer ?owner ; pra:completedOn ?t0 .
    FILTER (?t0 < ?t1 && ?owner != $s)
    FILTER NOT EXISTS {
      ?x bind:good $o ; pra:completedOn ?t3 .
      { ?x bind:seller ?owner } UNION { ?x bind:donor ?owner }
      FILTER (?t3 > ?t0 && ?t3 <= ?t1)
    }
  } UNION { # someone else bought the good on the same day, and no disposal by them that day is on record
    $support pra:completedOn ?t1 .
    ?e a cco:ActOfBuying ; bind:good $o ; bind:buyer ?owner ; pra:completedOn ?t1 .
    FILTER (?owner != $s)
    FILTER NOT EXISTS {
      ?x bind:good $o ; pra:completedOn ?t1 .
      { ?x bind:seller ?owner } UNION { ?x bind:donor ?owner }
    }
  }
}"""
OWNS_BUY = Rule("owns_from_buying", OWNS_BUY_QUERY, rtype="consequence", conflict=OWNS_CONFLICT)
# the rule exactly as first drafted in RPM-01 5.3: any later buying, donating or destruction of the same good stops the rule
OWNS_BUY_V1 = Rule("owns_from_buying_v1", """SELECT ?s ?o ?support ?eff WHERE { ?support a cco:ActOfBuying ; bind:buyer ?s ; bind:good ?o ; pra:completedOn ?eff .
  FILTER NOT EXISTS { VALUES ?ending { cco:ActOfBuying cco:ActOfDonating ex:Destruction } ?later a ?ending ; bind:good ?o ; pra:completedOn ?t2 . FILTER(?t2 > ?eff) } }""", rtype="consequence")
OWNS_ACT_QUERY = """
SELECT ?s ?o ?support ?eff WHERE {
  ?support a cco:ActOfOwnership ;
           bind:owner    ?s ;
           bind:thing    ?o ;
           pra:startedOn ?eff .
  FILTER NOT EXISTS { ?support pra:endedOn ?t . FILTER (?t <= $now) }
}"""
ACT_END = """
SELECT ?endedOn WHERE { $support pra:endedOn ?endedOn }"""
OWNS_ACT = Rule("owns_from_ownership", OWNS_ACT_QUERY, rtype="ongoing", termination=ACT_END)
PURCHASED_QUERY = """
SELECT ?s ?o ?support ?eff WHERE {
  ?support a cco:ActOfBuying ;
           bind:buyer      ?s ;
           bind:seller     ?o ;
           pra:completedOn ?eff .
}"""
PURCHASED = Rule("purchased_from_projection", PURCHASED_QUERY, rtype="event")
EMPLOYED = Rule("employed_by_projection", """SELECT ?s ?o ?support ?eff WHERE { ?support a cco:ActOfEmployment ; bind:employee ?s ; bind:employer ?o ; pra:startedOn ?eff .
  FILTER NOT EXISTS { ?support pra:endedOn ?t . FILTER (?t <= $now) } }""", rtype="ongoing", termination=ACT_END)
C = lambda x: "http://example.org/cco/" + x
BUY_SPEC = lambda p: {C("ActOfBuying"): {"positions": p, "required": ("buyer",), "distinct": (("buyer", "seller"),)},
                      C("ActOfDonating"): {"positions": {"donor": "?act ex:has_donor ?donor .", "good": "?act ex:has_good ?good ."}},
                      C("ActOfRenting"): {"positions": {"provider": "?act ex:has_provider ?provider .", "good": "?act ex:has_good ?good ."}},
                      E("Destruction"): {"positions": {"good": "?act ex:has_good ?good ."}}}
SPECIALIZED = {"buyer": "?act ex:has_buyer ?buyer .", "seller": "?act ex:has_seller ?seller .", "good": "?act ex:has_good ?good ."}
ROLES = {"buyer": "?act ex:realizes ?r . ?r a ex:BuyerRole ; ex:inheres_in ?buyer .", "seller": "?act ex:realizes ?r2 . ?r2 a ex:SellerRole ; ex:inheres_in ?seller .", "good": "?act cco:has_object ?good ."}
MAPPING = {"buyer": "?act ex:crm_customer ?buyer .", "seller": "?act ex:crm_vendor ?seller .", "good": "?act ex:crm_item ?good ."}
CCO_AS_PUBLISHED = {"buyer": "?act cco:has_agent ?buyer .", "seller": "?act cco:has_agent ?seller .", "good": "?act cco:has_object ?good ."}
NOW = D("2026-11-24")

def members(ttl=""):
    return Store([member_decl()], g(ttl))

# ---------- 1 positive ----------
@test("T01", "Positive", "Asserted membership from an authoritative source yields an edge")
def _():
    st = members(); st.add(A("a17", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-02")))
    assert ("alice", "member_of", "team_atlas") in st.edges(NOW); return "status Accepted; edge present"

@test("T02", "Positive", "Membership derived from an unterminated role yields an edge")
def _():
    st = members("ex:ben ex:bearer_of ex:r1 . ex:r1 a ex:MembershipRole ; ex:within ex:team_atlas . ex:j1 ex:establishes ex:r1 ; ex:occurred_on '2026-04-12'^^xsd:date .")
    st.derive(NOW); a = st.A[0]
    assert ("ben", "member_of", "team_atlas") in st.edges(NOW) and a.effectiveFrom == D("2026-04-12"); return "derived; effectiveFrom 2026-04-12"

# ---------- 2 negative ----------
@test("T03", "Negative", "A claim from a non-authoritative source is recorded and yields no edge")
def _():
    st = members(); a = st.add(A("a1", E("dana"), E("member_of"), E("team_atlas"), source="meeting_note", observedAt=D("2026-11-01")))
    assert a.status == "Recorded" and not st.edges(NOW); return "status Recorded; no edge"

@test("T04", "Negative", "A terminated role derives no membership")
def _():
    st = members("ex:carol ex:bearer_of ex:r2 . ex:r2 a ex:MembershipRole ; ex:within ex:team_atlas . ex:l2 ex:terminates ex:r2 ; ex:occurred_on '2026-05-01'^^xsd:date .")
    st.derive(NOW); assert not st.edges(NOW) and not st.A; return "rule does not fire"

@test("T05", "Negative", "Corroboration by a second independent source admits the claim")
def _():
    st = members(); st.add(A("a1", E("dana"), E("member_of"), E("team_atlas"), source="meeting_note", observedAt=D("2026-11-01")))
    st.add(A("a2", E("dana"), E("member_of"), E("team_atlas"), source="project_charter", observedAt=D("2026-11-03")))
    assert all(a.status == "Accepted" for a in st.A) and st.edges(NOW); return "both Accepted after corroboration"

# ---------- 3 ambiguous participants ----------
BUY = "ex:b1 a cco:ActOfBuying ; pra:completedOn '2026-08-19'^^xsd:date ; "
@test("T06", "Ambiguous participants", "CCO as published: both agents attached by has agent, no edge is derived")
def _():
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,))], g(BUY + "cco:has_agent ex:acme , ex:globex ; cco:has_object ex:lathe_3 ."), BUY_SPEC(CCO_AS_PUBLISHED))
    st.derive(NOW); assert not st.edges(NOW) and ("b1", "buyer", "ambiguous") in st.issues; return "issues: " + str(sorted(set(st.issues)))

@test("T07", "Ambiguous participants", "Same agent bound as buyer and seller is rejected")
def _():
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,))], g(BUY + "ex:has_buyer ex:acme ; ex:has_seller ex:acme ; ex:has_good ex:lathe_3 ."), BUY_SPEC(SPECIALIZED))
    st.derive(NOW); assert not st.edges(NOW) and st.issues[0][2] == "not distinct"; return "issue: buyer/seller not distinct"

# ---------- 4 missing information ----------
@test("T08", "Missing information", "Membership with unknown start is admitted and the start stays unknown")
def _():
    st = members(); a = st.add(A("a17", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-02")))
    assert st.edges(NOW) and a.effectiveFrom is None; return "edge present; effectiveFrom empty"

@test("T09", "Missing information", "A purchase with no seller recorded supports ownership and not purchased from")
def _():
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,)), Decl(E("owns"), ending=OWNS_ENDING, rules=(OWNS_BUY,))], g(BUY + "ex:has_buyer ex:acme ; ex:has_good ex:lathe_3 ."), BUY_SPEC(SPECIALIZED))
    st.derive(NOW); ed = st.edges(NOW); assert ed == {("acme", "owns", "lathe_3")}; return "owns derived; purchased_from not derived"

@test("T10", "Missing information", "A purchase with no buyer recorded derives nothing and is reported")
def _():
    st = Store([Decl(E("owns"), ending=OWNS_ENDING, rules=(OWNS_BUY,))], g(BUY + "ex:has_seller ex:globex ; ex:has_good ex:lathe_3 ."), BUY_SPEC(SPECIALIZED))
    st.derive(NOW); assert not st.edges(NOW) and ("b1", "buyer", "missing") in st.issues; return "issue: buyer missing"

# ---------- 5 expired evidence ----------
@test("T11", "Expired evidence", "A claim from an open-world source lapses after the reconfirmation period, with no end date")
def _():
    st = members(); a = st.add(A("a3", E("eve"), E("member_of"), E("team_atlas"), source="team_wiki", observedAt=D("2026-03-01")))
    early, late = st.edges(D("2026-06-01")), st.edges(NOW)
    assert early and not late and st.state(a, NOW) == "lapsed" and a.effectiveTo is None; return "current at day 92; lapsed at day 268; effectiveTo empty"

@test("T12", "Expired evidence", "The same claim from a closed-world source does not lapse")
def _():
    st = members(); st.add(A("a4", E("eve"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-01")))
    assert st.edges(NOW); return "current at day 268"

@test("T13", "Expired evidence", "Reconfirmation by a new assertion restores the edge without altering the old one")
def _():
    st = members(); a = st.add(A("a3", E("eve"), E("member_of"), E("team_atlas"), source="team_wiki", observedAt=D("2026-03-01")))
    st.add(A("a5", E("eve"), E("member_of"), E("team_atlas"), source="team_wiki", observedAt=D("2026-11-10")))
    assert st.edges(NOW) and a.observedAt == D("2026-03-01") and st.state(a, NOW) == "lapsed"; return "edge restored; a3 unchanged and still lapsed"

# ---------- 6 contested ----------
@test("T14", "Contested", "Two accepted objects for a functional predicate are both contested and yield no edge")
def _():
    st = Store([REPORTS()]); st.add(A("r1", E("alice"), E("reports_to"), E("bob"), source="hr_system", observedAt=D("2026-10-01")))
    st.add(A("r2", E("alice"), E("reports_to"), E("chen"), source="org_chart", observedAt=D("2026-10-05"))); st.derive(NOW)
    assert not st.edges(NOW) and {a.status for a in st.A} == {"Contested"}; return "both Contested; no edge"

@test("T15", "Contested", "Two objects for a many-to-many predicate do not conflict")
def _():
    st = members(); st.add(A("m1", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-10-01")))
    st.add(A("m2", E("alice"), E("member_of"), E("team_borealis"), source="hr_system", observedAt=D("2026-10-01"))); st.derive(NOW)
    assert len(st.edges(NOW)) == 2; return "two edges"

# ---------- 7 multiple independent supports ----------
@test("T16", "Multiple supports", "An edge with an asserted and a derived support survives rejection of one")
def _():
    st = members("ex:alice ex:bearer_of ex:r9 . ex:r9 a ex:MembershipRole ; ex:within ex:team_atlas . ex:j9 ex:establishes ex:r9 ; ex:occurred_on '2025-11-10'^^xsd:date .")
    a = st.add(A("a17", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-02"))); st.derive(NOW)
    n_before = len([x for x in st.A if st.state(x, NOW) == "current"]); a.status = "Rejected"
    assert n_before == 2 and st.edges(NOW) and a.observedAt == D("2026-03-02") and a.basis == "Asserted"; return "2 supports; edge stands on the derived one; a17 provenance unchanged"

# ---------- 8 genuine termination / 9 loss of warrant ----------
BEN = "ex:ben ex:bearer_of ex:r1 . ex:r1 a ex:MembershipRole ; ex:within ex:team_atlas . ex:j1 ex:establishes ex:r1 ; ex:occurred_on '2026-04-12'^^xsd:date ."
@test("T17", "Genuine termination", "A recorded leaving event ends the relation and sets effectiveTo from the event")
def _():
    st = members(BEN); st.derive(D("2026-06-01")); a = st.A[0]
    st.G += g("ex:l1 ex:terminates ex:r1 ; ex:occurred_on '2026-09-30'^^xsd:date ."); st.derive(NOW)
    assert not st.edges(NOW) and a.effectiveTo == D("2026-09-30") and st.state(a, NOW) == "terminated"; return "state terminated; effectiveTo 2026-09-30"

@test("T18", "Loss of warrant", "Retraction of the supporting data withdraws the edge and sets no effectiveTo")
def _():
    st = members(BEN); st.derive(D("2026-06-01")); a = st.A[0]
    st.G = g(""); st.derive(NOW)
    assert not st.edges(NOW) and a.effectiveTo is None and st.state(a, NOW) == "unsupported"; return "state unsupported; effectiveTo empty"

@test("T19", "Loss of warrant", "Termination and loss of warrant are distinguishable in the record")
def _():
    s1 = members(BEN); s1.derive(D("2026-06-01")); s1.G += g("ex:l1 ex:terminates ex:r1 ; ex:occurred_on '2026-09-30'^^xsd:date ."); s1.derive(NOW)
    s2 = members(BEN); s2.derive(D("2026-06-01")); s2.G = g(""); s2.derive(NOW)
    assert (s1.state(s1.A[0], NOW), s1.A[0].effectiveTo) != (s2.state(s2.A[0], NOW), s2.A[0].effectiveTo); return "terminated/2026-09-30 versus unsupported/empty"

# ---------- 10 entailed expansion ----------
PROCESS_CLASSES = [EX.ActOfJoining, EX.ActOfTeamMerger, EX.ActOfReassignment, CCO.ActOfArtifactEmployment, EX.Process]
@test("T20", "Entailed expansion", "Expanding an asserted membership generates the role and no historical event")
def _():
    st = members(); a = st.add(A("a17", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-02")))
    x = st.expand(a); roles = list(x.subjects(RDF.type, EX.MembershipRole))
    assert len(roles) == 1 and not instances_of_any(x, PROCESS_CLASSES) and not list(x.subject_objects(EX.occurred_on)); return "1 role marked Entailed; 0 processes; 0 dates"

@test("T21", "Entailed expansion", "Expanding uses generates a process of the general type only, with no date")
def _():
    ent = lambda a: "ex:p_%s a ex:Process ; ex:has_participant <%s> , <%s> ; pra:status pra:Entailed ; pra:entailedBy ex:%s ." % (a.id, a.s, a.o, a.id)
    st = Store([Decl(E("uses"), presumes="permanent", accept_on_record=frozenset({"lab_log"}), entailed=ent)])
    a = st.add(A("u1", E("tech_17"), E("uses"), E("instrument_42"), source="lab_log", observedAt=D("2026-10-02"))); x = st.expand(a)
    assert len(list(x.subjects(RDF.type, EX.Process))) == 1 and not list(x.subjects(RDF.type, CCO.ActOfArtifactEmployment)) and not list(x.subject_objects(EX.occurred_on)); return "1 generic process; no Act of Artifact Employment; no date"

@test("T22", "Entailed expansion", "Every generated entity is marked as entailed and points to its assertion")
def _():
    st = members(); a = st.add(A("a17", E("alice"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-03-02"))); x = st.expand(a)
    new = set(x.subjects(RDF.type, None)); assert all((s, PRA.status, PRA.Entailed) in x and (s, PRA.entailedBy, EX.a17) in x for s in new); return "%d generated entity, marked" % len(new)

# ---------- candidate versus sufficient rules ----------
CHAIN = Rule("describes_condition_chain", "SELECT ?s ?o ?support WHERE { ?s ex:has_continuant_part ?support . ?support ex:describes ?o }", kind="candidate",
             unchecked=("the specification prescribes some entity", "the described entity is causally relevant to it"))
FULL = Rule("describes_condition_full", "SELECT ?s ?o ?support WHERE { ?s ex:has_continuant_part ?support . ?support ex:describes ?o . ?s ex:prescribes ?x . ?o ex:causally_relevant_to ?x }")
SPEC = "ex:spec ex:has_continuant_part ex:d1 . ex:d1 ex:describes ex:ambient_temp . "
@test("T23", "Candidate rules", "CCO's property chain alone yields a recorded candidate and no edge")
def _():
    st = Store([Decl(E("describes_condition"), presumes="atemporal", rules=(CHAIN, FULL))], g(SPEC)); st.derive(NOW)
    assert not st.edges(NOW) and [a.status for a in st.A] == ["Recorded"]; return "status Recorded; unchecked: " + "; ".join(CHAIN.unchecked)

@test("T24", "Candidate rules", "With the two missing conditions evidenced, the sufficient rule yields an edge")
def _():
    st = Store([Decl(E("describes_condition"), presumes="atemporal", rules=(CHAIN, FULL))], g(SPEC + "ex:spec ex:prescribes ex:pump_output . ex:ambient_temp ex:causally_relevant_to ex:pump_output .")); st.derive(NOW)
    assert st.edges(NOW) and sorted(a.status for a in st.A) == ["Accepted", "Recorded"]; return "sufficient rule Accepted; candidate stays Recorded"

# ---------- ownership ----------
def owns_store(extra="", rule=OWNS_BUY):
    return Store([Decl(E("owns"), ending=OWNS_ENDING, rules=(rule,))], g(BUY + "ex:has_buyer ex:acme ; ex:has_seller ex:globex ; ex:has_good ex:lathe_3 . " + extra), BUY_SPEC(SPECIALIZED))
@test("T25", "Ownership", "A completed purchase establishes ownership from the completion date")
def _():
    st = owns_store(); st.derive(NOW); assert st.edges(NOW) and st.A[0].effectiveFrom == D("2026-08-19"); return "edge; effectiveFrom 2026-08-19"

@test("T26", "Ownership", "The owner renting the good out does not end ownership")
def _():
    st = owns_store("ex:rent1 a cco:ActOfRenting ; ex:has_provider ex:acme ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-01'^^xsd:date ."); st.derive(NOW)
    assert st.edges(NOW) and st.A[0].effectiveTo is None; return "edge remains"

@test("T27", "Ownership", "The rule as first drafted drops ownership silently when a third party sells the same good")
def _():
    st = owns_store(rule=OWNS_BUY_V1); st.derive(D("2026-09-01")); a = st.A[0]; before = bool(st.edges(D("2026-09-01")))
    st.G += g("ex:b3 a cco:ActOfBuying ; ex:has_buyer ex:initech ; ex:has_seller ex:hooli ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-15'^^xsd:date ."); st.derive(NOW)
    assert before and ("acme", "owns", "lathe_3") not in st.edges(NOW) and a.status == "Accepted" and st.state(a, NOW) == "unsupported"
    return "v1: edge withdrawn, status still Accepted, no conflict raised. The corrected rule raises Contested (T29)"

@test("T28", "Genuine termination", "The owner selling the good ends ownership on the sale date")
def _():
    st = owns_store("ex:b2 a cco:ActOfBuying ; ex:has_buyer ex:initech ; ex:has_seller ex:acme ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-15'^^xsd:date ."); st.derive(NOW)
    a = next(x for x in st.A if n(x.s) == "acme"); ed = st.edges(NOW)
    assert a.effectiveTo == D("2026-10-15") and ed == {("initech", "owns", "lathe_3")}; return "acme terminated 2026-10-15; initech owns"

@test("T29", "Contested", "A later sale of the good by a third party contests ownership and sets no end date")
def _():
    st = owns_store("ex:b3 a cco:ActOfBuying ; ex:has_buyer ex:initech ; ex:has_seller ex:hooli ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-15'^^xsd:date ."); st.derive(NOW)
    a = next(x for x in st.A if n(x.s) == "acme")
    assert a.status == "Contested" and a.effectiveTo is None and ("acme", "owns", "lathe_3") not in st.edges(NOW); return "acme Contested; effectiveTo empty"

@test("T30", "Ownership", "purchased from remains true after the buyer sells the good")
def _():
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,))], g(BUY + "ex:has_buyer ex:acme ; ex:has_seller ex:globex ; ex:has_good ex:lathe_3 . ex:b2 a cco:ActOfBuying ; ex:has_buyer ex:initech ; ex:has_seller ex:acme ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-15'^^xsd:date ."), BUY_SPEC(SPECIALIZED))
    st.derive(NOW); assert ("acme", "purchased_from", "globex") in st.edges(NOW); return "event edge persists"

# ---------- binding contract ----------
def buy_edges(data, positions):
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,)), Decl(E("owns"), ending=OWNS_ENDING, rules=(OWNS_BUY,))], g(data), BUY_SPEC(positions)); st.derive(NOW); return st.edges(NOW), st
@test("T31", "Binding contract", "Act of Buying: specialized predicates, role instances and a source mapping give the same edges")
def _():
    a, _ = buy_edges(BUY + "ex:has_buyer ex:acme ; ex:has_seller ex:globex ; ex:has_good ex:lathe_3 .", SPECIALIZED)
    b, _ = buy_edges(BUY + "ex:realizes ex:br , ex:sr ; cco:has_object ex:lathe_3 . ex:br a ex:BuyerRole ; ex:inheres_in ex:acme . ex:sr a ex:SellerRole ; ex:inheres_in ex:globex .", ROLES)
    c, _ = buy_edges(BUY + "ex:crm_customer ex:acme ; ex:crm_vendor ex:globex ; ex:crm_item ex:lathe_3 .", MAPPING)
    assert a == b == c == {("acme", "purchased_from", "globex"), ("acme", "owns", "lathe_3")}; return "identical edges under all three"

EMP = "ex:e1 a cco:ActOfEmployment ; pra:startedOn '2024-02-01'^^xsd:date ; "
def emp_edges(data, positions):
    st = Store([Decl(E("employed_by"), rules=(EMPLOYED,))], g(data), {C("ActOfEmployment"): {"positions": positions, "required": ("employee", "employer"), "distinct": (("employee", "employer"),)}}); st.derive(NOW); return st
@test("T32", "Binding contract", "Act of Employment: CCO's occupation role and specialized predicates give the same edge")
def _():
    a = emp_edges(EMP + "cco:has_agent ex:initech ; ex:realizes ex:or1 . ex:or1 a cco:OccupationRole ; ex:inheres_in ex:alice .", {"employee": "?act ex:realizes ?r . ?r a cco:OccupationRole ; ex:inheres_in ?employee .", "employer": "?act cco:has_agent ?employer ."})
    b = emp_edges(EMP + "ex:has_employee ex:alice ; ex:has_employer ex:initech .", {"employee": "?act ex:has_employee ?employee .", "employer": "?act ex:has_employer ?employer ."})
    assert a.edges(NOW) == b.edges(NOW) == {("alice", "employed_by", "initech")}; return "identical edge; works on CCO vocabulary plus one realizes link"

@test("T33", "Genuine termination", "An ongoing rule ends when the act is recorded as ended")
def _():
    st = emp_edges(EMP + "ex:has_employee ex:alice ; ex:has_employer ex:initech .", {"employee": "?act ex:has_employee ?employee .", "employer": "?act ex:has_employer ?employer ."}); a = st.A[0]
    st.G += g("ex:e1 pra:endedOn '2026-07-31'^^xsd:date ."); st.derive(NOW)
    assert not st.edges(NOW) and a.effectiveTo == D("2026-07-31"); return "effectiveTo 2026-07-31"

# ---------- rules with no occurrent ----------
LOCATED_QUERY = """
SELECT ?s ?o ?support ?support2 WHERE {
  ?support  pra:subject ?s ; pra:predicate ex:located_in ; pra:object ?m .
  ?support2 pra:subject ?m ; pra:predicate ex:located_in ; pra:object ?o .
  FILTER (?s != ?o)
}"""
def loc_decl():
    return Decl(E("located_in"), presumes="holds_at_time", reconfirm_days=365, accept_on_record=frozenset({"asset_survey", "bfo_import"}), source_reading="at_some_time",
                rules=(Rule("located_in_transitive", LOCATED_QUERY, over="operational"),))
@test("T34", "Structural projection", "A structural rule has no rule type and is current exactly while its premises are")
def _():
    st = Store([loc_decl()]); st.add(A("l1", E("pump_7"), E("located_in"), E("building_c"), source="asset_survey", observedAt=D("2025-11-01")))
    st.add(A("l2", E("building_c"), E("located_in"), E("site_north"), source="asset_survey", observedAt=D("2025-01-10")))
    st.derive(D("2025-12-01")); early = ("pump_7", "located_in", "site_north") in st.edges(D("2025-12-01"))
    st.derive(NOW); late = ("pump_7", "located_in", "site_north") in st.edges(NOW); da = [a for a in st.A if a.basis == "Derived"][0]
    assert early and not late and da.effectiveTo is None and st.state(da, NOW) == "unsupported" and loc_decl().rules[0].rtype is None
    return "derived on 2025-12-01; unsupported on 2026-11-24 after the premises lapsed; effectiveTo empty"

@test("T35", "Structural projection", "With both premises current the structural rule derives the edge")
def _():
    st = Store([loc_decl()]); st.add(A("l1", E("pump_7"), E("located_in"), E("building_c"), source="asset_survey", observedAt=D("2026-10-14")))
    st.add(A("l2", E("building_c"), E("located_in"), E("site_north"), source="asset_survey", observedAt=D("2026-09-01"))); st.derive(NOW)
    assert ("pump_7", "located_in", "site_north") in st.edges(NOW); return "edge derived"

HEAVIER = PFX + "SELECT ?a ?b WHERE { ?m1 ex:measures ?a ; ex:mass_kg ?ma ; ex:measured_on ?dt . ?m2 ex:measures ?b ; ex:mass_kg ?mb ; ex:measured_on ?dt . FILTER(?ma > ?mb) }"
@test("T36", "Quality projection", "A comparison of same-date measurements holds; different dates derive nothing")
def _():
    same = g("ex:m1 ex:measures ex:crate_a ; ex:mass_kg 40 ; ex:measured_on '2026-11-01'^^xsd:date . ex:m2 ex:measures ex:crate_b ; ex:mass_kg 25 ; ex:measured_on '2026-11-01'^^xsd:date .")
    diff = g("ex:m1 ex:measures ex:crate_a ; ex:mass_kg 40 ; ex:measured_on '2026-11-01'^^xsd:date . ex:m2 ex:measures ex:crate_b ; ex:mass_kg 25 ; ex:measured_on '2026-06-01'^^xsd:date .")
    assert [(n(r.a), n(r.b)) for r in same.query(HEAVIER)] == [("crate_a", "crate_b")] and not list(diff.query(HEAVIER)); return "1 pair; 0 pairs"

# ---------- temporal imports ----------
@test("T37", "Temporal imports", "A bare imported located in triple (at some time) supports no current edge")
def _():
    st = Store([loc_decl()]); a = st.add(A("i1", E("pump_7"), E("located_in"), E("building_c"), source="bfo_import"))
    assert a.status == "Accepted" and not st.edges(NOW) and st.state(a, NOW) == "undated"; return "Accepted; state undated; no edge"

@test("T38", "Temporal imports", "The same triple with an observation time inside the policy window supports an edge")
def _():
    st = Store([loc_decl()]); st.add(A("i2", E("pump_7"), E("located_in"), E("building_c"), source="bfo_import", observedAt=D("2026-10-14")))
    assert st.edges(NOW); return "edge present"

@test("T39", "Temporal imports", "A relation that holds throughout the subject's existence needs evidence that the subject exists now")
def _():
    dc = lambda: Decl(E("specifically_depends_on"), presumes="while_subject_exists", reconfirm_days=90, accept_on_record=frozenset({"bfo_import"}), source_reading="at_all_times_subject_exists")
    s1 = Store([dc()]); s1.add(A("q1", E("coat_of_paint_colour"), E("specifically_depends_on"), E("wall_3"), source="bfo_import"))
    s2 = Store([dc()], g("ex:coat_of_paint_colour pra:existenceEvidencedAt '2026-11-01'^^xsd:date .")); s2.add(A("q1", E("coat_of_paint_colour"), E("specifically_depends_on"), E("wall_3"), source="bfo_import"))
    assert not s1.edges(NOW) and s2.edges(NOW); return "no edge without existence evidence; edge with it"

# ---------- deontic predicates ----------
REG = "ex:reg_12 a cco:ProcessRegulation . "
REP_A = g(REG + "ex:reg_12 ex:prohibits ex:smoking_event_1 . ex:smoking_event_1 a ex:SmokingInLab .")
REP_B = g(REG + "ex:reg_12 ex:prohibits ex:SmokingInLab . ex:SmokingInLab a pra:ProcessKind .")
REP_C = g(REG + "ex:reg_12 ex:prohibits ex:spec_smoking . ex:spec_smoking a pra:ProcessSpecification ; pra:specifiesKind ex:SmokingInLab .")
@test("T40", "Deontic", "Instance as object: the graph asserts an instance of the prohibited process")
def _():
    assert len(list(REP_A.subjects(RDF.type, EX.SmokingInLab))) == 1; return "1 instance of SmokingInLab asserted: representation fails the requirement"

@test("T41", "Deontic", "Kind as object, and specification as object: no instance of the prohibited process is asserted")
def _():
    assert not list(REP_B.subjects(RDF.type, EX.SmokingInLab)) and not list(REP_C.subjects(RDF.type, EX.SmokingInLab)); return "0 instances under both"

@test("T42", "Deontic", "Both viable representations answer 'what does regulation 12 prohibit' with the same kind")
def _():
    qb = PFX + "SELECT ?k WHERE { ex:reg_12 ex:prohibits ?k . ?k a pra:ProcessKind }"; qc = PFX + "SELECT ?k WHERE { ex:reg_12 ex:prohibits ?sp . ?sp pra:specifiesKind ?k }"
    assert [n(r.k) for r in REP_B.query(qb)] == [n(r.k) for r in REP_C.query(qc)] == ["SmokingInLab"]; return "one hop for kind-as-object; two hops for specification-as-object"

@test("T43", "Deontic", "requires has an empty entailed expansion: no required process is generated")
def _():
    st = Store([Decl(E("requires"), accept_on_record=frozenset({"policy_register"}), closed_world_for=frozenset({"policy_register"}))])
    a = st.add(A("q9", E("reg_12"), E("requires"), E("AnnualInspection"), source="policy_register", observedAt=D("2026-01-01"))); x = st.expand(a)
    assert len(x) == 0 and st.edges(NOW); return "edge present; expansion generates 0 triples"

@test("T44", "Contested", "A regulation that both requires and prohibits the same kind is detected")
def _():
    gr = g(REG + "ex:reg_12 ex:prohibits ex:SmokingInLab ; ex:requires ex:SmokingInLab .")
    assert bool(gr.query(PFX + "ASK { ?r ex:prohibits ?k ; ex:requires ?k }").askAnswer); return "conflict found by a one-hop query on kinds"

@test("T45", "Expired evidence", "An assertion is not current before the time it was observed to hold")
def _():
    st = members(); a = st.add(A("a6", E("fay"), E("member_of"), E("team_atlas"), source="hr_system", observedAt=D("2026-10-14")))
    assert not st.edges(D("2026-06-01")) and st.edges(NOW); return "no edge on 2026-06-01; edge on 2026-11-24"

# ====================== draft 2 ======================
HR = lambda id, day: Extract(id, "hr_system", D(day))
def mem(id, who, source=None, seen=None, team="team_atlas", **k):
    return A(id, E(who), E("member_of"), E(team), source=source, observedAt=D(seen) if seen else None, **k)
def buy(id, buyer, seller, day, good="lathe_3"):
    return "ex:%s a cco:ActOfBuying ; ex:has_buyer ex:%s ; %s ex:has_good ex:%s ; pra:completedOn '%s'^^xsd:date . " % (id, buyer, "ex:has_seller ex:%s ;" % seller if seller else "", good, day)
def owns(ttl, *more):
    return Store([Decl(E("owns"), ending=OWNS_ENDING, rules=(OWNS_BUY,) + more, accept_on_record=frozenset({"asset_register"}), reconfirm_days=365)], g(ttl), BUY_SPEC(SPECIALIZED) | {C("ActOfOwnership"): {"positions": {"owner": "?act ex:has_owner ?owner .", "thing": "?act ex:has_thing ?thing ."}}})
ROLE = lambda who, r, on=None: "ex:%s ex:bearer_of ex:%s . ex:%s a ex:MembershipRole ; ex:within ex:team_atlas . " % (who, r, r) + ("ex:j_%s ex:establishes ex:%s ; ex:occurred_on '%s'^^xsd:date . " % (r, r, on) if on else "")
END = lambda r, on=None: "ex:l_%s ex:terminates ex:%s . " % (r, r) + ("ex:l_%s ex:occurred_on '%s'^^xsd:date . " % (r, on) if on else "")
ATLAS = lambda who: (who, "member_of", "team_atlas")

# ---------- identity view ----------
@test("T46", "Identity view", "Two sources with different IDs corroborate only through an identity view, and stop when the match is withdrawn")
def _():
    def run(pairs):
        st = Store([member_decl()], identity=pairs, view="employee-match/1")
        a = st.add(A("a1", E("hr_104"), E("member_of"), E("hr_t9"), source="meeting_note", observedAt=D("2026-11-01"))); st.add(A("a2", E("agent_91"), E("member_of"), E("team_atlas"), source="project_charter", observedAt=D("2026-11-03")))
        return st.edges(NOW), a.s
    same = [(E("hr_104"), E("agent_91")), (E("hr_t9"), E("team_atlas"))]
    assert run([])[0] == set() and run(same) == ({("agent_91", "member_of", "hr_t9")}, E("hr_104")) and run(same[:1])[0] == set(); return "no view: no edge; view: one edge, records keep their own IDs; one match withdrawn: no edge"

@test("T47", "Identity view", "One manager under two IDs is not a conflict; two managers still are")
def _():
    def run(pairs):
        st = Store([REPORTS()], identity=pairs); st.add(A("r1", E("alice"), E("reports_to"), E("bob_hr"), source="hr_system", observedAt=D("2026-10-01"))); st.add(A("r2", E("alice"), E("reports_to"), E("bob_ad"), source="org_chart", observedAt=D("2026-10-05"))); return len(st.edges(NOW)), {a.status for a in st.A}
    assert run([(E("bob_hr"), E("bob_ad"))]) == (1, {"Accepted"}) and run([]) == (0, {"Contested"}); return "matched: one edge; unmatched: both Contested"

@test("T48", "Identity view", "A rule joins evidence from two sources through the view")
def _():
    st = Store([member_decl()], g(ROLE("ben", "r1", "2026-04-12") + "ex:l1 ex:terminates ex:hr_role_7 ; ex:occurred_on '2026-09-30'^^xsd:date ."), identity=[(E("r1"), E("hr_role_7"))]); st.derive(D("2026-06-01"))
    assert not st.edges(NOW) and st.A[0].effectiveTo == D("2026-09-30"); return "the end recorded under the other ID ends the relation"

@test("T84", "Identity view", "Two objects the view never compared are reported as undetermined, not as different")
def _():
    def run(**k):
        st = Store([REPORTS()], **k); st.add(A("r1", E("alice"), E("reports_to"), E("bob_hr"), source="hr_system", observedAt=D("2026-10-01"))); st.add(A("r2", E("alice"), E("reports_to"), E("bob_ad"), source="org_chart", observedAt=D("2026-10-05"))); return st.edges(NOW), st.issues
    assert run() == (set(), [("bob_ad", "bob_hr", "identity undetermined")]) and run(distinct=[(E("bob_hr"), E("bob_ad"))]) == (set(), []); return "no edge either way; the report says which case it is"

@test("T85", "Identity view", "A node the view lists as split is not joined with any other")
def _():
    st = Store([member_decl()], identity=[(E("hr_104"), E("agent_91"))], split={E("agent_91")}); st.add(mem("a1", "hr_104", "meeting_note", "2026-11-01")); st.add(mem("a2", "agent_91", "project_charter", "2026-11-03"))
    assert not st.edges(NOW); return "no corroboration; no edge"

# ---------- extracts ----------
@test("T49", "Extracts", "A claim missing from a later extract is kept, and its absence changes nothing")
def _():
    st = members(); mar, sep = HR("hr-03", "2026-03-01"), HR("hr-09", "2026-09-01")
    a = st.add(mem("a1", "alice", extract=mar)); st.add(mem("b1", "ben", extract=mar)); st.add(mem("b2", "ben", extract=sep))
    assert st.edges(NOW) == {ATLAS("alice"), ATLAS("ben")} and st.state(a, NOW) == "current" and a.effectiveTo is None and a in st.A; return "alice absent in September: still current; effectiveTo empty"

@test("T50", "Extracts", "An absent claim still ends by an ending event, and still lapses if its source is open-world")
def _():
    L = "ex:l a ex:ActOfLeaving ; ex:has_agent ex:alice ; ex:leaves ex:team_atlas ; ex:occurred_on '2026-06-01'^^xsd:date ."
    s1 = members(L); a = s1.add(mem("a1", "alice", extract=HR("hr-03", "2026-03-01"))); s1.load(HR("hr-09", "2026-09-01"))
    s2 = members(); b = s2.add(mem("a1", "alice", extract=Extract("w1", "team_wiki", D("2026-03-01")))); s2.load(Extract("w2", "team_wiki", D("2026-09-01")))
    assert s1.state(a, NOW) == "terminated" and a.effectiveTo == D("2026-06-01") and s2.state(b, NOW) == "lapsed" and b.effectiveTo is None; return "terminated by the leaving act; lapsed by the period; neither by absence"

@test("T51", "Extracts", "A claim that is absent once and then returns is supported by both assertions")
def _():
    st = members(); a = st.add(mem("a1", "alice", extract=HR("hr-03", "2026-03-01"))); st.load(HR("hr-09", "2026-09-01")); b = st.add(mem("a2", "alice", extract=HR("hr-11", "2026-11-01")))
    assert st.edges(D("2026-10-01")) and st.edges(NOW) and (st.state(a, NOW), st.state(b, NOW)) == ("current", "current"); return "edge in October and November; both current"

@test("T52", "Extracts", "Two extracts of one source do not corroborate each other")
def _():
    st = members(); w = lambda i, x: Extract(i, "meeting_notes", D(x)); st.add(mem("a1", "dana", extract=w("n1", "2026-10-01"))); st.add(mem("a2", "dana", extract=w("n2", "2026-11-01")))
    assert not st.edges(NOW) and {a.status for a in st.A} == {"Recorded"}; return "both Recorded"

@test("T53", "Extracts", "Grounding missing from a later extract still supports the derived relation")
def _():
    st = members(); st.load(HR("hr-03", "2026-03-01"), ROLE("ben", "r1", "2026-01-10") + ROLE("carol", "r2", "2026-01-10")); st.load(HR("hr-09", "2026-09-01"), ROLE("carol", "r2", "2026-01-10"))
    assert st.edges(NOW) == {ATLAS("ben"), ATLAS("carol")} and all(a.effectiveTo is None for a in st.A); return "ben and carol both current"

@test("T87", "Extracts", "Whatever is resolved, every claim stays on record as it was made")
def _():
    L = "ex:l a ex:ActOfLeaving ; ex:has_agent ex:eve ; ex:leaves ex:team_atlas ; ex:occurred_on '2026-06-01'^^xsd:date ."
    st = Store([member_decl(), REPORTS()], g(L)); rep = lambda i, s, o, src, day: A(i, E(s), E("reports_to"), E(o), source=src, observedAt=D(day))
    for a in (rep("r1", "alice", "bob", "hr_system", "2026-01-01"), rep("r2", "alice", "chen", "hr_system", "2026-10-01"), rep("r3", "dana", "bob", "hr_system", "2026-10-01"), rep("r4", "dana", "chen", "org_chart", "2026-10-01"),
              mem("m1", "eve", "hr_system", "2026-03-01"), mem("m2", "fay", "team_wiki", "2026-03-01"), mem("m3", "gil", "hr_system", "2026-03-01")): st.add(a)
    fixed = lambda: [(a.id, a.s, a.p, a.o, a.basis, a.source, a.extract, a.observedAt, a.recordedAt, a.effectiveFrom) for a in st.A]
    before = fixed(); st.A[-1].status = "Rejected"; st.load(HR("hr-11", "2026-11-01")); st.evaluate(NOW); got = [st.state(a, NOW) for a in st.A]
    assert fixed() == before and got == ["superseded", "current", "contested", "contested", "terminated", "lapsed", "rejected"] and all(st.A[i].log for i in (0, 2, 3, 4)); return "7 claims in, 7 on record, fixed fields unchanged; changes of status logged"

# ---------- admission ----------
@test("T54", "Admission of grounding", "A sufficient rule does not turn a source that is not accepted into one that is")
def _():
    src = lambda s: Extract("x-" + s, s, D("2026-11-01")); st = members(); st.load(src("meeting_note"), ROLE("ben", "r1", "2026-04-12")); assert not st.edges(NOW) and st.A[0].status == "Recorded"
    s2 = members(); s2.load(src("hr_system"), ROLE("ben", "r1", "2026-04-12")); assert s2.edges(NOW)
    st.add(mem("a1", "ben", "project_charter", "2026-11-03")); assert st.edges(NOW); return "note: Recorded; HR: Accepted; note plus an independent charter: Accepted"

@test("T55", "Admission of grounding", "A type stated only by a source that is not accepted does not complete an accepted match")
def _():
    st = members(); st.load(Extract("h", "hr_system", D("2026-11-01")), "ex:ben ex:bearer_of ex:r1 . ex:r1 ex:within ex:team_atlas . ex:j ex:establishes ex:r1 ; ex:occurred_on '2026-04-12'^^xsd:date ."); st.load(Extract("n", "meeting_note", D("2026-11-01")), "ex:r1 a ex:MembershipRole .")
    assert not st.edges(NOW) and st.A[0].status == "Recorded"; return "Recorded; no edge"

@test("T56", "Admission", "Corroboration needs two independent sources and no rejection; age does not matter")
def _():
    def run(x, y, reject=False, origin=()):
        dc = member_decl(); dc.same_origin = origin; st = Store([dc]); a = st.add(mem("a1", "dana", *x)); st.add(mem("a2", "dana", *y))
        if reject: a.status = "Rejected"
        return bool(st.edges(NOW))
    note, charter = ("meeting_note", "2026-11-01"), ("project_charter", "2026-11-03")
    got = [run(note, charter), run(note, charter, reject=True), run(("meeting_note", "2019-11-01"), charter), run((None, "2026-11-01"), charter), run(note, charter, origin=(frozenset({"meeting_note", "project_charter"}),))]
    assert got == [True, False, True, False, False], got; return "admitted, also by a seven-year-old note; not when one is rejected, has no source, or copies the other"

@test("T90", "Admission", "An old claim confirms a new one until something contradicts it, and never holds an edge itself")
def _():
    old = lambda: mem("a1", "dana", "meeting_note", "2019-11-01"); new = lambda: mem("a2", "dana", "project_charter", "2026-11-03")
    st = members(); st.add(old()); assert not st.edges(NOW); st.add(new()); assert st.edges(NOW) and st.A[0].timing == "lapsed" and not st.edges(D("2026-11-01"))
    two = members(); two.add(old()); two.add(mem("a2", "dana", "project_charter", "2020-11-03")); assert not two.edges(NOW)
    left = members("ex:l a ex:ActOfLeaving ; ex:has_agent ex:dana ; ex:leaves ex:team_atlas ; ex:occurred_on '2021-06-01'^^xsd:date ."); left.add(old()); left.add(new()); assert not left.edges(NOW)
    dc = REPORTS(); dc.accept_on_record = frozenset(); r = lambda i, who, src, day: A(i, E("alice"), E("reports_to"), E(who), source=src, observedAt=D(day))
    f = Store([dc]); f.add(r("r1", "bob", "org_chart", "2019-01-01")); f.add(r("r3", "bob", "project_charter", "2026-11-03")); before = len(f.edges(NOW)); f.add(r("r2", "chen", "org_chart", "2022-01-01")); assert before == 1 and not f.edges(NOW)
    g1 = members(); g1.load(Extract("o", "meeting_note", D("2019-11-01")), ROLE("dana", "r1", "2018-04-12")); g1.add(new()); assert g1.edges(NOW)
    return "old and new: one edge; both old: none; a leaving act, or the old source's own later answer, stops it; an old derived claim confirms too"

@test("T57", "Admission", "An ending event stated only by a source that is not accepted ends nothing")
def _():
    st = members(ROLE("ben", "r1", "2026-04-12")); st.load(Extract("n", "meeting_note", D("2026-11-01")), END("r1", "2026-09-30")); assert st.edges(NOW) and st.A[0].effectiveTo is None; return "edge remains; effectiveTo empty"

@test("T58", "Entailed expansion", "An assertion's own expansion never becomes evidence for it")
def _():
    st = members(); a = st.add(mem("a17", "alice", "hr_system", "2026-03-02")); st.G += st.expand(a); assert st.edges(NOW) and len(st.A) == 1
    a.status = "Rejected"; assert not st.edges(NOW); return "nothing derived from the entailed role; rejection withdraws the edge"

# ---------- time ----------
@test("T59", "Time", "No relation is current before it began: derived, asserted, structural and permanent")
def _():
    JAN = D("2026-01-15"); st = owns(buy("b1", "acme", "globex", "2026-08-19")); p = Store([Decl(E("purchased_from"), presumes="permanent", accept_on_record=frozenset({"crm"}), rules=(PURCHASED,))], g(buy("b1", "acme", "globex", "2026-08-19")), BUY_SPEC(SPECIALIZED)); p.add(A("x", E("hooli"), E("purchased_from"), E("globex"), source="crm", effectiveFrom=D("2026-08-01"), observedAt=D("2026-09-01")))
    assert not st.edges(JAN) and st.edges(NOW) and not p.edges(JAN) and len(p.edges(NOW)) == 2 and st.state(st.A[0], JAN) == "not_yet"; return "January: not_yet; November: current"

@test("T60", "Time", "An end date recorded in advance takes effect on that date, not before")
def _():
    st = emp_edges(EMP + "ex:has_employee ex:alice ; ex:has_employer ex:initech ; pra:endedOn '2027-12-31'^^xsd:date .", {"employee": "?act ex:has_employee ?employee .", "employer": "?act ex:has_employer ?employer ."})
    assert st.edges(NOW) and not st.edges(D("2027-12-31")) and st.state(st.A[0], D("2028-01-01")) == "terminated"; return "current in 2026; terminated from 2027-12-31"

@test("T61", "Time", "The answer for a past date does not depend on when the end was learned")
def _():
    st = members(BEN + END("r1", "2026-09-30")); assert st.edges(D("2026-06-01")) == {ATLAS("ben")} and not st.edges(NOW); return "current on 2026-06-01, terminated on 2026-11-24, from the same data"

@test("T62", "Time", "A corrected ending event corrects effectiveTo, and a retracted one clears it")
def _():
    st = members(BEN + END("r1", "2026-05-30")); st.derive(D("2026-05-01")); a = st.A[0]; st.G = g(BEN + END("r1", "2026-06-30")); st.derive(NOW); second = a.effectiveTo; st.G = g(BEN); st.derive(NOW)
    assert second == D("2026-06-30") and a.effectiveTo is None and st.edges(NOW) and [x[1] for x in a.log if x[0] == "effectiveTo"] == [D("2026-05-30"), D("2026-06-30"), None]; return "2026-05-30, then 2026-06-30, then empty; all three logged"

@test("T63", "Time", "Without a period or a closed world, a claim is current only on the day it was observed")
def _():
    st = Store([Decl(E("located_in"), presumes="holds_at_time", accept_on_record=frozenset({"x"}))]); st.add(A("l", E("p"), E("located_in"), E("b"), source="x", observedAt=D("2026-11-01")))
    assert st.edges(D("2026-11-01")) and not st.edges(D("2026-11-02")); return "current on 2026-11-01; lapsed on 2026-11-02"

@test("T64", "Expired evidence", "A derived relation lapses with its open-world grounding")
def _():
    st = members(); st.load(Extract("w", "team_wiki", D("2026-03-01")), ROLE("eve", "r1", "2020-01-01")); assert st.edges(D("2026-06-01")) and not st.edges(NOW) and st.state(st.A[0], NOW) == "lapsed" and st.A[0].effectiveTo is None; return "current at day 92; lapsed at day 268; effectiveTo empty"

@test("T65", "Loss of warrant", "An event relation loses its support when its evidence is retracted")
def _():
    st = Store([Decl(E("purchased_from"), presumes="permanent", rules=(PURCHASED,))], g(buy("b1", "acme", "globex", "2026-08-19")), BUY_SPEC(SPECIALIZED)); before = st.edges(NOW); st.G = g(""); assert before and not st.edges(NOW) and st.state(st.A[0], NOW) == "unsupported"; return "unsupported"

@test("T66", "Time", "A derived relation whose start is unknown is current from when it was first read, and undated if never read from a source")
def _():
    st = members(); st.load(HR("h", "2026-06-01"), ROLE("ben", "r1")); s2 = members(ROLE("ben", "r1")); s2.derive(NOW)
    assert not st.edges(D("2026-05-01")) and st.edges(NOW) and not s2.edges(NOW) and s2.state(s2.A[0], NOW) == "undated"; return "from 2026-06-01; undated"

@test("T67", "Time", "Existence evidenced later does not count earlier")
def _():
    st = Store([Decl(E("sdo"), presumes="while_subject_exists", reconfirm_days=90, accept_on_record=frozenset({"i"}))], g("ex:c pra:existenceEvidencedAt '2026-11-01'^^xsd:date .")); st.add(A("q", E("c"), E("sdo"), E("w"), source="i")); assert not st.edges(D("2020-01-01")) and st.edges(NOW); return "no edge in 2020; edge in 2026"

# ---------- ends ----------
@test("T68", "Genuine termination", "An ending event ends an asserted relation too")
def _():
    st = members("ex:l a ex:ActOfLeaving ; ex:has_agent ex:alice ; ex:leaves ex:team_atlas ; ex:occurred_on '2026-06-01'^^xsd:date ."); a = st.add(mem("a1", "alice", "hr_system", "2026-03-02")); assert not st.edges(NOW) and a.effectiveTo == D("2026-06-01") and st.edges(D("2026-05-31")); return "effectiveTo 2026-06-01"

@test("T69", "Contested", "A source that still reports the relation after its recorded end contests it; an end from an earlier period does not")
def _():
    L = "ex:l a ex:ActOfLeaving ; ex:has_agent ex:alice ; ex:leaves ex:team_atlas ; ex:occurred_on '2026-06-01'^^xsd:date ."
    s1 = members(L); a = s1.add(mem("a1", "alice", "hr_system", "2026-10-01", effectiveFrom=D("2025-01-01"))); s2 = members(L); s2.add(mem("a1", "alice", "hr_system", "2026-10-01", effectiveFrom=D("2026-08-01")))
    assert not s1.edges(NOW) and a.status == "Contested" and a.effectiveTo is None and s2.edges(NOW); return "start before the end: Contested; start after it: current"

@test("T70", "Genuine termination", "The end of one role ends only the membership that rests on it")
def _():
    st = members(ROLE("al", "r1", "2024-01-01") + ROLE("al", "r2", "2024-06-01") + END("r1", "2025-05-01")); assert st.edges(NOW) == {ATLAS("al")} and sorted(st.state(a, NOW) for a in st.A if a.supports == (E("r2"),)) == ["current"]; return "membership stands on the second role"

@test("T71", "Genuine termination", "A role whose end has no date gives no edge and no effectiveTo")
def _():
    st = members(BEN); st.derive(NOW); st.G += g(END("r1")); assert not st.edges(NOW) and st.A[0].effectiveTo is None and st.state(st.A[0], NOW) == "unsupported"; return "unsupported; effectiveTo empty"

# ---------- ownership ----------
CYCLE = [buy("b1", "acme", "globex", "2026-01-10"), buy("b2", "initech", "acme", "2026-03-10"), buy("b3", "acme", "initech", "2026-06-10")]
@test("T72", "Ownership", "Buying a good back restores ownership, whatever order the acts arrive in")
def _():
    owner = lambda st, x: {e[0] for e in st.edges(D(x))}; seen = set()
    for perm in itertools.permutations(CYCLE):
        whole = owns("".join(perm)); step = owns("")
        for t in perm: step.G += g(t); step.derive(NOW)
        for st in (whole, step): seen.add(tuple(tuple(sorted(owner(st, x))) for x in ("2026-02-01", "2026-04-01", "2026-11-24")))
    assert seen == {(("acme",), ("initech",), ("acme",))}, seen; return "acme, initech, acme in all 12 runs"

@test("T73", "Ownership", "Destruction of the good ends ownership")
def _():
    st = owns(buy("b1", "acme", "globex", "2026-08-19") + "ex:x a ex:Destruction ; ex:has_good ex:lathe_3 ; pra:completedOn '2026-10-01'^^xsd:date ."); assert not st.edges(NOW) and st.A[0].effectiveTo == D("2026-10-01"); return "effectiveTo 2026-10-01"

@test("T74", "Contested", "A purchase that no recorded disposal explains contests both buyers")
def _():
    for seller in ("hooli", None):
        st = owns(buy("b1", "acme", "globex", "2026-01-10") + buy("b2", "initech", seller, "2026-10-15")); assert not st.edges(NOW) and [a.status for a in st.A] == ["Contested"] * 2 and st.edges(D("2026-09-01")) == {("acme", "owns", "lathe_3")}
    return "sold by a third party, or seller not recorded: both Contested from 2026-10-15; acme's ownership stands before that"

@test("T75", "Contested", "Buying and selling on the same day is contested, because the order is unknown")
def _():
    st = owns(buy("b1", "acme", "globex", "2026-08-19") + buy("b2", "initech", "acme", "2026-08-19")); st.derive(NOW); a = next(a for a in st.A if n(a.s) == "acme"); assert st.edges(NOW) == {("initech", "owns", "lathe_3")} and a.status == "Contested" and a.effectiveTo is None; return "acme Contested; initech owns"

@test("T76", "Ownership", "A sale ends ownership under both rules, including an act of ownership nobody closed")
def _():
    st = owns(buy("b1", "acme", "globex", "2026-01-10") + "ex:o1 a cco:ActOfOwnership ; ex:has_owner ex:acme ; ex:has_thing ex:lathe_3 ; pra:startedOn '2026-01-10'^^xsd:date . ", OWNS_ACT); one = len([a for a in st.A if st.state(a, NOW) == "current"]) if st.edges(NOW) else 0
    st.add(A("reg", E("acme"), E("owns"), E("lathe_3"), source="asset_register", observedAt=D("2026-02-01"))); st.G += g(buy("b2", "initech", "acme", "2026-03-10")); ed = st.edges(NOW)
    assert one == 2 and ed == {("initech", "owns", "lathe_3")} and {a.effectiveTo for a in st.A if n(a.s) == "acme"} == {D("2026-03-10")}; return "two rules of different types gave one edge; the sale ended both, and the register's claim"

# ---------- supersession and contest ----------
@test("T77", "Superseded", "A source's later statement replaces its earlier one for a functional predicate, with no end date")
def _():
    st = Store([REPORTS()]); r = lambda i, o, day, src="hr_system", **k: st.add(A(i, E("alice"), E("reports_to"), E(o), source=src, observedAt=D(day), **k)); a = r("r1", "bob", "2026-01-01"); r("r2", "chen", "2026-10-01")
    assert st.edges(NOW) == {("alice", "reports_to", "chen")} and a.status == "Superseded" and a.effectiveTo is None and st.edges(D("2026-06-01")) == {("alice", "reports_to", "bob")}; return "bob in June, chen in November; bob Superseded, effectiveTo empty"

@test("T78", "Contested", "One reading that gives two objects for a functional predicate is contested, not superseded")
def _():
    st = Store([REPORTS()]); e = HR("h", "2026-10-01"); [st.add(A(i, E("alice"), E("reports_to"), E(o), extract=e)) for i, o in (("r1", "bob"), ("r2", "chen"))]; assert not st.edges(NOW) and {a.status for a in st.A} == {"Contested"}; return "both Contested"

@test("T79", "Contested", "Rejecting one side of a contest restores the other")
def _():
    st = Store([REPORTS()]); a = st.add(A("r1", E("alice"), E("reports_to"), E("bob"), source="hr_system", observedAt=D("2026-10-01"))); st.add(A("r2", E("alice"), E("reports_to"), E("chen"), source="org_chart", observedAt=D("2026-10-05"))); before = st.edges(NOW); a.status = "Rejected"
    assert not before and st.edges(NOW) == {("alice", "reports_to", "chen")}; return "no edge, then chen"

# ---------- rules over current relations ----------
def chain(k):
    st = Store([loc_decl()]); [st.add(A("l%d" % i, E("n%d" % i), E("located_in"), E("n%d" % ((i + 1) % k)), source="asset_survey", observedAt=D("2026-10-01"))) for i in range(k)]; return st
@test("T80", "Structural projection", "A transitive rule reaches the whole chain and cites the assertions it rests on")
def _():
    st = chain(6); st.A.pop(); ed = st.edges(NOW); a = next(a for a in st.A if a.basis == "Derived" and (n(a.s), n(a.o)) == ("n0", "n5")); assert len(ed) == 15 and a.supports == ("l0", "l1", "l2", "l3", "l4"); return "15 edges over a chain of 5; the longest cites all 5 assertions"

@test("T81", "Structural projection", "Derived relations cannot hold each other up, and a cycle ends")
def _():
    st = chain(3); full = len(st.edges(NOW)); st.A[0].status = "Rejected"; left = st.edges(NOW); st.A[1].status = "Rejected"; st.A[2].status = "Rejected"; assert full == 6 and left == {("n1", "located_in", "n2"), ("n2", "located_in", "n0"), ("n1", "located_in", "n0")} and not st.edges(NOW); return "6 edges; 3 after one premise is rejected; 0 when all are"

@test("T86", "Structural projection", "A derived relation cites no premise it could do without")
def _():
    st = Store([loc_decl()]); [st.add(A("l%d" % k, E("n%d" % i), E("located_in"), E("n%d" % j), source="asset_survey", observedAt=D("2026-10-01"))) for k, (i, j) in enumerate([(3, 4), (4, 2), (0, 3), (0, 1), (1, 0), (2, 0)])]; st.edges(NOW)
    cur = [a for a in st.A if a.basis == "Derived" and a.timing == "current"]; assert cur and not any(a is not b and (a.s, a.o) == (b.s, b.o) and set(b.supports) < set(a.supports) for a in cur for b in cur); return "%d derived assertions, none resting on a larger set than another for the same relation" % len(cur)

# ---------- described things ----------
def sites(*seen, **k):
    dc = loc_decl(); dc.rules = (); dc.cardinality = k.get("card", "many"); st = Store([dc])
    for i, (day, name) in enumerate(seen): st.add(A("x%d" % i, E("sensor_1"), E("located_in"), E("site_%d" % i), source="asset_survey", observedAt=D(day), described="sensor.site=" + name))
    return st
@test("T88", "Described things", "A description repeated in a later extract gives one edge, and both claims stay")
def _():
    st = sites(("2026-09-01", "North"), ("2026-10-01", "North"), ("2026-11-01", "North"))
    late, early = st.edges(NOW), st.edges(D("2026-09-15")); assert late == {("sensor_1", "located_in", "site_2")} and early == {("sensor_1", "located_in", "site_0")} and len(st.A) == 3 and not any(a.effectiveTo for a in st.A) and st.edges(NOW) == late; return "3 claims, 1 edge, from the latest reading; the first reading's edge for September; no end date"

@test("T89", "Described things", "A different description is not the same claim again")
def _():
    two = (("2026-10-01", "North"), ("2026-11-01", "South")); assert len(sites(*two).edges(NOW)) == 2 and sites(*two, card="functional").edges(NOW) == {("sensor_1", "located_in", "site_1")}; return "many allowed: both stay; one allowed: the later answer"

# ---------- one answer per question ----------
@test("T82", "Determinism", "Order of arrival and earlier evaluations never change a result")
def _():
    import random
    items = [("a", lambda: mem("a1", "alice", "meeting_note", "2026-10-01")), ("a", lambda: mem("a2", "alice", "project_charter", "2026-10-09")), ("a", lambda: A("r1", E("alice"), E("reports_to"), E("bob"), source="hr_system", observedAt=D("2026-01-01"))), ("a", lambda: A("r2", E("alice"), E("reports_to"), E("chen"), source="org_chart", observedAt=D("2026-05-01"))),
             ("a", lambda: A("r3", E("alice"), E("reports_to"), E("chen"), source="hr_system", observedAt=D("2026-07-01"))), ("l", HR("h1", "2026-02-01"), ROLE("ben", "r1", "2026-01-10")), ("l", HR("h2", "2026-08-01"), ROLE("carol", "r2")), ("l", Extract("w", "team_wiki", D("2026-04-01")), ROLE("eve", "r3") + ROLE("ben", "r1", "2026-01-10"))]
    days = [D(x) for x in ("2026-01-20", "2026-03-01", "2026-06-01", "2026-08-15", "2026-11-24")]; rnd = random.Random(1); seen = set()
    for trial in range(8):
        its = items[:]; rnd.shuffle(its); st = Store([member_decl(), REPORTS()]); out = {}
        for it in its:
            st.add(it[1]()) if it[0] == "a" else st.load(it[1], it[2])
            if trial % 2: st.derive(rnd.choice(days))
        for day in rnd.sample(days, len(days)): out[day] = tuple(sorted(st.edges(day)))
        seen.add(tuple(sorted(out.items())))
    assert len(seen) == 1, seen; return "8 random orders, 5 dates each, half with evaluations in between: one result, " + "/".join(str(len(e)) for _, e in next(iter(seen))) + " edges"

@test("T83", "Loss of warrant", "A derived relation goes when one of its premises is contested")
def _():
    dc = loc_decl(); dc.cardinality = "functional"; top = Decl(E("reachable"), presumes="atemporal", rules=(Rule("reach", "SELECT ?s ?o ?support WHERE { ?support pra:subject ?s ; pra:predicate ex:located_in ; pra:object ?o }", over="operational"),)); dc.rules = ()
    st = Store([dc, top]); st.add(A("l1", E("p"), E("located_in"), E("b"), source="asset_survey", observedAt=D("2026-10-01"))); one = len(st.edges(NOW)); st.add(A("l2", E("p"), E("located_in"), E("c"), source="bfo_import", observedAt=D("2026-10-01"))); assert one == 2 and not st.edges(NOW)
    dc = loc_decl(); dc.cardinality = "functional"; s2 = Store([dc, top]); [s2.add(A(i, E(s), E("located_in"), E(o), source="asset_survey", observedAt=D("2026-10-01"))) for i, s, o in (("l1", "p", "b"), ("l2", "b", "c"))]
    assert s2.edges(NOW) == {("b", "located_in", "c"), ("b", "reachable", "c")}, s2.edges(NOW); return "2 edges, then 0; also when the contest comes from another derived relation"

# ====================== draft 3, from the review of January 2027 ======================
LEFT = lambda who, on: "ex:l_%s a ex:ActOfLeaving ; ex:has_agent ex:%s ; ex:leaves ex:team_atlas ; ex:occurred_on '%s'^^xsd:date ." % (who, who, on)
@test("T91", "Superseded", "A replaced answer does not come back when its replacement ends")
def _():
    def run(day, again=False, reject=False):
        st = Store([REPORTS()]); rep = lambda i, who, seen, **k: st.add(A(i, E("mia"), E("reports_to"), E(who), extract=HR(i, seen), **k))
        rep("a", "lou", "2026-01-01"); b = rep("b", "kai", "2026-02-01", effectiveTo=D("2026-03-01"))
        if again: rep("c", "lou", "2026-04-01")
        if reject: b.status = "Rejected"
        return {e[2] for e in st.edges(D(day))}
    got = [run("2026-01-15"), run("2026-02-15"), run("2026-03-01"), run("2026-04-02"), run("2026-04-02", again=True), run("2026-03-01", reject=True)]
    assert got == [{"lou"}, {"kai"}, set(), set(), {"lou"}, {"lou"}], got; return "lou, kai, nobody; lou again only when the source says so, or when the claim about kai is rejected"

@test("T92", "Time", "A past date has two answers: what is known now about it, and what was known then")
def _():
    st = members(); st.add(mem("n", "mia", "note", "2026-01-01")); st.add(mem("w", "mia", "wire", "2026-03-01", effectiveFrom=D("2026-01-01"))); feb, mar = D("2026-02-01"), D("2026-03-01")
    hr = members(); hr.add(mem("h", "mia", "hr_system", "2026-03-01", effectiveFrom=D("2026-01-01")))
    late = members(); x = late.add(mem("h", "mia", "hr_system", "2026-01-01")); x.status = "Rejected"; x.decidedAt = mar
    got = [bool(s.edges(feb, k)) for s in (st, hr) for k in (None, feb, mar)] + [bool(late.edges(feb, k)) for k in (None, feb)]
    assert got == [True, False, True, True, False, True, False, True] and bool(st.edges(feb)), got; return "February as known now: edge; February as known in February: none; the same for one trusted source and for two that agree; a later rejection is not known earlier"

@test("T93", "Contested", "Two unrelated buyers on one day contest each other, as on different days")
def _():
    two = lambda day, *more: owns(buy("x", "lou", None, "2026-02-01") + buy("y", "kai", None, day) + "".join(more)).edges(D("2026-02-10"))
    resale = owns(buy("x", "lou", "zed", "2026-02-01") + buy("y", "kai", "lou", "2026-02-01")).edges(D("2026-02-10"))
    assert not two("2026-02-01") and not two("2026-02-02") and resale == {("kai", "owns", "lathe_3")}; return "no owner shown in either case; a recorded resale on that day still gives the second buyer"

@test("T94", "Admission of grounding", "Old claims do not vouch for a match that no one source states today")
def _():
    def run(whole):
        st = members(); [st.add(mem(s, "mia", s, "2020-01-01")) for s in ("archive1", "archive2")]
        half = "ex:mia ex:bearer_of ex:r .", "ex:r a ex:MembershipRole ; ex:within ex:team_atlas ."
        st.load(Extract("p1", "note", D("2026-02-01")), " ".join(half) if whole else half[0]); st.load(Extract("p2", "wire", D("2026-02-01")), half[1]); return bool(st.edges(D("2026-02-01")))
    assert (run(False), run(True)) == (False, True); return "half in each source: Recorded; whole in one source: confirmed by the old claims"

@test("T95", "Admission", "Groups of sources that overlap count as one origin")
def _():
    def run(x, y, groups):
        dc = member_decl(); dc.same_origin = tuple(map(frozenset, groups)); st = Store([dc]); st.add(mem("1", "mia", x, "2026-02-01")); st.add(mem("2", "mia", y, "2026-02-01")); return bool(st.edges(D("2026-02-01")))
    for gs in itertools.permutations(["ab", "bc", "de"]): assert [run(x, y, gs) for x, y in ("ab", "ac", "bc", "ad", "de", "af")] == [False, False, False, True, False, True]
    return "a and c, both linked to b, are one; the order of the list does not matter"

@test("T96", "Genuine termination", "A departure before a known future start ends nothing")
def _():
    def run(start, left="2026-03-01"):
        st = members(); a = st.add(mem("h", "mia", "hr_system", "2026-02-01", effectiveFrom=D(start))); st.load(HR("x", left), LEFT("mia", left)); return bool(st.edges(D("2026-04-02"))), a.effectiveTo
    assert run("2026-04-01") == (True, None) and run("2026-01-10") == (False, D("2026-03-01")); return "start in April, departure in March: a member; start in January: ended"

@test("T97", "Genuine termination", "A recorded departure stands until it is corrected")
def _():
    def run(day, more=None, wiki=True):
        st = members(); st.add(mem("h", "mia", "hr_system", "2026-02-01"))
        if wiki: st.load(Extract("x", "team_wiki", D("2026-03-01")), LEFT("mia", "2026-03-01"))
        b = st.add(more()) if more else None; return bool(st.edges(D(day))), b and b.status
    relisted = lambda: mem("h2", "mia", extract=HR("h2", "2026-05-01")); rejoined = lambda: mem("h2", "mia", extract=HR("h2", "2026-05-01"), effectiveFrom=D("2026-04-15"))
    got = [run("2026-03-01")[0], run("2026-08-28")[0], run("2026-08-29")[0], run("2030-01-01")[0], run("2026-06-01", relisted), run("2026-06-01", rejoined), run("2026-08-29", wiki=False)[0]]
    assert got == [False, False, False, False, (False, "Contested"), (True, "Accepted"), True], got; return "no return on day 181; listed again: Contested; a new start: a member; the departure retracted: a member"

@test("T98", "Time", "The source's own observation date, where it gives one, decides how old a claim is")
def _():
    dc = loc_decl(); dc.rules = (); dc.cardinality = "functional"; at = lambda i, o, seen: A(i, E("p"), E("located_in"), E(o), source="asset_survey", observedAt=D("2026-11-01"), sourceObservedAt=D(seen))
    def run(*xs): st = Store([dc]); [st.add(x) for x in xs]; return {e[2] for e in st.edges(NOW)}
    got = [run(at("1", "a", "2001-05-01")), run(at("1", "a", "2026-10-01")), run(at("1", "a", "2026-09-01"), at("2", "b", "2026-10-01")), run(at("1", "a", "2026-10-01"), at("2", "b", "2026-10-01"))]
    assert got == [set(), {"a"}, {"b"}, set()], got; return "seen in 2001 and read today: not current; two sightings in one file: the later; on one day: contested"

@test("T99", "Time", "Places that state different starts for one claim give no start, and the difference is reported")
def _():
    a, b = D("2026-01-01"), D("2026-02-01"); assert one_date([a, a]) == (a, None) and one_date([a, b]) == (None, [a, b]) and one_date([]) == (None, None); return "agreed: the date; different: unknown, with both reported"

if __name__ == "__main__":
    for r in RESULTS: print("%-4s %-5s %-24s %s\n       -> %s" % (r[0], r[3], r[1], r[2], r[4]))
    from collections import Counter
    print(Counter(r[3] for r in RESULTS), len(RESULTS))
    sys.exit(any(r[3] != "pass" for r in RESULTS))

"""Independent review probes for relational draft 2. Run with Python and rdflib.

This is a diagnostic report. It prints differences from review recommendations.
Neither the draft evaluator nor its fixture files are changed.
"""
from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "relational"))
from pra_semantic_fixtures import (A, E, Extract, HR, REPORTS, Store, buy,
                                   member_decl, members, mem, owns)

D = date.fromisoformat
team = {("mia", "member_of", "team_atlas")}
checks = []


def check(case, store, day, expected):
    got = store.edges(D(day))
    ok = got == expected
    checks.append(ok)
    print(case, day, "agrees" if ok else "differs", "expected", sorted(expected),
          "observed", sorted(got), "statuses",
          sorted((a.id, a.status, a.timing) for a in store.A))


# A. A successor ends. The predecessor was superseded with no evidence of a return.
s = Store([REPORTS()])
for i, manager, day, end in [("a", "lou", "01", None), ("b", "kai", "02", D("2026-03-01"))]:
    s.add(A(i, E("mia"), E("reports_to"), E(manager),
            extract=HR(i, "2026-" + day + "-01"), effectiveTo=end))
check("A", s, "2026-01-15", {("mia", "reports_to", "lou")})
check("A", s, "2026-02-15", {("mia", "reports_to", "kai")})
check("A", s, "2026-03-01", set())

# B. A March claim with a January start cannot corroborate a note by February.
s = members()
s.add(mem("n", "mia", "note", "2026-01-01"))
s.add(mem("w", "mia", "wire", "2026-03-01", effectiveFrom=D("2026-01-01")))
check("B", s, "2026-02-01", set())
check("B", s, "2026-03-01", team)

# C. Two unrelated buyers of one good with no disposal, on equal or separate dates.
for day in ("01", "02"):
    s = owns(buy("x", "lou", None, "2026-02-01") +
             buy("y", "kai", None, "2026-02-" + day))
    check("C" + day, s, "2026-02-10", set())

# D. Two lapsed claims, then two current fragments, neither a complete witness.
s = members()
for source in ("archive1", "archive2"):
    s.add(mem(source, "mia", source, "2020-01-01"))
s.load(Extract("part1", "note", D("2026-02-01")), "ex:mia ex:bearer_of ex:r .")
s.load(Extract("part2", "wire", D("2026-02-01")),
       "ex:r a ex:MembershipRole ; ex:within ex:team_atlas .")
check("D", s, "2026-02-01", set())

# E. Overlapping common-origin groups. The proposed rule takes the closure.
for candidate in ("b", "c"):
    d = member_decl()
    d.same_origin = (frozenset({"a", "b"}), frozenset({"b", "c"}))
    s = Store([d])
    for source in ("a", candidate):
        s.add(mem(source, "mia", source, "2026-02-01"))
    check("E" + candidate, s, "2026-02-01", set())

leave = ('ex:l a ex:ActOfLeaving ; ex:has_agent ex:mia ; ex:leaves ex:team_atlas ; '
         'ex:occurred_on "2026-03-01"^^xsd:date .')

# F. A planned April start was announced in February. A March departure predates it.
s = members()
s.add(mem("h", "mia", "hr_system", "2026-02-01", effectiveFrom=D("2026-04-01")))
s.load(HR("leave", "2026-03-01"), leave)
check("F", s, "2026-04-02", team)

# G. A trusted open-world source reports a departure. A past event should persist.
s = members()
s.add(mem("h", "mia", "hr_system", "2026-02-01"))
s.load(Extract("leave", "team_wiki", D("2026-03-01")), leave)
for day in ("2026-03-01", "2026-08-28", "2026-08-29"):
    check("G", s, day, set())

print(sum(checks), "agree and", len(checks) - sum(checks), "differ out of", len(checks))

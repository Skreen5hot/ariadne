"""Checks that the drafts and the code agree: printed rules are the executed ones, and every cited test and amendment exists."""
import re, sys, pathlib
here = pathlib.Path(__file__).parent
import pra_semantic_fixtures as F
docs = {p.name: p.read_text() for p in sorted(here.glob("*-01-draft-3.md"))}
norm = lambda t: " ".join(t.split()); bad = []
code = {norm(v) for k, v in vars(F).items() if isinstance(v, str) and k.isupper()}
blocks = re.findall(r"```sparql\n#[^\n]*\n(.*?)```", docs["RPM-01-draft-3.md"], re.S)
bad += ["printed query is not executed: " + norm(b)[:80] for b in blocks if norm(b) not in code]
ids = {r[0] for r in F.RESULTS}; cited = set()
for name, t in docs.items():
    for m in re.finditer(r"\b(T\d\d)(?: to (T\d\d))?\b", t):
        a = int(m[1][1:]); b = int(m[2][1:]) if m[2] else a; cited |= {"T%02d" % i for i in range(a, b + 1)}
everything = "\n".join(docs.values())
bad += ["cited test does not exist: " + x for x in sorted(cited - ids)]
bad += ["new test not cited: " + x for x in sorted(ids - cited) if x > "T45"]
bad += ["amendment not in a register: " + x for x in sorted(set(re.findall(r"\b(?:PDM|RPM)-A\d+\b|\bPRA-C\d\b", everything))) if "| %s |" % x not in everything]
bad += ["requirement undefined: " + x for x in sorted(set(re.findall(r"\b(?:PDM|RPM)-R\d+\b", everything))) if "| %s |" % x not in everything]
print("%d printed queries, %d cited tests" % (len(blocks), len(cited))); print("\n".join(bad) or "documents and code agree"); sys.exit(bool(bad))

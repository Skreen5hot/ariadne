# CS-003: accepted 2027-01-02

Puts the revised Semantic ETL specifications in force, as the answer to the review of January 2027. Aaron approved it on 2027-01-02 at 01:59 UTC (the approval is in `change-set.jsonld`). The Validator was run again just before acceptance and gave the same results. The configuration it replaced is `accepted/2e5373580199.manifest.jsonld`.

**Request:** `450b6b21bf110b8e6afbc6ecd7fd30b9cca7badaa5ba455b9ccf908a5a85785f` (`approval-request.json`)
**Candidate Manifest:** `b8bbaf5c36ea394da4dd55d561e7e5ed06150ce6f9a2b575ab74f63a33d9befb`
**ariadne:** `a6affffce2ab0b2080e991b17d4f2dbb7aff9eb2`, branch `claude/cs-003-candidate`

## What came into force

| Text | Role |
| --- | --- |
| Pipeline architecture, draft 2 | Governing architecture: three new services, and who decides what |
| Executor specification, draft 4 | How a source contract is run. Parts of it wait for the nsc repository |
| Projection standard, draft 4 | How claims become RDF and the property graph |
| PRA-01, draft 3 | The frozen text with one added paragraph, PRA-C1 |
| PDM-01 and RPM-01, draft 3 | How relationships are declared, admitted, dated and derived |
| ERS-RS-CORE 0.3.0-draft.2 | How two nodes are found to be one thing. Its requirements stay PROPOSED |
| SHML adaptations | For this pipeline only. SHML v3.3 is unchanged |

Registered without force: the NSC revision, which the nsc repository decides about. Also registered: the reference model with its fixtures, the projection example and the Executor's acceptance cases.

## What it does not do

It builds nothing and changes no service. It does not change NSC, NSC-GEN, BIBSS, SDD or EPS. Their edits are written and wait for their own projects. The pipeline cannot be run from end to end yet, because SDD refuses contracts of version 1.1.

## Checks

- Validator: 138 PASS, 12 UNKNOWN under the exceptions already approved, 0 FAIL (`validation.txt`)
- The checks that come with the specifications: all pass (`specification-checks.txt`)
- ariadne's own tests: one failure, the same before and after, in an unrelated experiment
- Separate review: failed twice on gaps and wording, corrected, then passed. The history is in `change-set.jsonld`

**One outcome needed Aaron's word.** The Policy asks for a service test when a repository moves, and names none for ariadne, which holds documents. The approval accepts "not applicable" for that check, for CS-003 only.

To repeat the Validator run, give it clean clones at the revisions in the candidate Manifest, `../../accepted/2e5373580199.manifest.jsonld` as the base, and a clone of ariadne at `37ac917` as its base checkout.

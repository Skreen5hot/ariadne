# Semantic ETL review 1 · Scope and proposed edits

Items 2 and 3 remain open for Aaron. This is a document review of GitHub main, not a CS-002 baseline certification, service test or ratification.

## Item 3 · Revise before ratification

[Delivery plan](https://github.com/Skreen5hot/ariadne/blob/d64cce9ad192e034e1ac47d5a35e3166032c24aa/docs/00-foundation/delivery-plan.md) · [Proposed edits](https://github.com/Skreen5hot/ariadne/blob/d64cce9ad192e034e1ac47d5a35e3166032c24aa/docs/06-semantic-etl/alignment/small-edits.md)

- R10 requires an actual gap between slices, Aaron’s ratification, a date and a reason. The November 26 deadline alone does not establish a gap. R4 fixes the end date. Preserve the historical window.
- Aaron confirmed SDD Slice 1 was delivered and the project has moved well beyond it. Closed. Preserve the historical scope and dates. No rescheduling or retrospective change is needed.
- Changing only the outcome leaves an RML module and engine in scope and an RML export in week 2. R5 limits work on additional services. A future delivery proposal should reconcile scope, available tools, weekly targets and the stub rule while retaining SHACL validation, actual use and data protections.

### Suggested amendment for the next confirmed interval between slices

> Effective [ratification date], R8 permits drafting and revising specifications under docs/06-semantic-etl solely to reconcile the interfaces identified in the alignment map. Section 6’s semantic data line is active only for this specification work. This amendment authorizes no implementation, external repository changes or change to Slice 1’s historical commitments. All other rules remain in force.
>
> The specifications disagree on how services exchange and interpret data. Resolving those differences requires coordinated specification work.

## Item 2 · Recommendations on all 13 edits

| Edit | Recommendation | Acceptance evidence to request |
|---|---|---|
| NSC-GEN 1 | Revise FR-29’s blanket prohibition on attribute operations. Permit lowercase only for CSV boolean fields. Explicitly preserve trim before lowercase. | Trace padded TRUE, False and false to canonical booleans. Keep raw text. Test an invalid token against an already typed contract and leave JSON unchanged. |
| NSC-GEN 2 | Revise warning to “This ID is derived from a digest and may change between extracts. Supply a stable ID for repeat imports.” | Verify notice only on default use. Identical digest inputs repeat the ID. |
| NSC-GEN 3 | Support stable system names. Define who maintains the name across contracts. | Two extracts from one system cannot count as independent sources. |
| BIBSS 1 | Support decimal leading-zero restriction. | 007.5 and -007.5 stay strings. 0.5 and -10.5 remain numeric. Keep negative zero reporting separate. |
| BIBSS 2 | Support original input requirement within this pipeline. | Recover original bytes and distinguish recorded cleaning from type inference. |
| SDD 1 | Conditional on validator compatibility. Separate the repair from specification approval. | Read 1.0 and referenced 1.1 contracts without breaking saved work. Gate 1.2 on ratification and support. |
| SDD 2 | Conditional on checking NSC lexical forms against XSD. | Test date, dateTime and time including timezone boundaries and malformed values. |
| SDD 3 | Support Projector ownership for this pipeline. | Reconcile ADR-010 with the delivery plan and publication profile. |
| SDD 4 | Verify CCO 2.2 tag and proposed commit before adopting. | Recheck SDD mappings, SHML and PDM examples together. |
| SDD 5 | Defer retirement of PROJECTION v0.2 until acceptance. | Record replacement version and update consumers. |
| EPS 1 | Require a versioned change. | Specify permitted producers for records, identity, decisions, relations and graph. Preserve legacy rml projects. |
| EPS 2 | Clarify membership policy. EPS already allows a current list. | Adding extract B retains A. Removing A changes dependency status without deleting history. Distinguish a retained file from a current relationship. |
| EPS 3 | Define graph selection and timestamp semantics. | Map artifact paths to graph identifiers. Confirm whether createdAt represents recording time on replay. Keep it distinct from the relationship date. |

## Evidence and limits

Reviewed BIBSS §7.1.3, NSC-GEN §4 and FR-29, EPS §3 and R-P5, and consulted NSC-VAL, SDD decisions, alignment and configuration records. SDD recommendations remain provisional pending direct clause checks for R-S25 and R-S28 and ontology tag verification. The proposed examples are paper checks. No code or repository changes were made.

### GitHub file snapshots by blob SHA
- Delivery plan — 992e04db411b2f4403e63c80e6f151ced49f46dd
- Small edits — 14d577658426e6b44ffd8fa9cd463ec63b1f5f07
- BIBSS — b44fa8cb5053bb6379548d364bfd58c6da2cc4cc
- NSC-GEN — a1da7971e740a89070e226d78a21a360f9d6e89a
- EPS — 8a4d9af9092b7045d22654ac74fb6c15c0312cca
- NSC-VAL — fbe7fe028038ad58d1ae29a759f9215163e8640b
- SDD decisions — e3f008a2f70a3e0d44b451b7f51d0e973eed5e81
- Alignment map — 55eb9e64765d0e19c42faccd54c6d17a2fb4c605
- Configuration README — de93edaf02e52d86e76fdd41a662117079c20e32

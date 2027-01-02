# Semantic ETL review 1 · Scope and proposed edits

Items 2 and 3 · Review recommendation recorded. Slice 1 is closed. Keep the amendment prospective.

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

Reviewed BIBSS §7.1.3, NSC-GEN §4 and FR-29, EPS §3 and R-P5, and consulted NSC-VAL, SDD decisions, alignment and configuration records. The follow-up below supersedes the initial evidence limits. No implementation was changed.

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

## Follow-up · 2027-01-02

### Reproduced two source-typing mismatches

From sibling checkouts at the revisions in the verification report, pass these exact lines, with LF after the last line, to `node cism2nsc/cli/nsc-gen.mjs input.csv --key id --system probes --generated-at 2026-12-01T00:00:00Z`.

```csv
id,live,code,amount
A, TRUE ,007.5,12.50
B,FALSE,008.7,12.5
```

The generated 1.0 contract identified live as boolean and code as decimal, with trim as the only default and neither attribute carrying operations. N5 therefore rejects both boolean forms after trim and both padded decimals. This is a prediction from N5 applied to an observed contract. No draft 3 Executor ran. Fix FR-29 and BIBSS §7.1.3 together. BIBSS also explicitly requires caller cleaning in §7.1.2's note. Qualify that note as well as §§2.5 and 20.2 or the original-bytes instruction still conflicts.

The generated ID was `nsc:gen:3a491035f2a3349a` from the file digest. Use the warning above for ad hoc runs. A recurring pipeline must supply a stable source ID even on its first run (NSC §13.9 and Projection A16). Keep the source-system key separate. See Session 6 for what must change on each extract.

### Direct SDD checks

- [R-S25, R-S26 and R-S28](https://github.com/Skreen5hot/SemanticDataDictionary/blob/aa7b6f9639a0868b8404152174f3fe1e9cddb55e/spec/sdd-service.md#L462-L465). The same SDD CLI parse returned 0 for the generated contract and 2 with E-USAGE on [readings.contract.json](../architecture/executor-fixtures/readings.contract.json), a 1.1 contract even though its reference is local. This blocks using the supplied worked example directly with current SDD. Preserve validation of original bytes. Expand version dispatch, format constants, Inventory and saved-work schemas, target resolution and tests together. A remote target has to carry the pinned contract digest and entity. A string slot key alone cannot select it.
- R-S28 currently emits null and FL-DATATYPE-PENDING. NSC §13.8 gives XSD-compatible subsets. Support the proposed bindings. Test 2024-02-29 versus 2023-02-29, 23:59:59+14:00 versus +14:01 and a bare local datetime. Preserve representation-based temporal comparison. Align witnesses and flags. Reconcile SDD's anyURI with NSC N5 accepting any string and A7 projecting URI as text.
- Keep distinct the application release 3.0.0, SDD format 4 (R-S24's v1.0 amendment), NSC contract 1.0/1.1, validator release and ontology pin. Preserve the old engine for saved-work replay. Replay a saved reply, a draft and a committed review byte-for-byte before considering a migration. Admit new contracts only in the new path. The [CS-001 findings](../scmp/config/README.md) rule out simply replacing the vendor copy.
- Verified [v2.2](https://github.com/CommonCoreOntology/CommonCoreOntologies/tree/v2.2) resolved to `0bc7d33e1bc09fd4693366119ab4e03cb0340042`. SHA-256 of src/cco-merged/CommonCoreOntologiesMerged.ttl was `a9453382b25b40781c181d6ba44981f228abb76d90d548846713adba9baadb42`, matching SDD project/CCO-2-2-MOVE.md §1. Pin the bytes as well as the version IRI. This verifies provenance only. SDD migration remains separate.

### EPS and scope

EPS §3 already assigns rdf-generator and graph-loader responsibilities. Specify who fills each role alongside new folders. A collection input changes when source membership changes (R-E6). Keeping a prior path current alone cannot preserve that collection's freshness. Use immutable per-extract artifact dependencies for replay and a separate list of active graph/manifest pairs for new evaluations. Caller-added time and source reading time must remain distinct.

Supersede the proposed retroactive rewrite of Slice 1. Use the amendment above only at a valid R10 boundary. If the delivery plan has been superseded, record its successor before relying on that amendment. No decision about a current delivery slice follows from the completed historical one.

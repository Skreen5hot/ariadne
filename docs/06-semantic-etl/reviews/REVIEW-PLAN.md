# Semantic ETL specification review
**Decision owner** Aaron · **Baseline** CS-002 · **Target** One CS-003 approval request

Use this checklist alongside the January 1, 2027 overview. Numbers in parentheses identify its open items. [Status and results](README.md) · [Decision register](DECISION-REGISTER.md). Updated 2027-01-02. Checked items are completed review activities, including documented recommendations and paper cases. Open boxes identify missing evidence or later release actions. Actual service tests are reported separately in [Session 7](07-verification.md). No review entry ratifies a draft.

## Prepare the evidence

- [x] Read SCMP-01 and the CS-002 record. Record the six repository revisions and registered versions separately from ratification status. Pin each candidate draft and proposed edit to a revision. Use the alignment map to mark scope and document exceptions.
- [x] Locate SPW-ARCH v0.4.1 and SDD-PUB-ARCH v0.4.4. If unavailable, list affected clauses and record a recommended disposition for each unresolved dependency. Keep any unverified compatibility claims open.
- [ ] Assign a coordinator to maintain the log and a reviewer independent of the draft and fixture authors. **Partial.** Independent checks were added but blind review was not established. Repeat with expectations fixed before showing prior outputs for the release candidate.

## Review in six sessions

For each session, compare the proposal with the original text and recorded rulings. Capture exact clauses, the effect on a concrete example, and any disagreement. Revisit downstream conclusions whenever an upstream rule changes.

### 1 · Scope and small edits (2, 3)
- [x] Compare BIBSS, NSC-GEN, SDD and EPS edits individually. Trace spreadsheet literals `TRUE` and `FALSE` through inference, contract generation and reading. Include an invalid token to check that acceptance stays bounded.
- [x] Compare the proposed amendment with the October 30 freeze. Log a prospective amendment and its eligibility conditions for Aaron. Aaron confirmed Slice 1 was delivered. Preserve its historical dates.

### 2 · Relationship decisions (4–8)
- [x] Read relationship alignment and CHANGES together. Preserve decision 1. Record five separate confirmations or corrections for decisions 2–6, each mapped to PRA-01, PDM-01 or RPM-01 and its supporting ruling.
- [x] Resolve PDM-01 §5.4 using an expired claim alone, then with a current corroborating claim. Record a recommendation on whether a complete departure feed’s silent omission leaves membership current. Compare an explicit departure.
- [x] Check that PRA-C1 requires both the as-of date and identity view. Reserve approval of the frozen paragraph for CS-003.
- [x] Compare all nine SHML points with the original. Identify the four rule changes and document a before-and-after outcome for each. Leave source text unchanged.

### 3 · Source contract and Executor (1, 10)
- [x] Resolve the conflict with NSC’s December 29 answer first. Trace a row with one unreadable field and one valid field. Specify expected retention of the row, original value and valid information without inventing a type or fact.
- [x] Read Executor draft 3 against the revised contract. Specify missing fixture inputs and expected outputs for unreadable values, absence actions, policies, units and contract-supplied values. Distinguish supplied values from source observations.

### 4 · Projection (10)
- [x] Reconstruct the worked example independently. Compare Part A with Executor output and Part B with the relational view. Trace a graph edge back to RDF, source claim and record. Check separate value nodes and review A28's treatment of units. The supplied example has no unit case.
- [x] Mark any step that makes an identity decision outside entity resolution. Recheck the graph after session 5.

### 5 · Entity resolution (9)
- [x] Start with §13.1 and Appendix D, then review the full draft. Give each proposal its own log entry. Preserve D-9, D-16, D-20 and D-21 as decided and D-22 as withdrawn.
- [ ] **Partial.** The pair model and membership evaluations ran. Full renderer evidence is outstanding. Compare a single source with two sources sharing a key. Include an Agent–Person match and later evidence disproving the match. Verify one graph node while matched, separate identities after reversal and unchanged source claims throughout.

### 6 · Architecture and boundaries (10–12)
- [x] Follow one CSV value and one JSON value across all nine steps. For each handoff record producer, file, consumer, version, provenance and failure behavior. Separate once-per-source setup from per-extract processing. Assess whether each interface permits standalone, offline browser and Node.js operation. Full service parity is an implementation check.
- [x] Record corrections for stale architecture references, the publication profile’s graph ownership and the BIBSS and SHML index entries. Track the CCO 2.2 migration from SDD to SHML and recheck PDM-01 examples against the tag.
- [x] **Separate decision (11)** Record the recommendation for a separate SDD repair outside CS-003. Compare CS-001’s saved-work risk with retaining engine v3.0.0, updating the validator and supporting v1.1 contracts. Require a saved-work compatibility example in any follow-up scope.
- [ ] **Separate decision (12)** Inventory the original evaluator, fixtures, both investigations and verification report. **On hold.** Check rights and sensitive content on the unavailable originals before any public release.

## Independent check and decision log

Use one dated membership history across sessions 2–6. At each extract, record the claims retained, identity view, current relationship and graph output. Try silent omission, explicit departure and a reversed match as separate branches from the same starting state. Compare independently predicted outcomes with existing fixtures and explain every difference against a clause. Label paper walkthroughs, model results and service tests separately. Record the lack of real-extract evidence.

The [decision register](DECISION-REGISTER.md) preserves the review status, affected clauses, reason and verification case for each decision. Continue to record any disposition by the governing authority separately from the proposed resolutions.

## CS-003 readiness

- [x] Account for all 12 items and their subdecisions. List external work separately and identify dependencies that block the candidate.
- [ ] Resolve conflicts affecting meaning, custody, authority or interoperability before recommending approval.
- [ ] Freeze the candidate revisions. Run the SCMP validator and each service’s own tests, collect results and obtain separate review. Mark unavailable checks as unverified. Resolve failures and rerun affected checks after edits.
- [ ] Present Aaron with one request containing the exact changes including PRA-C1, amendment status, decision log, independent findings, test evidence and residual risks. Route NSC, NSC-GEN, BIBSS, SDD, EPS and SHML edits through their own project processes.

## Reading links from the overview

These links point to moving branches. Record the revisions used during preparation.

- [BIBSS v1.7](https://github.com/Skreen5hot/BIBS/blob/main/BIBSS-V1.7-SPEC.md)

- [NSC-GEN v0.5.1](https://github.com/Skreen5hot/cism2nsc/blob/main/docs/NSC-GEN-V0.5.1-SPEC.md)

- [NSC-VAL v0.4](https://github.com/Skreen5hot/nsc/blob/main/docs/NSC-VAL-V0.4-SPEC.md)

- [Revision drafted](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/source-contract/NSC-revision-draft-1.md)

- [SDD specifications](https://github.com/Skreen5hot/SemanticDataDictionary/tree/main/spec)

- [Executor specification, draft 3](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/architecture/executor-specification-draft-3.md)

- [Projection standard, draft 3](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/architecture/projection-standard-draft-3.md)

- [ERS-RS-CORE 0.3.0-draft.1](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/entity-resolution/ERS-RS-CORE-v0.3.0-draft.1.md)

- [PRA-01](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/PRA-01-draft-2.md)

- [PDM-01](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/PDM-01-draft-2.md)

- [RPM-01](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/RPM-01-draft-2.md)

- [pipeline architecture](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/architecture/pipeline-architecture-draft.md)

- [SCMP-01 v0.4.0](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/scmp/SCMP-01-v0.4.0.md)

- [current configuration](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/scmp/config/README.md)

- [Small edits](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/alignment/small-edits.md)

- [Proposed text](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/alignment/small-edits.md#delivery-plan-30-october)

- [The six decisions](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/CHANGES.md#the-six-decisions)

- [PDM-01, section 5.4](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/PDM-01-draft-2.md#54-corroboration)

- [Alignment map](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/alignment/specification-alignment-map.md#settled-claims-absence-and-history)

- [SHML proposal](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/SHML-proposed-changes.md)

- [ERS draft](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/entity-resolution/ERS-RS-CORE-v0.3.0-draft.1.md#131-decisions-retained-or-revised)

- [Findings on CS-001](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/scmp/config/README.md#2-the-real-change-cs-001-not-recommended-yet)

- [Ariadne's index](https://github.com/Skreen5hot/ariadne/blob/main/docs/00-foundation/spec-index.md)

- [Relationship layer alignment](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/alignment/relationship-layer-alignment.md)

- [relational changes](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/relational/CHANGES.md)

- [worked example](https://github.com/Skreen5hot/ariadne/tree/main/docs/06-semantic-etl/architecture/projector-example)

- [Alignment map](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/alignment/specification-alignment-map.md)

- [Original specifications](https://github.com/Skreen5hot/ariadne/tree/main/docs/03-specifications)

- [SDD decisions](https://github.com/Skreen5hot/SemanticDataDictionary/blob/main/project/DECISIONS.md)

- [EPS contract v0.2](https://github.com/Skreen5hot/edge-project-store/blob/main/spec/edge-project-contract.md)

- [Delivery plan](https://github.com/Skreen5hot/ariadne/blob/main/docs/00-foundation/delivery-plan.md)

- [CS-002 record](https://github.com/Skreen5hot/ariadne/blob/main/docs/06-semantic-etl/scmp/config/changes/CS-002/README.md)

- [Working directory](https://github.com/Skreen5hot/ariadne/tree/main/docs/06-semantic-etl)

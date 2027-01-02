# Decision register · Semantic ETL

This log records review judgments and the scope of each change. Aaron's existing rulings remain in force. **Block** means resolve before claiming the affected behavior conforms. **Recommend** is proposed wording or behavior, **retain** preserves an existing decision, and **defer** separates work outside this review. These entries do not amend a specification. Originating clauses and reproductions are in the linked sessions.

## [1 · Scope and small edits](01-scope-and-small-edits.md) · Items 2, 3 and 11

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| S-01 | Preserve completed SDD Slice 1. Apply any R8 exception prospectively to specification work only. | Delivery plan R1/R4/R5/R8/R10, §6, ADR-010 | Aaron confirmed delivery. Do not reopen dates or rewrite the historical outcome. | Retain delivery, recommend narrower text |
| S-02 | Trim then lowercase CSV boolean values only. | BIBSS §7.1.3, NSC-GEN FR-29, NSC D37/N5, Executor E10 | Padded TRUE, FALSE, mixed case, invalid token under an existing typed contract and native JSON boolean | Block |
| S-03 | Preserve padded decimal codes as text. Require original bytes in this pipeline. | BIBSS §§2.5, 7.1.2–3, 20.2, NSC §13.3, E2 | 007.5 and -007.5 remain text. Keep -0 reporting separate. | Recommend |
| S-04 | Warn on generated digest-based IDs. Require durable IDs and one name per origin for recurring feeds. | NSC-GEN §4, NSC §13.9, A14/A16, PDM §5.4/5.8 | Same system with two contracts counts once. Independent systems with identical bytes need distinct IDs. | Block recurring use |
| S-05 | Preserve v3.0.0 replay before expanding 1.1 admission. Gate 1.2 on units support. Do not ship CS-001. | SDD R-S24–28, R-S34–35, C-S1/C-S6/C-S7, NSC I-22, Projection A18 | Parse readings 1.1 and cross-contract targets. Replay old saved decisions. | Block interface, defer code |
| S-06 | Bind temporal kinds to XSD and resolve URI-as-text policy. | SDD R-S28–30, NSC §13.8/N5, Projection A7 | Timezone boundary and malformed URI tests | Recommend |
| S-07 | Apply tagged CCO release in SDD first. Transfer RDF responsibility to Projector. Retire old texts only on replacement. | ARCH-003, ADR-010, PROJECTION v0.2, Graph Pattern v0.3, SHML, PDM, Projection A | Pin verified. Recheck ontology, saved mappings and witnesses under new release. | Staged recommendation |
| S-08 | Version EPS stages, writers and selection. Preserve evidence separately from current graph selection. | EPS §3/R-P5/R-E6, PDM §5.8, A26/B12 | Add extract B without invalidating immutable A. Explicit deselection changes active set without deleting A. | Block integrated replay |

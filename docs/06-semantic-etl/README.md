# Semantic ETL

Working directory of the project that designs a general, realist Semantic ETL pipeline. It produces specifications. Nothing is being built here.

**What is in force is what the accepted Manifest names, by digest.** [`scmp/config/CURRENT`](scmp/config/CURRENT) says which Manifest that is. Everything else here is a draft, a proposal or a record. The original specifications stay unchanged in [`../03-specifications`](../03-specifications/) and in the repositories of each service.

| Directory | What it holds | State |
| --- | --- | --- |
| [`scmp/`](scmp/) | SCMP-01 v0.4.0, the protocol for changing specifications, and its [configuration](scmp/config/README.md) for this pipeline | In force since 2026-12-31. `scmp/config/CURRENT` names the accepted Manifest |
| [`alignment/`](alignment/) | The [alignment map](alignment/specification-alignment-map.md) of every specification involved, the [relationship layer alignment](alignment/relationship-layer-alignment.md), the [small edits](alignment/small-edits.md) other specifications need, the [completeness pass](alignment/completeness-pass.md) of what no specification decides, and CS-002 as it was proposed | The map is a working document. CS-002 was accepted on 2027-01-01: see [`scmp/config/changes/CS-002`](scmp/config/changes/CS-002/) |
| [`architecture/`](architecture/) | The [pipeline architecture](architecture/pipeline-architecture-draft-2.md) (draft 2), the [Executor specification](architecture/executor-specification-draft-4.md) and the [projection standard](architecture/projection-standard-draft-4.md) (draft 4), with their worked examples on invented data | In force since 2027-01-02 (CS-003) |
| [`source-contract/`](source-contract/) | [Revision of NSC](source-contract/NSC-revision-draft-2.md) (draft 2): what happens when a contract is run, unreadable values and units, with a small check | A proposal to the nsc repository. Governs nothing |
| [`entity-resolution/`](entity-resolution/) | [ERS-RS-CORE 0.3.0-draft.2](entity-resolution/ERS-RS-CORE-v0.3.0-draft.2.md), which merges v0.2.0 with Appendix A | In force since 2027-01-02 (CS-003). Its requirements stay PROPOSED |
| [`relational/`](relational/) | Draft 3 of PRA-01, PDM-01 and RPM-01, with [what changed](relational/CHANGES.md), a reference evaluator, its fixtures, and [adaptations of SHML](relational/SHML-proposed-changes.md) for this pipeline | In force since 2027-01-02 (CS-003) |
| [`relational-view/`](relational-view/) | [Relational view specification](relational-view/relational-view-specification-draft-1.md) (draft 1): files, declarations, decisions and codes for the service that applies PRA, PDM and RPM, with a schema and an example | Draft. Governs nothing |
| [`values-and-types/`](values-and-types/) | [Plain values and types](values-and-types/plain-values-and-types-draft-1.md) (draft 1): which value a date shows, when it is old, what a status such as *left* does, and when a type counts, with a small check | Draft. Governs nothing |
| [`intake/`](intake/) | [Intake and repeat extracts](intake/intake-and-repeat-extracts-draft-1.md) and [the Executor's result](intake/executor-result-draft-1.md) (draft 1): the run record, contracts for new files, what stops a run, the result's layout, and files for the acceptance cases | Draft. Governs nothing |
| [`dictionary/`](dictionary/) | [Dictionary revision](dictionary/SDD-revision-draft-1.md) (draft 1), with checks: contracts of version 1.1, saving for the next file, limitations and omissions, texts that mean "no value", units | Proposal to the SDD and NSC projects. Governs nothing |
| [`worked-example/`](worked-example/) | Invented source files carried to a property graph in five stages, with the expected answers and a script that compares them | Draft. Governs nothing |
| [`reviews/`](reviews/) | The review of January 2027: seven sessions and a register of 84 entries, on commit `90370cf`. Then the [completeness review](reviews/08-completeness.md) of CS-003 | Complete |
| [`reviews-response/`](reviews-response/) | [What was done about each entry](reviews-response/DISPOSITIONS.md), and about the [completeness review](reviews-response/COMPLETENESS.md) | Answered |

Earlier drafts stay beside the current ones.

## Working here

- **SCMP records are bound by SHA-256.** Never edit the protocol, Constitution, Policy, Manifest, Validator or a Change Set in place. Changes go through a new Change Set. `.gitattributes` turns off line-ending conversion for this directory, so digests hold on every platform.
- **The accepted Manifest lives in the project folder, and this directory holds a copy.** SCMP-01 §8.8 does not let a Manifest pin the repository that holds it, and ariadne is pinned. So a change goes into the project folder first and is copied here.
- **A commit here is not an approval.** Approval is a message from Aaron, as the Constitution states.
- Keep the layout of `scmp/`: the Manifest refers to its files by relative path.
- Some files say "the project folder". That is the shared folder where this work began. Its top-level files, such as the original evaluator and fixtures, are not all in this repository.

## Not included

- `sdd-candidate.bundle` from Change Set CS-001. It carries SemanticDataDictionary's own files, and CS-001 is not recommended. The Change Set records its digest.
- The Executor's trial code, which is not a deliverable.

# SCMP for Semantic ETL: approval summary and test findings

2026-12-31. SCMP-01 v0.4.0, Mode 1. **In force since 2026-12-31**, when Aaron approved H1. The file `CURRENT` names the accepted Manifest by its digest.

**Current configuration: CS-003**, accepted 2027-01-02, Manifest `b8bbaf5c36ea`. It puts the revised specifications of the pipeline in force. See [changes/CS-003](changes/CS-003/README.md).

Before it: CS-002, accepted 2027-01-01, Manifest `2e5373580199`. It registered 13 more specifications, pinned ariadne and edge-project-store, and corrected the inventory digest of SemanticDataDictionary. See [changes/CS-002](changes/CS-002/README.md).

This folder holds the authoritative Manifest. The copy in the ariadne repository is for reading. The sections below describe the first configuration (CS-000) and CS-001.

## 1. What H1 approved

Approval request (full SHA-256), file `changes/CS-000/approval-request.json`:

`50ab19e0070aa7bd6ab6a35b3eab2e8d1d555cd1c99998c9826177cd42b0a413`

Aaron approved it in the project chat on 2026-12-31 and confirmed the reading of "extended by instance need". An earlier request, `756875451f53`, was replaced and never approved.

| Item | What it says |
|---|---|
| Protocol | SCMP-01 v0.4.0, the frozen file |
| Constitution | Two objectives, one non-objective, two protected commitments (services are standalone; every service is Edge Canonical, and may be extended where an instance needs it), three constraints, who has authority, and what is reserved for Aaron. Each statement quotes Aaron, or is marked as inferred or as taken from the protocol |
| Policy | No delegation rules, so every accepted change waits for one approval. Three required checks: the Validator, the service's own tests, and a separate LLM review |
| Validator | One script, `validators/scmp-check.mjs` (134 lines, no dependencies) |
| Manifest | BIBS, nsc, cism2nsc and SemanticDataDictionary (SDD), each pinned to its commit of 2026-12-31, with nine registered artifacts |

**Exceptions included.** The Validator found eight stale dependencies, all in SDD, covered by seven exceptions:

- SDD's working copy of the NSC validator is outdated.
- SDD's code and its specification were last reviewed against the older NSC specification, and the specification names the older validator (three exceptions).
- Two old SDD engines, kept to replay old files, hold the older validator on purpose.
- SDD's test generator is an older NSC-GEN, with an older validator inside it (two exceptions).

**Inferred by Claude, and approved with the rest:**

- "Extended by instance need" is read as: a deployment may add to a service's Edge Canonical core, and the core still works without the addition.
- Aaron's messages in this project count as proof of approval. GitHub activity does not, because agents commit there under Aaron's name.

## 2. The real change: CS-001, not recommended yet

It replaces SDD's copied NSC validator (1.0.0) with NSC's release 1.2.0. The candidate is a git bundle; nothing was pushed.

| Check | Result |
|---|---|
| Validator | Passes, with every one of 120 changed files listed |
| SDD's own checks | 11 pass, after 54 test files were re-issued. Two browser checks could not run here |
| Separate review | UNKNOWN: it found effects that no test shows |

What the review found, and Claude then checked:

- **Saved work breaks.** A reply saved under SDD v3.0.0 was accepted before the change and is rejected after it (reproduced on one contract). From the code, saved drafts and committed reviews are affected too.
- **Some contracts change verdict.** A date list with a value such as `12/31/2026` was accepted and is now refused.
- **The original problem stays.** SDD refuses contracts that refer to other contracts because its own reader accepts only contract version 1.0, not because of the old validator. The earlier review in this project was wrong about the cause.

**Recommendation:** keep SDD v3.0.0's engine for replaying saved work, then update the validator, and do both with reading version 1.1 contracts. SDD's open proposal prop-010 (Q7 and Q11) already points the same way for the first two.

## 3. What the test showed about SCMP-01

It worked with files, git, Node.js and one script. No service or database was needed. The deterministic checks caught the stale copies, and the separate review stopped a change that passed every test available here.

Deficiencies seen in use. The protocol text is unchanged.

| # | Sections | What happened |
|---|---|---|
| 1 | 16.2 | An exception lapses when any digest it names changes. CS-001 needs four new exceptions, though the reasons for three barely changed |
| 2 | 8.5 | There is no way to say that a copy is frozen on purpose, so the two old replay engines need a standing exception that lapses each time NSC's validator changes |
| 3 | 8.3, 8.7 | One artifact can hold several copies of another. The format shows one copy per dependency, so the Manifest adds a `copyAt` field |
| 4 | 8.8, rule 4 | A file that an artifact loads must be in that artifact's inventory. The text does not say whether it may belong to a second registered artifact instead. This Manifest assumes that it may |
| 5 | 15.4, 16.4 | The review needs the approval request to judge disclosure, and the request needs the review's result. The review returned UNKNOWN partly for this reason |
| 6 | 7.5, 21 | In Mode 1 a delegation rule saves no approvals, because Aaron confirms every configuration anyway. The Policy therefore has none |

Limits: the Validator does not find copies that nobody declared, does not check its own digest, and does not check `interpretedBy` links, which this Manifest does not use. It rejected all five altered inputs it was tested with. The corrections made after the separate review have not had a second review.

# Decision register · Semantic ETL

This log records review judgments and the scope of each change. Aaron's existing rulings remain in force. **Block** means resolve before claiming the affected behavior conforms. **Recommend** is proposed wording or behavior, **retain** preserves an existing decision, and **defer** separates work outside this review. These entries do not amend a specification. Originating clauses and reproductions are in the linked sessions.

**Review date** 2027-01-02 UTC · **84 entries** · [Status, evidence and next work](README.md)

Read the disposition together with the affected boundary. A block on operating a future service need not block a different standalone specification. The owner of the first affected text should lead each proposed correction, with the other named consumers checking the handoff. This is a routing recommendation. No approval or exception is inferred from a reviewer's decision. Preserve the ID in later revisions and append dated evidence when closing a finding.

### Start here by consequence

| What could go wrong | Entries to read together | Recommended first action |
|---|---|---|
| A result looks current without adequate support | REL-03, 05, 06, 08–11 and PR-06 | Reconcile the time and corroboration rules with the seven scenario differences. |
| Two things become one without warranted evidence | EX-03, ERS-02, 13–19, 23–24 and PR-08 | Decide what counts as supplied, admitted and contested. Propagate withdrawals into both consumers. |
| A valid contract cannot be used or a stale mapping carries over | S-02–06, EX-07, PR-01–02, AR-01 | Separate stable source IDs, versioned contract digests and byte hashes. Preserve saved SDD work. |
| The graph hides a loss or gives a value the source did not supply | EX-01–06, PR-03–07, REL-13–20 | Give absence and provenance explicit precedence and resolve report units. |
| A green baseline is mistaken for release approval | QA-01–05, S-01, AR-04 | Reconcile configuration custody, freeze exact differences and validate the new candidate independently. |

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

## [2 · Relationships](02-relationship-rules.md) · Items 4–8

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| REL-01 | Keep old independent evidence but require at least one eligible current supporter. | PDM §5.4 R8, PRA §4.1, Projection B3 | T56, T90. Two lapsed notes give no edge. | Retain |
| REL-02 | Use the first matched source identifier by code-point order and keep the complete group. | PDM §5.5 R13, ERS §4.6, Projection B7 | T46–48, T84–85. Withdraw a match and rebuild. | Retain |
| REL-03 | Keep a replaced functional answer superseded after the successor ends unless new evidence restores it. | PDM §5.6 A19, Projection B3 | Probe A. No return to Lou on March 1. | Revise |
| REL-04 | Keep omission neutral. Allow indefinite currency only under declared trust in ending reports. | PDM §5.2 R12, ERS R74, RPM §3.6 | T12, T49–51, T87. Silent omission compared with explicit departure. | Retain |
| REL-05 | Enforce admissible grounding for derived and ending evidence. Two old assertions cannot validate a current match assembled only from incomplete untrusted sources. | RPM §3.6 R10, PDM §5.4 | Probe D. Require complete eligible current support. | Revise |
| REL-06 | Contest unresolved competing purchases in the exclusive ownership example even on equal dates. | RPM §5.3 A19, Projection B3 | Probe C. Same-day buyers should give no edge as with different days. | Revise |
| REL-07 | Include the date and identity view in each operational view. Preserve frozen status until formal disposition. | PRA-C1 §4.1, PDM R13–14, Projection B14 | T46, T61. Replay a view with and without an identity digest. | Reserve for CS-003 |
| REL-08 | Enforce the date a claim was made for corroboration separately from its effective start. | PDM §§5.1, 5.4, 5.8 R8, R15 | Probe B. A March reading cannot corroborate by February. | Revise |
| REL-09 | Merge overlapping common-origin groups or reject overlapping declarations to avoid apparent independence. | PDM §5.4 R8, Projection A16 | Probe E. A–B and B–C imply one common origin under the proposed rule. | Policy choice |
| REL-10 | Give a known future start precedence over a departure from an earlier period. | PDM §5.2 A17, RPM R9 | Probe F. March departure cannot end April start. | Revise |
| REL-11 | Preserve an accepted dated ending until corrected or retracted so ordinary lapse does not revive the membership. | PDM §5.2, RPM §§3.6, 6.1 | Probe G. Day 181 should agree with day 180. | Policy choice |
| REL-12 | Keep manifest reading time separate from source observation and define conflicting date handling. | PDM §§5.1, 5.8 R15, Projection B5 | Duplicate statement, incompatible start dates. Keep both places and flag. | Revise |
| REL-13 | Permit typed field properties within the ETL profile to preserve field identity. | SHML point 1 C-05, Graph Pattern V-3, Projection C1 | Equal identifier strings across schemes remain distinguishable. | Profile change |
| REL-14 | Preserve status codes as reported information absent an accepted quality assertion. | SHML point 2 C-03, C-02, Projection A12 | ACTIVE alone creates no quality or undated history. | Profile change |
| REL-15 | Separate refresh on any retraction from withdrawal on loss of final support. | SHML point 3 §§3.3, 4.2 C-01, RPM R8 | Retract one of two independent sufficient supports, then the other. | Revise |
| REL-16 | Identify the dictionary, contract and declarations as one versioned composite scope. | SHML point 4 §8.1 C-16, Projection B14 | Each component change must regenerate affected artifacts and tests. | Profile change |
| REL-17 | Permit RDF named graphs only with equivalent event, provenance and scope structures. | SHML point 5 §§3.2, 4.1–4.4 C-13, C-14 | Reproduce a cross-scope comparison and its evidence in both substrates. | Profile change |
| REL-18 | Distinguish the assertion act from its immutable record without assigning an unresolved class. | SHML point 6 §§4.1, 9, PDM §5.9, ERS §4.5 | A reject affects policy. A retract changes identity evidence too. | Clarify |
| REL-19 | Require a resolvable event index, complete scope identifier and conflict list. A graph name alone cannot select a reading. | SHML point 7 C-17, Projection B6, B9, B14, PDM §5.8 | Repeated graph with two manifests. Retract one event and retain the other. | Revise |
| REL-20 | Preserve distinct role bearings when a rule depends on individual supports. | SHML point 8 §6.4 C-08, RPM §5.1 | T70. End one role and keep the second. | Clarify |
| REL-21 | Keep identity decisions in ERS and use HIRI for addressing established identities. | SHML point 9 §§3.4, 12, ERS §4.6, Projection B7 | Shared key without determination cannot collapse nodes. | Clarify |
| REL-22 | Coordinate the tagged CCO move, retain the text-value prohibition and check inverse direction for the designation binding. | SHML §§7.1, 8.3, Appendix A, PDM §§3.2–3.3, RPM §3.2 | Fifteen IDs retain label and kind. Test ont00001879 query and data together. | Follow-up |

## [3 · Contract and Executor](03-source-contract-and-executor.md) · Items 1 and 10

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| EX-01 | Keep nonkey misfits. Limit the retention promise for identity and separately detected collisions. | NSC Q8 §5, D38/D42, I-9/I-24, N1–4, E10–15, A9–10 | EX01–03 and EX19. Differentiate rejection, retention and suppression. | Retain ruling, revise exceptions |
| EX-02 | Specify terminal absence actions, list holes and error precedence. | D25/D41, N8/N24, I-16, E18, A11/A23 | EX04–09. Preserve skipped positions. | Block |
| EX-03 | Prevent supplied defaults from manufacturing identity, links or source evidence. | N19–20, I-21/23, E19, A14/A27, ERS R-71 | EX16. Two blank keys receive the same fallback. No automatic match. | Block |
| EX-04 | Keep raw token, intermediate, failure position and normalized outcome distinct. Define failed-list operations and temporal ambiguity. | N4–19, D26/37, E17/E23, A8 | Compare 007, 1e3, Unicode case and 1112026 parsed MDYYYY. | Revise |
| EX-05 | Complete counts, severity, output schema and rejection evidence. Enforce the no-publication boundary. | I-10–12, N21–27/N30, E16/E21, PRJ-03 | EX10–15, EX19–20. Check all stop reasons and no RDF. | Block |
| EX-06 | Resolve units per observation. Keep unknown and absent distinct. | N31, E20, SDD R-S25, A28, B1/B6/B9 | EX17 and two rows with differing units. | Revise |
| EX-07 | Bind exact target dependencies and reference outcomes, including when an input is unavailable. | NSC I-17/20/22/23, N29, Executor steps 1–9, SDD R-S26, A5 | EX21–22. Target results must be usable under the pinned contract. | Block |
| EX-08 | Define dialect, refusal order and resource limits before expanding numeric identifiers or serializing exceptional strings. | E1–9/E22/EXE-01–05, N6/N7/N28, I-7, A8/A24 | EX23 plus exponent, nested exact numbers, surrogate escape and dialect cases | Revise |

## [4 · Projection](04-projection.md) · Item 10

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| PR-01 | Distinguish canonical contract identity from byte integrity. | NSC §6.5, SDD R-S25, E23 and inputs, A14/A18 | Example 85838e30 vs 840fb57d. Reformat contract and repeat pairing. | Block |
| PR-02 | Prove both endpoints were checked. Accept opaque field IDs and canonical compact terms. | SDD R-S8/26/27/35/37, A1–6/A19–22, C2/3 | Genuine format 4 dictionary, missing endpoint, external target and containment direction | Block |
| PR-03 | Retain preserved empty text and distinguish terminal absence, supplied, normalized and raw-only outcomes. | NSC N5/N8/N20, E11/E19, A7–11/A24/A27, C4 | R-005 absent sensor, padded TBD, +007 parser and an unrepresentable token | Revise |
| PR-04 | Prefer distinct V nodes for lists. Include position, role and record metadata. | A3/A23, Part A trace, B1/B4/B9/B11 | Equal values separated by a hole retain distinct positions. | Block list handling |
| PR-05 | Keep extract-scoped names. Compare stable logical facts across snapshots. | A13–17/A26, C1/C7/C8 | One changed note renames 51 of 59 subjects. Only vocabulary may carry declaration axioms. | Revise C7 |
| PR-06 | Compare latest eligible values by logical field, source and time. Prevent incompatible units appearing equivalent. | A28, B1–6/B12, PDM §5.6 | Future reading, equal time, 10 kg vs 10 lb, same-named unrelated fields | Block |
| PR-07 | Apply record-order spelling, not lexical minimum. Label omission counts by unit. | B6/B8, left-out.json | Variation 2 should show 12.50. Count 32 values, 12 records and 4 roles as nodes. | Correct illustration |
| PR-08 | Bind evidence to assertions and reading manifests, complete the envelope and use one identity view. | A26, B7/B9/B14, SHML C-17/18, PDM §5.8 | Re-reading identical bytes gives a second assertion. Reject stale identity digests. | Block |
| PR-09 | Keep field-specific predicates and the ontology controls. Preserve prior versions until the broader suite passes. | A2/A12/A25, C1–10, Graph Pattern P-2a/V-2, PROJECTION v0.2 | C5 passed. Need real SDD, JSON, refusal, parity and replay cases. | Retain design, qualify evidence |

## [5 · Entity resolution](05-entity-resolution.md) · Item 9

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| ERS-01 | D-1. Keep each determination conditional on its policy and snapshot so a reversal can be replayed. | ERS §§4.2, 5.7, R-24, R-27 and PDM §5.5 | Rebuild the prior view after a correction and recover its original grounds. | Recommend |
| ERS-02 | D-2. Retain certified components. Specify a uniform reason for conflict across components. A mixed HOLD and contest currently yields two reasons. | ERS §5.7, R-19, R-50, F-16 and identity view §4.6 | Test all six orderings of a positive, held and directly contested triangle. Both cross pairs should be CONTESTED with HOLD retained as a flag. | Revise |
| ERS-03 | D-3. Keep proof available without scoring. Unknown model calibration cannot safely establish identity. | ERS §§5.6, 6.1–6.3, R-46 | F-03 succeeds offline on a trusted identifier with validity overlap. Missing proof stays unresolved. | Recommend |
| ERS-04 | D-4. Require admitted exclusion grounds. Specify which checks must finish before DISTINCT can issue. | ERS §5.7, R-18, R-49 and PDM §5.5 | Negative only with an unfinished mandatory opposition check must not silently certify DISTINCT. | Revise |
| ERS-05 | D-5. Preserve cross-category evaluation before operational use. Person-only cases miss carrier and process errors. | ERS §§3.3, 9.1, 11.1 | Include F-03, F-05, F-07, F-26 and F-28 in acceptance evidence. | Recommend |
| ERS-06 | D-6. Permit shortcuts inside one view with live determination pointers. Bind both graph consumers to that view. | ERS R-02–03, §4.6, PDM §5.5, Projection B1, B7, B14 | Reject a stale or missing identity view when the operational edges depend on one. | Revise |
| ERS-07 | D-7. Retain whole-component quarantine to prevent arbitrary partial merges. | ERS §5.7, R-20–22 and PDM §5.5 | F-10 and F-29 prevent SAME. An unopposed exclusion survives F-10. | Recommend |
| ERS-08 | D-8. Keep the draft namespace illustrative. Assign an owner and stable identifiers before exchanging production files. | ERS §§4.3–4.6, 7.3, OI-6 | Validate two versions without dereferencing a remote context. | Defer permanent namespace |
| ERS-09 | D-9. Preserve the offline browser and Node.js requirement. Strengthen F-19 to compare bytes. | ERS §§1.3, 7.3, R-33, R-53, F-19 and Projection A17 | Compare all output files on identical inputs, including timestamps and budgets. | Decided · model parity passed, service untested |
| ERS-10 | D-10. Keep three peer tiers. Show which evidence is unavailable so missing history carries no weight. | ERS §§5.1–5.5, 11.0 and Projection Part A | Without physical presence or interval data, no G-04 conclusion. | Recommend |
| ERS-11 | D-11. Disable qualitative acceptance by default. Copied evidence can imitate corroboration. | ERS §5.6, R-47, R-51 and OI-9 | F-22 fails with duplicated roots. A synthetic opt-in remains separately labelled. | Defer production use |
| ERS-12 | D-12. Keep source-specific mapping outside identity inference to preserve portability. | ERS §§1.3, 7.1, R-58 and SDD field roles | F-13 permutes labels while preserving semantic contracts and coverage. | Recommend |
| ERS-13 | D-13. Require closure authorization, independent warrants and completed checks. | ERS §5.7, R-22, R-28, R-48 and R-55 | Apply HOLD on AC despite AB and BC warrants. Retract a sole grounding anchor and replay dependent pairs. | Recommend |
| ERS-14 | D-14. Distinguish absent direct assessment from absent determination. Explicit cluster membership already resolves some pairs. | ERS §§4.6, 5.7, R-17, R-73, PDM §5.5 and Projection B7 | AC must read SAME by certified closure even without a direct AC record. A truly omitted pair stays unknown. | Revise |
| ERS-15 | D-15. Bind each bounded rule and its prerequisites to a pinned version. | ERS §§3.4, 7.3, R-58 and OI-1 | F-12 changes presence to participation and disables the spatial exclusion. | Recommend |
| ERS-16 | D-16. Preserve the reversible key-only route. Clarify undated use so missing validity cannot imply overlap. | ERS G-02, R-05, R-75, A.4, A.6–7 and Projection Part A | Compare an undated reusable key, a scoped non-reused key and a withdrawn key. Rebuild both graph consumers after withdrawal. | Decided · scope needs precision |
| ERS-17 | D-17. Keep proposed thresholds illustrative until calibrated. Specify comparison precision and handling of empty audits. | ERS A.2–A.6, R-64, L-14 and OI-13 | At floor 0.985, 246 and 252 clean pairs fail, 253 pass. Zero verifiable pairs cannot qualify. | Revise |
| ERS-18 | D-18. Limit automatic contest to an admitted positive warrant in conflict. A qualified key can fall below the policy floor. | ERS §§5.6–5.7, A.6, R-24, R-68, R-75, F-30 and PDM §5.5 | With an unopposed exclusion, move the key floor above the bound. Expect CONTESTED then DISTINCT with unchanged assessment. | Revise |
| ERS-19 | D-19. Require a separate functionality declaration and incompatible values in the applicable scope. Uniqueness alone proves neither. | ERS G-03, G-07, A.4, R-67 | A changed mutable address supplies no exclusion. Distinct immutable values under an admitted functional contract can. | Recommend |
| ERS-20 | D-20. Preserve Agent–Person eligibility without retyping. Pin explicit incompatibility for other pairs where required. | ERS §3.6, R-72, F-28–29, SDD and Projection B2 | An Agent must not bridge a Person and an incompatible Organization. Keep source types unchanged. | Decided · verify broader mapping |
| ERS-21 | D-21. Retain earlier evidence on omission. Carry shared retract events separately from the claims data channel. | ERS §4.5, R-71, R-74, PDM §5.9, Projection A26 and architecture | Omission and predicate rejection preserve identity support. A sole premise retraction removes it and records the cause. | Decided · revise interface |
| ERS-22 | D-22. Keep implementation sequencing out of the specification decision. | ERS §§11.1, 13.1 | Checkpoints describe future evaluation only. | Withdrawn |
| ERS-23 | Define a claims manifest and deterministic N-Quads import. The supplied example lacks the layer declaration required by ERS. | Projection Part A outputs, A17, ERS §§1.3, 4.5, 7.2, R-71, F-32 and architecture | Register the worked projector output with a valid declaration. Reject an operational graph, unknown layer or mismatched digest. | Revise before integration |
| ERS-24 | Specify split-node precedence, cluster encoding and representative selection. A split source could otherwise label two groups. | ERS §4.6, PDM §5.5, T85, Projection B2, B7, B14 | Assign two intervals on A to separate clusters with B and C. Keep A unjoined and use distinct eligible representatives. | Revise before integration |

## [6 · Architecture and boundaries](06-architecture.md) · Items 10–12

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| AR-01 | Rebind each extract. Reuse stable meaning only after validating carry eligibility. | Architecture cadence, NSC §§6.5/13.9, SDD R-S17/25 and rerun, Executor step 2, PRJ-02 | Same name and ID with one changed amount yielded two distinct digests. Never pair blindly. | Block |
| AR-02 | Align the diagram, actual file inputs, stable errors and role ownership. Resolve the obsolete SDD identity attribution. | Architecture service descriptions, NSC §13.7, ERS §4.5, PDM §5.8, A18/B1 | Rebuild one service at a time from files. No dependency on an orchestrator or hidden state. | Revise |
| AR-03 | Preserve separate observed, recorded and effective dates. Share the chosen identity view across the rebuild. | EPS, PRA-C1, PDM §§5.1–5.9, ERS §4.6, A26/B14 | 18 model evaluations passed. Actual view file round trip remains untested. | Recommend |
| AR-04 | Consume the pipeline graph and retain provenance tiers at publication. | SPW-PUB §§2–4, SPW-ARCH §2.6, SDD-PUB-ARCH §9, Projection B | Obtain applicable missing texts or explicitly resolve supersession. Demonstrate explorer-to-source trace. | Block compatibility claim |
| AR-05 | Correct active index and draft references while retaining historical versions. | spec-index, alignment map, architecture conflict table and decisions | Check BIBSS 1.7, SHML 3.3 and Projection draft 3 against governing status. | Recommend |
| AR-06 | Keep the five original uploads out of the public repo pending individual checks. | Item 12, Ariadne documentation and source fixture provenance. No normative change. | Original files unavailable. Record rights, private-data review and version before release. | Defer publication |
| AR-07 | Preserve offline execution and independent file access with pinned caller inputs. | Architecture rules 1–11, Executor E23, Projection A17, ERS core, RPM engine | Run unchanged fixtures on both runtimes without ambient clock or network. Pin size limits. | Open implementation evidence |

## [7 · Verification](07-verification.md) · Readiness and controls

| ID | Recommendation and reason | Affected specifications and clauses | Evidence or acceptance test | Disposition |
|---|---|---|---|---|
| QA-01 | Identify the authoritative Manifest store. A repository holding the Manifest cannot also be pinned by it under §8.8. | SCMP-01 §§8.2, 8.8, 17.3 • Ariadne • CS-003 | Document a separate authoritative location if Ariadne is a mirror, or resolve the hosting conflict under the current controls before the next pin move. | Blocked for acceptance |
| QA-02 | Keep CS-002 in force and account for the complete candidate inventory. | SCMP-01 §§8.8, 12.2, 16.5 • all six repositories | The historical replay matches. Replacing the exact Ariadne checkout with the later review snapshot fails three checks. Recompute after final edits. | Revise for CS-003 |
| QA-03 | Reassess dependencies individually whenever a named digest changes. | SCMP-01 §§8.5–8.6, 16.2 • SDD, NSC, NSC-GEN, GPS, ERS, EPS | Thirteen dependency checks are UNKNOWN under twelve exceptions. Refresh each affected review and identify outstanding omitted dependencies. | Open |
| QA-04 | Specify which checks cover moved Ariadne and EPS pins. Missing commands alone cannot establish N/A. | Policy service-suite and suite-na • SCMP-01 §16.2 | Establish applicability in the base policy or record a reasoned, authorized N/A. Include draft fixtures with command, revision and actual results. | Open |
| QA-05 | Keep a separate record of all semantic passes against the final candidate, with adverse results preserved. | SCMP-01 §§15.3, 16.4–16.5, 21 • Constitution proofOfApproval | Verify intent, protected commitments, disclosure and scope on one frozen candidate. Only formal acceptance requires the specified approval record. | Blocked for acceptance |
| QA-06 | Route the E-PC reproducibility defect separately and preserve frozen files. | Ariadne E-PC annotator and ValueNet SHA256SUMS • no ETL rule change | Same failed test on both revisions. CRLF-only local reproduction passes. Establish a portable byte policy in the owning project. | Separate follow-up |

# Session 2 · What can count as a current relationship?

**Items 4–8 · Recommend revision before CS-003.** The supplied examples pass. Seven new cases expose ways the drafts could show an unsupported relationship or hide a supported one. Five concern a conflict with text or a missing boundary case. Two need explicit policy choices. No ratification or service implementation is implied.

## Evidence and method

I compared the [PRA](../../03-specifications/PRA-01-Principle-of-Relational-Accessibility.md), [PDM](../../03-specifications/PDM-01-Predicate-Declaration-Model.md) and [RPM](../../03-specifications/RPM-01-Relational-Projection-Methodology.md) originals with [PRA draft 2](../relational/PRA-01-draft-2.md), [PDM draft 2](../relational/PDM-01-draft-2.md) and [RPM draft 2](../relational/RPM-01-draft-2.md). I used [the recorded rulings](../relational/CHANGES.md), [alignment](../alignment/relationship-layer-alignment.md), [SHML 3.3](../../03-specifications/SHML-v3_3.md), [the nine proposals](../relational/SHML-proposed-changes.md), [ERS §§4.5–4.6](../entity-resolution/ERS-RS-CORE-v0.3.0-draft.1.md) and [Projection draft 3](../architecture/projection-standard-draft-3.md) to check handoffs. Inputs are from [Ariadne 90370cf](https://github.com/Skreen5hot/ariadne/tree/90370cf09bff1bab45d00a67a3bb9ea2e8da98d2/docs/06-semantic-etl).

| Rerun from the relational directory | Observed result | Scope |
|---|---|---|
| `python3 pra_semantic_fixtures.py` | 90 of 90 passed | Dated examples on the draft Python evaluator |
| `python3 check_docs.py` | 9 printed queries, 74 cited tests, no discrepancies reported | Matches query text to constants and checks references. Does not establish rule correctness. |
| `python3 check_handover.py` | 9 of 9 passed | Five traced relations. Ten assertions still yield five edges after a second extract. |
| [Additional probes](rel-probes.py) | 7 edge sets agree and 7 differ across 14 evaluations | New scenarios evaluated with the draft model and supplied declaration helpers. Expected outcomes are review judgments. |

Environment used Python 3.12.14 and rdflib 7.6.0. From the repository root run `python3 docs/06-semantic-etl/reviews/rel-probes.py`. Each scenario prints expected and observed edges and the model's assertion states. The script reports differences without modifying the evaluator. It reuses the draft model, so this is independent scenario design only. I did not rerun a separate original 45-case file, mutation campaign, second query engine, real extracts or production services. The evaluator accepts identity pairs. It does not establish conformance of the actual identity file, persisted decision history or browser and Node.js implementations.

## Where the model changes the answer

All dates below fall in 2026 unless specified. Letters refer to the probes. Proposed fixes must preserve the original claims and update only the evaluation.

| Case | Evidence and observed answer | Recommended result and affected text |
|---|---|---|
| A · Reappearing manager | HR reports Lou in January, then Kai in February with an explicit end on March 1. The model shows Lou, Kai, **Lou**. | Show no manager from March 1 absent new evidence. The replacement ended, and no one asserted a return. PDM §5.6, A19 and T77. In `evaluate` lines 242–246 replacement requires a live successor, unlike `replaced` lines 261–265. Give both paths one rule, including how an actual retraction of the successor differs from its end. |
| B · A later report supplies earlier corroboration | A January note needs independent support. A second system reports in March with a January start. February already shows membership. | Under PDM §5.4 “by that date”, count the second source from March. A known effective start can support reconstruction of the underlying period without backdating when a source spoke. Clarify this distinction against §5.1. Lines 231–241 use currency for the asserted pool without limiting reading date. |
| C · Two buyers on the same day | Two buyers acquire the same good without sellers or disposals. One day apart, both are Contested. On the same day both get ownership edges. | For the exclusive ownership example, contest both and show neither until evidence resolves them. RPM §5.3 A19 uses strict earlier/later comparisons. T75 covers resale, a different fact pattern. Add an equal-date check for different buyers and retain a separate joint-ownership policy if needed. |
| D · No complete current witness | Two complete 2020 membership statements have lapsed. One current note says Mia bears a role. A different current source supplies only the role's type and team. Neither source is accepted on record. The model emits membership. | RPM §3.6 requires Recorded for a match assembled only across these sources. No edge. Check that a current complete match exists within an eligible source or accepted pool before applying historical corroboration. Lines 238–241 allow old statements about the same relation to admit the mixed match. |
| E · Overlapping origins | With origin groups A–B and B–C the model counts A and C as independent. A and B correctly give no edge. | Policy choice. Merge overlapping common-origin groups transitively or reject overlaps at declaration validation. Recommend merging for common origins. PDM §5.4 and `origins` lines 100–102 currently leave first-group selection to list order. |
| F · Departure before a scheduled start | HR reports an April 1 start in February. A March departure terminates that future membership. | Make “before the relation began” take precedence over “on or after the source last reported” in PDM §5.2 A17. Show the April membership. The comparison to the report at line 176 currently wins first. |
| G · Departure expires | A closed-world HR membership ends on March 1 through an accepted open-world source. It remains ended on day 180, but reappears on day 181. | Policy choice. Preserve the accepted, dated occurrence until corrected or retracted. Distinguish its evidential life from that of an ongoing condition. PDM §5.2, RPM §§3.6 and 6.1. Lines 109–116 and 204 age the grounding used for endings as well as ongoing support. |

The common risk is that a later run can invent renewed support. In A and G the person or manager returns without any new source statement. The decision register separates repairs to the reference model from choices about the governing text.

## Decisions 1–6 and the remaining review items

| Decision | Review outcome | Evidence and downstream effect |
|---|---|---|
| 1 · Corroboration, already ruled | Preserve independent, uncontradicted old claims. Specify B and E before relying on the model. | T52, T56 and T90. Repeated extracts count once per source. A contradictory successor, ending, rejection or retraction disqualifies the old claim. |
| 2 · Representative | Support one edge using the first source IRI in code-point order. Keep every underlying identifier and publish the groups. | PDM §5.5 R13, ERS §4.6, Projection B7. T46–48 and T84–85. With full matches one edge survives. With a required match withdrawn only separate support may remain. Unknown does not prove distinctness. |
| 3 · Source replaces its own functional answer | Support supersession without inventing an end. Repair A. | PDM §5.6. Two objects in a single reading remain contested. Different sources cannot supersede one another. Preserve T77–79. |
| 4 · Closed-world silence | Keep the current rule only for a source explicitly trusted to report every ending for this predicate. | PDM §5.2 R12, T12, T49–51 and T87. Document the source and ending obligation. If it silently drops departures in practice, use an open-world period. |
| 5 · Derived and ending evidence | Require the predicate's admission policy. Distinguish the stricter admission of ending evidence. Resolve D and G. | RPM §3.6 R10 permits independent corroboration for derivation but restricts ending and conflict evidence to acceptance on record or local data. State this distinction in R10. T54–58, T68–71. |
| 6 · Unexplained purchase | Keep both claims, contest both buyers and publish no ownership edge. Extend to C. | RPM §5.3 A19, T72–76, Projection B3. Apply to the example's exclusive ownership semantics. |

**Item 5.** Keep the current-support minimum. Two old lapsed notes agreeing give no edge. A current note plus an uncontradicted old one from another origin can give one. Reject the old one and the support disappears. T90 covers these temporal distinctions in part. D shows why a complete current witness matters.

**Item 6.** Preserve silence as no new observation, even for a file described as complete. Retention and indefinite currency are separate choices. A complete silent feed under the closed-world declaration does leave a member current. An open-world claim instead lapses under its policy without an invented end. Keep both histories. PDM §5.9 rejection affects policy only. Retraction reaches ERS §4.5 too. Require a persisted decision replay showing both outcomes and a reversal by a new decision.

**Item 7.** Include PRA-C1 in CS-003 for formal disposition. The textual diff adds §4.1's date and identity-view requirement, updates status and records the change. The frozen exposure tests remain intact. A replay needs the actual set of inputs too. Pin the graph readings, decisions and declarations alongside the date and the identity digest or explicit absence.

## Item 8 · Check all nine SHML points

| Point | Disposition and verification |
|---|---|
| 1 · C-05, §7.3 | Support a declared source-field property within the ETL profile. Preserve the field and datatype when two identifier schemes share a literal. SHML C-05 explicitly scopes its requirement to Logic Layer projections. Keep Middle Layer claim storage separate and retain C-04. Check Graph Pattern Standard V-3, Projection C1 and ERS §4.5. |
| 2 · C-03, §5.3 | Support retaining the code as information. “ACTIVE” alone does not establish a quality inhering in an organization. For the explicit quality pattern keep C-02's ban on undated history nodes. |
| 3 · C-01, §§3.3 and 4.2 | Amend both clauses. Retraction of one supporter requires refresh or a stale marker even if a second supporter keeps the edge. Loss of the last eligible supporter withdraws the operational edge. Preserve the provenance index and both events. |
| 4 · C-16, §8.1 | Support a composite scope only with one reproducible identifier covering the accepted dictionary, contract and predicate declarations. Require derivation of the context, query, transform and tests from that combination. Change one component and verify the identifier and dependent outputs change. |
| 5 · §3.2 | Treat adding RDF named graphs as a conformance change. §4.1 allows label variations, while §3.2 specifies an LPG. Require equivalent event structure, provenance index, flat scope registry and explicit cross-scope comparison under §§4.1–4.4. |
| 6 · §§4.1 and 9 | Support separating an assertion act from its information record. A PDM record may describe an act. Do not infer a particular unresolved parent class. Require immutable links to corrections. |
| 7 · C-17, §8.5 | Revise as a rule change. Caller-supplied materialization time is compatible. A graph-only list does not identify the events. See the envelope comparison below. |
| 8 · §6.4 | Support one bearing per source reference when bearing identity matters. Preserve C-08 framework scope and explicit cross-framework alignment. End one role and retain the second membership support as in T70. |
| 9 · §§3.4 and 12 | Support ERS as sole match authority inside this pipeline. A HIRI key can address an established identity. It cannot independently collapse unresolved nodes. Replay both match and withdrawal against Projection B7. |

### Envelope and intake concerns

SHML §8.5 requires the producing scope declaration identifier, Assertion Event identifiers, bounded and excluded scopes, generation time and a conflict list even if empty. Projection B14 names graphs and source/extract pairs. [The example](../architecture/projector-example/) uses a version string for `_contract` and lacks an envelope-level `_conflicts`. B6 handles item conflicts separately. A graph may recur with a second reading manifest under PDM §5.8. Its graph identifier alone cannot select the reading or event. Require an event list or a pinned, resolvable index of event identifiers, reading manifests and scope keys. Preserve federated CIDs where required. Test a repeated graph and a single retraction, once with and once without a field conflict.

PDM §5.1 allows a source-supplied observation time while §5.8 and R15 require the manifest reading date. Use the latter for intake, with a separate field for the source's own observation. Define the outcome when two trace locations supporting one statement give different start or end values. Preserve both places, report the disagreement and withhold the disputed temporal inference until resolved. Include a same-day pair of readings. PDM truncates to dates while Projection B5 compares full reading times.

## Tagged CCO check

I parsed the [SDD 2.0 copy](https://github.com/Skreen5hot/SemanticDataDictionary/blob/aa7b6f9639a0868b8404152174f3fe1e9cddb55e/vendor/cco-upstream/CommonCoreOntologiesMerged.ttl) and tagged 2.2 merged Turtle at `0bc7d33e1bc09fd4693366119ab4e03cb0340042`. Both file digests match [SDD's pin table](https://github.com/Skreen5hot/SemanticDataDictionary/blob/aa7b6f9639a0868b8404152174f3fe1e9cddb55e/project/CCO-2-2-MOVE.md). The 13 explicit CCO numeric IDs across the three drafts and SHML plus `describes` and `designated by` all retain their labels and OWL kinds. This comparison does not establish semantic equivalence.

- PDM §3.2 correctly calls `is about` primitive. `designates` additionally narrows the domain to Designative Information Content Entity. Preserve that constraint alongside contextual uniqueness.
- PDM §3.3 correctly gives prohibits, permits and requires the Process Regulation domain, process range and `prescribes` parent. A process kind or specification as object requires a separate predicate. Keep this choice open until a consumer needs it.
- PDM §4.3's inverse circularity for supervises is visible in the definitions. The judgments about cause, interest and affiliation are modeling assessments. For affiliation, require a negative example within the Agent domain and clarify what evidence rules out a social or business relationship.
- RPM §3.2's `describes condition` definition requires prescription and causal relevance. A partial match remains a candidate. `uses` supports a process in §4.1 but participation alone cannot establish the goal-directed use.
- SHML's `ont00001761` remains an annotation property. `ont00001765` has an Information Bearing Entity domain and is deprecated in 2.2. `ont00001879` is the inverse of `designates` with a Designative Information Content Entity range. Coordinate any change to the IAO binding across §7.1, §8.3 and Appendix A and test both the query and data. No inference of automatic equivalence is warranted.

## Exit conditions

Reconcile A–G and the envelope and intake clauses, add durable regression cases, then rerun the existing checks and compare accepted/current edges and retained evidence. Keep the open inventory in PDM §7 and RPM §7 visible, particularly undeclared predicates, real-instance tests, ISO temporal validation and the purchase participant binding. The paired tests and the reference checks support a recommendation to revise. They do not certify CS-003.

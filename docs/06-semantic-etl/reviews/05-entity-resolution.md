# Session 5 · Entity resolution

**Item 9 · Recommend revision before CS-003.** The draft protects source history and permits a reversible match. Two conforming readers could still reach different conclusions about a key below its policy floor or an identifier of unknown validity. A producer following the projection standard also lacks a specified route into the ERS register operation.

[Decision register](DECISION-REGISTER.md) entries ERS-01 through ERS-22 follow the numbering of §13.1. ERS-23 and ERS-24 cover the two file interfaces. D-9, D-16, D-20 and D-21 preserve existing rulings, with D-20 binding for Agent–Person. D-22 stays withdrawn. Recommendations on the remaining 17 proposals carry no ratification.

## Evidence reviewed

| Artifact | Revision or role |
|---|---|
| [ERS 0.3.0-draft.1](../entity-resolution/ERS-RS-CORE-v0.3.0-draft.1.md) | Git blob `2f928e18edc8187dc2e9ca2b498bb8e996aec5a0` |
| [ERS 0.2.0](../../03-specifications/ERS-RS-CORE_v0.2.0.md) and [0.1.0-draft.2](../../03-specifications/ERS-RS-CORE_v0.1.0-draft.2.md) | Predecessor and source of Appendix A. Blobs `069cac23a2c3f27025ad91f6e7feeecda84a7a53` and `e25c78d0559dcc3f07364482b4f821b780dfdc40` |
| [Model](../entity-resolution/check.mjs) | Git blob `165dec1ba41fef6c68ab176b14454fd73428e1b4` |
| [Projection draft 3](../architecture/projection-standard-draft-3.md), [example manifest](../architecture/projector-example/manifest.json), [PDM draft 2](../relational/PDM-01-draft-2.md), [architecture](../architecture/pipeline-architecture-draft.md) | Producers and consumers, including PDM §§5.5 and 5.9 and Projection A14–A17, A26, B1–B2, B7 and B14 |

The predecessor comparison found all 59 requirement numbers, 15 decision numbers, 12 open items and 27 fixture numbers from 0.2.0 retained. The draft has 76, 22, 14 and 32 respectively. Cite a version with every older requirement. For example, the earlier Appendix A’s R-37 allowed measured functionality. Its successor R-67 requires a declaration. The current R-37 concerns circular evidence. The earlier R-36 type equality test became R-66’s compatibility test. Appendix D correctly calls out both changes.

## Findings that can change a result

### 1. The Projector output needs an explicit route to ERS · ERS-21, ERS-23

Projection A17 produces named graphs in `graph.nq`. The worked manifest provides `graph` and `vocabulary` but no explicit layer. ERS §4.5 requires a layer declaration in every manifest. ERS §§1.3 and 7.2 expect a local JSON-LD snapshot at registration. Neither side defines a complete mapping between the two representations. The mismatch affects even valid input.

Specify which file identifies the claims graph and binds it to the manifest, trace, vocabulary and permitted mapping. Define deterministic import into the normalized snapshot, including reference IDs for repeated observations and conditions for reading field roles. Use only accepted designators. An as-written “TBD” yields no key evidence. Reject operational edges and prior identity views with named stable errors. Preserve graph and source provenance through normalization.

Restrict R-71’s claims-only requirement to the observed evidence channel. ERS also consumes a policy, configuration, adjudications and a shared PDM §5.9 retraction. Pin those separately. Give each retract decision a target that both services can resolve even for a field-level designator. A predicate rejection affects only that predicate. An operational result must never feed back as evidence.

### 2. Key qualification, admission and contest are separate decisions · ERS-16–19

**Validity.** G-02 requires overlapping validity. A.6 lets policy admit an undated scheme. ERS §4.5 says this pipeline supplies no assignment intervals. A pair observed on the same day can still refer to different holders of a reused badge. Keep R-05 mandatory for reusable keys. Define a narrow undated route with explicit policy, declared non-reuse and scope, or return insufficient evidence. State how to handle a single missing endpoint. Reading time alone cannot establish assignment.

**Opposition.** A.6(3) treats an agreement below the key floor as descriptive only. A.6(4) and R-68 require contest on any qualified agreement with opposition. Section 5.7 instead requires a positive warrant for that contest absent conflicting adjudications. Use a single assessment, change only the floor, and base contest on admitted grounds. This preserves R-24 and F-24.

| Conditions with no additional grounds or hold | Recommended determination under §5.7 |
|---|---|
| Admitted matching key, complete checks | SAME |
| Admitted matching key plus admitted immutable-value exclusion | UNRESOLVED / CONTESTED |
| Same agreement below the floor plus that exclusion | DISTINCT |
| Same agreement below the floor plus material opposition alone | UNRESOLVED / INSUFFICIENT |
| Agreement withdrawn with no other evidence and pair still assessed | UNRESOLVED / INSUFFICIENT |

Retain the proof candidate and supporting declaration in the assessment. Store the floor comparison in the determination. Limit the automatic-contest language to an admitted warrant. F-30 already specifies an admitted key.

**Arithmetic.** Independent evaluation with the model’s two-sided Wilson constant 1.96 gives 0.9851812708 for 486 confirmations and two contradictions in A.10. Exclude the 12 unverifiable pairs. At 0.985 the key clears the floor. For a clean sample the bound reduces to `n / (n + 1.96²)`. The 246-pair example rounds to 0.985 but yields 0.9846238577. At this floor, 252 still fail and 253 pass. Pin the constant and calculation order and compare before display rounding. Reword L-14 accordingly.

The model returns `NaN` for `lower(0,0)`. For an entirely unverifiable audit, specify an unavailable bound and PROVISIONAL status when Q-1 through Q-6 pass. Define empty columns, empty intersections, the shared value space used by Q-5 and a zero requalification denominator. Keep targeted follow-up adjudications separate from the seeded sample when reporting population precision. A.7 otherwise changes the sample design. Do not claim calibrated population accuracy from this example.

### 3. Cluster consistency and explanations · ERS-02, ERS-04, ERS-13

The model suppresses unsafe merges in F-10, F-15, F-16 and F-29. One extension of F-16 exposes a reason mismatch. Let AB have an admitted positive warrant. AC has both a positive and a negative warrant. BC is held. All checks complete. AB remains SAME. Section 5.7 labels the whole component pair contested when a hold is not its sole conflict. The model returns CONTESTED for AC and HELD for BC. Both remain unresolved. Compute the primary reason at component-pair scope and retain the individual hold as a flag.

A second probe with only a negative ground and `complete=false` returns DISTINCT. Section 5.7 step 4 permits an unopposed negative, while R-49 bars acceptance under incomplete required computation. State whether the missing work is required for exclusion. Withhold a negative determination when an unchecked obligation could reveal a contest or a hold. Distinguish missing facts from skipped checks.

### 4. One identity view must govern both consumers · ERS-06, ERS-14, ERS-24

Read cluster membership and cluster-level DISTINCT first. An absent direct pair row does not imply an unevaluated pair when a certificate establishes closure. For AB and BC with certified closure, AC must join even without direct assessment. For two otherwise unmentioned singletons, preserve uncertainty. PDM may contest a functional relation with identity undetermined without concluding its two objects are distinct.

Specify a canonical serialization for sorted reference identifiers before computing a cluster key. A sorted sequence alone does not define bytes. Keep this key separate from the representative node. When a split node A belongs by interval to groups with B and C, exclude A before choosing representatives. Otherwise the lexically first A could label both. Follow PDM T85 for whole-node joins. Define the treatment of provisional references in B2 alongside independently warranted B7 matches. A provisional identifier alone cannot justify joining across extracts.

Bind the operational output to its identity digest and have B1 reject a different or missing required view before emitting B7 nodes. B14 should report the digest actually used. Replacing a view must invalidate stale consumers while preserving prior products.

## Independent checks and limits

Ran `node docs/06-semantic-etl/entity-resolution/check.mjs` in Node.js 24.22.3. The supplied model completed 287,496 three-reference cases and 60,000 seeded four-to-six-reference cases, with 206,918 SAME and 69,254 DISTINCT directed results in the latter set. It exercised flags for F-10, F-15, F-16, F-29 and F-30. Its property loop checks symmetry, transitivity, substitution and, for the random run, permutations. It lacks a separate assertion validating the P-2 output vocabulary and does not test complete certificates, ingestion, history or browser parity.

I compared the model with an independent three-reference decision table. Enumerate all 512 assignments to AB, AC and BC from eight alternatives per pair. Use neutral, positive, negative, held, positive with negative, opposition alone, inadmissible and undetermined. Set checks complete and authorize closure.

- Two or three positive-only edges merge the triangle only when every remaining pair is neutral. Otherwise quarantine and keep each unopposed explicit exclusion.
- One positive-only edge merges that pair. A crossing negative projects to both cross pairs only when the other signal is neutral, negative or opposition alone.
- Without a positive-only edge, only bare negatives establish distinctness. Other comparisons remain unresolved.

All 512 assignments agreed on the primary states. All six permutations of the mixed triangle in finding 3 differed on the expected uniform primary reason. These probe inputs reproduce the two most consequential checks from the model directory.

```js
import { states, lower } from './check.mjs'
const defaults = { adm: 'ok', complete: true, closure: true }
const pairs = [{pos:true}, {pos:true,neg:true}, {hold:true}]
const {st} = states(3, (i,j) => ({...defaults, ...pairs[i === 0 ? j - 1 : 2]}))
console.log(st(0,1), st(0,2), st(1,2))
console.log(lower(246,0), lower(252,0), lower(253,0), lower(0,0))
```

## End-to-end acceptance case still required

Use two independent systems with distinct nodes, an Agent and a Person, an admitted key, and the same membership object. Accept both claims only with corroboration. Expect one certified identity group, one operational edge and one displayed subject with two evidence paths. Preserve both original types in RDF. Repeat from the baseline for each change.

| Change | Expected consequence |
|---|---|
| One complete extract silently omits the person | Retain identity evidence. The relationship still has to satisfy its own current-support policy. |
| One system copies the other | Matching can survive. The two reports cannot independently corroborate membership. |
| An accepted retraction withdraws the sole shared key premise | Recompute, remove the unsupported join, re-evaluate corroboration and display both nodes separately. Preserve the earlier determination and identify the cause. |
| A second independent proof survives that retraction | Recompute against the remaining proof. Do not blindly split a still-supported match. |
| A trusted immutable-value exclusion conflicts with an admitted key | Contest the match, suppress dependent joins, preserve both evidence paths and re-evaluate the edge. |

These are predicted outcomes. No ERS service or real extract was run. The supplemental browser check below covers only the model. Section 11.0 also limits which tiers current claims can exercise.

## Open items to carry forward

| §13.2 items | Evidence needed |
|---|---|
| OI-1, OI-6, OI-11, OI-12 | Pin the ontology, admission policy, canonical encoding, budgets and interface. Compare offline output bytes on both runtimes. |
| OI-7, OI-8, OI-9 | Specify uncertain intervals, grounded paths and noncircular ancestry. Leave qualitative acceptance disabled pending purpose-specific evidence. |
| OI-2, OI-5, OI-13 | Define sparse-cell treatment, blinded labels and stratified audit coverage. Calibrate thresholds before operational use. |
| OI-3, OI-4, OI-14 | Prevent hints becoming determinations. Specify identifier protection, custody, access, disclosure of embedded source identifiers and retention. |
| OI-10 | Extend the partial state checks to reason priority, dependency retraction, budget exhaustion, replayable certificates and P-5 through P-8. |

## Supplemental cross-runtime check · ERS-09

[identity-parity.mjs](identity-parity.mjs) ran the unmodified pair model on Node v24.22.3 and Chromium Headless Shell 151.0.7922.34 with Playwright 1.62.1. Use a clean copy with that package and browser installed and run `node identity-parity.mjs` from the reviews folder. The harness loads the local model as an offline module. No browser request was observed.

The combined synthetic report, six mixed-triangle outcomes, three clean audit bounds and empty-sample check had identical JSON bytes across runtimes. SHA-256 was `56dee6c6acebd4ded98d4d3fbb596b6608654484d7c1efba8b156948d24114b9`. Both produced the HELD/CONTESTED issue in all six orderings. This reproduces a shared behavior. It does not establish service-level F-19 compliance. [Session 6](06-architecture.md) separately checks the effect of pair decisions on dated membership.

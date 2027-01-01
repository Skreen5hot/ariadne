# ERS-RS-CORE: Entity Resolution Service for Realist BFO/CCO Knowledge Graphs

Dec 5, 2026 · @Aaron Damiano

## 0. Document control

| Field | Value |
| --- | --- |
| Document ID | ERS-RS-CORE |
| Version | 0.1.0-draft.2 (adds Appendix A, 2026-12-15) |
| Status | DRAFT. Nothing in this document is ratified. |
| Origin | Drafted by Claude at Aaron's request, 2026-12-05 |
| Ratifier | Aaron |
| Inputs | The January OERS draft; the four-source review of 2026-12 and the critique of it |
| Pins | BFO 2020. CCO release unpinned (OI-1). |

**Identifier conventions.** Requirements are `ERS-R-nn`, decisions for ratification `D-n`, open items `OI-n`, competency questions `CQ-n`, checkpoints `CP-n`, formal properties `P-n`.

**Requirement eligibility.** Each requirement moves PROPOSED → RATIFIED → FIXTURED → VERIFIED. A requirement is eligible for implementation only when it is RATIFIED and its falsifying fixture exists. Every requirement in this draft is PROPOSED.

**Normative language.** SHALL and SHALL NOT mark requirements. Everything else is explanation.

## 1. Purpose, scope and non-goals

**Purpose.** The Entity Resolution Service (ERS) decides, for a stated purpose and under a stated policy, whether two or more references in a BFO/CCO knowledge graph designate the same particular. It records each decision as a revisable information artifact together with the evidence that supports it.

The service resolves referents, not records. Its question is whether references co-refer, not whether descriptions look alike.

**In scope**

- Deduplication within one graph and resolution across several graphs.
- References to instances of Person, Organization, Material Artifact, Information Content Entity (as referent) and Process. Section 3.4 gives an identity profile for each. Version 1 implements Person only; the others are specified at profile level (D-5).
- Evidence assessment, determinations, retraction, explanation and policy-specific views.

**Non-goals**

- ERS does not merge nodes, rewrite source graphs, or assert `owl:sameAs` in any graph it does not own.
- ERS does not decide which attribute values are true. Attribute reconciliation and survivorship consume ERS output; they are not part of it.
- ERS does not determine relations other than co-reference. Parthood, succession (merger, split, reorganisation), membership and account-to-holder association may be emitted as hints, never as determinations.
- ERS does not classify. It takes asserted types as input and returns type conflicts as inadmissible rather than resolving them.
- ERS is not a master data platform and does not require distributed execution.

## 2. Terms and non-implications

| Term | Meaning in this specification | Does not imply |
| --- | --- | --- |
| Particular | An individual in reality (a person, an organization, a process) that references are about | That any graph contains it. Graphs contain terms for it. |
| Reference | A designator occurring in a named source context over a validity interval: the triple ⟨designator, context, interval⟩. The unit ERS resolves. | That it designates anything, that it designates one particular for all time, or that its asserted type is right |
| Co-reference | Two references designate the numerically same particular | That the descriptions are similar, or that the references themselves are one (they remain two) |
| Identity hypothesis | The proposition that a set of references co-refer | That anyone has accepted it. Its origin carries no weight. |
| Evidence item | A recorded comparison outcome, constraint or adjudication bearing on a hypothesis, with its sources and weight | That the underlying source assertions are true |
| Assessment | The policy-independent strength of evidence for a hypothesis: a prior, an evidence weight and their bounds | A decision |
| Determination | A policy's recorded acceptance, rejection or deferral of a hypothesis for a purpose | A fact about reality, correctness, permanence, or validity under another policy |
| SAME | The policy accepts co-reference | That attributes agree or are true, or that nodes may be merged |
| DISTINCT | The policy accepts non-co-reference on positive grounds | That the particulars are unrelated. They may be part and whole, predecessor and successor, or holder and account. |
| UNRESOLVED | No determination is warranted | Distinctness, or that a comparison took place (see reason codes) |
| Identifier scheme | A declared designator system with scope, referent type, cardinality, reuse rule and error rate | That the issuing authority is infallible |
| Entity profile | A derived, consumer-specific description assembled from co-referring references | The particular itself, or an independent source of evidence |
| Policy | A versioned directive that sets thresholds and admissible grounds for a purpose | Ontological truth. Thresholds are not identity criteria. |

### 2.1 Facets

Each record is characterised on independent facets. No value on one facet may be inferred from a value on another.

| Record | Facet | Values |
| --- | --- | --- |
| Hypothesis | Admissibility | admissible, inadmissible |
| Hypothesis | Origin | rule, statistical, semantic, ai-suggested, human |
| Determination | State | SAME, DISTINCT, UNRESOLVED |
| Determination | Reason (UNRESOLVED only) | NOT\_EVALUATED, INSUFFICIENT, CONTESTED |
| Determination | Basis | automatic, adjudicated, derived-by-closure |
| Determination | Policy | exactly one policy version |
| Determination | Time | transaction time; superseded-by |

## 3. Ontological commitments

### 3.1 Realist stance

- **C-1. Graphs are models.** Particulars exist independently of any graph. A graph's IRIs are terms that purport to designate particulars. ERS reasons about whether terms co-designate and never treats a term as the thing.
- **C-2. Identity is not graded; warrant is.** Each particular is identical to itself and to nothing else. That relation has no degrees, no purposes and no dates. What comes in degrees, varies by purpose and can be revised is the warrant for holding that two references co-refer. Every ERS output is a statement about warrant.
- **C-3. Designation is time-indexed and can fail.** A designator can be reassigned, shared, or empty.
- **C-4. Type precedes identity.** Whether two references can co-refer depends on what kind of thing each purports to designate. "Same what?" is answered before "same?".
- **C-5. Co-reference is one relation among several.** Descriptions also overlap because of succession, parthood, bearing and holding. None of these is identity.

### 3.2 Grounding in BFO/CCO

ERS records are information artifacts about references. The mapping below is proposed, and labels are to be confirmed against the pinned CCO release (OI-1).

| ERS class | Proposed parent (CCO label) | Note |
| --- | --- | --- |
| Reference | Designative Information Content Entity | Designates the purported particular; occurs in a source graph |
| Identifier scheme declaration | Directive Information Content Entity | Specifies how identifiers of a kind are issued and what they designate |
| Identity hypothesis | Descriptive Information Content Entity | Is about its member references |
| Evidence item | Descriptive Information Content Entity | Output of a comparison or adjudication act; is about a hypothesis |
| Assessment | Measurement Information Content Entity | An estimate with bounds; cites a model version |
| Resolution policy | Directive Information Content Entity | Prescribes resolution acts |
| Resolution act | Act (planned) | Has evidence as input and a determination as output; its agent is the service or an adjudicator |
| Determination | Descriptive Information Content Entity | Is about a hypothesis; cites exactly one policy version |
| Entity profile | Descriptive Information Content Entity | Derived; never evidence |

### 3.3 The co-reference shortcut

The full form of a determination is a node with its resolution act, policy and evidence. A graph that could only be queried in that form would be unusable, so ERS also derives a direct edge, `ers:coRefersWith`, between references in each policy's view graph. The edge is a shortcut for the determination, is first-class (it carries a pointer to the determination it abbreviates), and is never authored by hand. Deleting a view graph loses nothing.

### 3.4 Identity profiles by BFO category

| Category and examples | What individuates | Change over time | Positive grounds for distinctness | Version 1 |
| --- | --- | --- | --- | --- |
| Independent continuant: Person | The person. No recorded attribute is essential. | Name, role, department, location and employer may all change. Disagreement across non-overlapping intervals is not contradiction. | Conflicting values of a functional identifier in overlapping intervals; presence in incompatible places at one time | Implemented |
| Object aggregate: Organization | The organization, through changes of members and name | Members, name and address change. Merger, split and re-registration are succession, not identity. | Simultaneous distinct registrations in one functional scheme | Profile only |
| Material artifact: device, server | The physical object | Location, configuration and owner change; parts may be replaced | Distinct serials in one functional scheme; simultaneous distinct locations | Profile only |
| Generically dependent continuant: document, specification | The content, which many carriers may concretize | A revision is a different entity related by derivation, unless the policy's criterion is the work rather than the version | Differing content under the policy's criterion | Profile only |
| Occurrent: meeting, deployment, transaction | Participants, temporal region and spatial region | None. Occurrents do not change, so disagreement on time or participants is contradiction, or a sign of different temporal parts. | Non-overlapping temporal regions; disjoint participants | Profile only |
| Specifically dependent continuant: role, quality | Its bearer | Not applicable | Different bearers | Out of scope; resolve the bearer |

### 3.5 Persons, accounts and other near neighbours

A user account, an email address and an employment are particulars distinct from the person they relate to. A hypothesis between a Person reference and an Account reference is inadmissible because the types are disjoint. Two accounts held by one person remain two accounts: the determination is SAME between the two holder references, and each account keeps its own holding relation.

Service, shared and bot accounts do not designate a single holder. They are to be typed as such before resolution, or they will be resolved as if they were people.

## 4. Information model

### 4.1 Graph layout

| Named graph | Owner | Contents | ERS writes |
| --- | --- | --- | --- |
| Source graphs | Source systems | Asserted instance data | Never |
| Reference graph | ERS | References with asserted type, each pointing at a source node | Yes |
| Evidence graph | ERS | Hypotheses, evidence items, assessments | Append-only |
| Determination graph, one per policy version | ERS | Determinations and resolution acts | Append-only |
| View graph, one per policy version | ERS | Derived `ers:coRefersWith` edges and cluster identifiers | Regenerated |

A consumer may materialize `owl:sameAs` from a view graph into a graph of its own. ERS does not.

### 4.2 Records

| Record | Required properties |
| --- | --- |
| Reference | source node, source graph, validity interval, asserted type |
| Hypothesis | member references (two or more), origin, admissibility |
| Evidence item | hypothesis, kind (comparison, identifier, constraint, adjudication), dependence group, outcome, weight with bounds, cited source assertions, model version |
| Assessment | hypothesis, prior, evidence weight, bounds, prior regime, model version |
| Determination | hypothesis, policy version, state, reason, basis, supporting evidence or determinations, transaction time, superseded-by |

### 4.3 Example determination (JSON-LD)

The namespace is a placeholder.

```json
{
  "@context": {
    "ers": "https://example.org/ns/ers/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@id": "ers:det/000417",
  "@type": "ers:Determination",
  "ers:about": { "@id": "ers:hyp/00093" },
  "ers:members": [
    { "@id": "ers:ref/jira-rsmith" },
    { "@id": "ers:ref/hr-104233" }
  ],
  "ers:state": "SAME",
  "ers:basis": "automatic",
  "ers:policy": { "@id": "ers:policy/search-dedup/1.2.0" },
  "ers:assessment": {
    "ers:prior": -11.1,
    "ers:weight": 19.6,
    "ers:weightBounds": [16.9, 22.0],
    "ers:model": "fs-person/0.3.0"
  },
  "ers:supportedBy": [
    { "@id": "ers:ev/5501" },
    { "@id": "ers:ev/5502" },
    { "@id": "ers:ev/5507" }
  ],
  "ers:txTime": {
    "@value": "2026-12-05T23:40:00-05:00",
    "@type": "xsd:dateTime"
  }
}
```

In the view graph for `search-dedup/1.2.0` this determination yields one derived edge, `ers:ref/jira-rsmith ers:coRefersWith ers:ref/hr-104233`, annotated with `ers:derivedFrom ers:det/000417`.

## 5. Formal semantics of determinations

### 5.1 Inputs

- R is the set of references in scope. Only admissible pairs (section 3, C-4) are considered.
- An evaluated pair {a, b} has a prior π, an evidence weight W with bounds \[W⁻, W⁺\], and a conservative posterior ℓ⁻ = π + W⁻. All are log-odds in bits and carry no policy.
- A policy version p supplies an acceptance threshold τ(p), a contradiction threshold κ(p) > 0, the set G(p) of distinctness grounds it admits, and its adjudication rules.
- An adjudication in force under p names one pair and one outcome: SAME, DISTINCT or HOLD.

### 5.2 Base sets

- **Accept edges.** E(p) contains every pair with ℓ⁻ ≥ τ(p) that has no adjudication, plus every pair adjudicated SAME.
- **Base distinct pairs.** X(p) contains every pair for which a ground in G(p) holds, plus every pair adjudicated DISTINCT.

An adjudication of DISTINCT or HOLD removes the pair's automatic accept edge. Adjudication does not remove a ground; a ground is removed only by retracting the evidence item that carries it.

### 5.3 Coherence

Let K be a connected component of the graph (R, E(p)). K is **coherent** when both hold:

1. No pair inside K is in X(p).
2. No evaluated pair inside K has W⁺ ≤ −κ(p), unless that pair is adjudicated SAME.

Condition 2 tests for evidence against co-reference, not for lack of evidence. A pair inside K that was never compared, or whose evidence is weak, does not block the component. This is what lets a strong chain carry a pair that has little direct evidence, while stopping a chain that runs through a contradiction.

### 5.4 State function

Write ⟦a⟧ for a's component if that component is coherent, and {a} otherwise.

- **SAME(a, b)** when a ≠ b and both lie in one coherent component.
- **DISTINCT(a, b)** when some a′ in ⟦a⟧ and b′ in ⟦b⟧ form a pair that is in X(p) and not in E(p). A pair in both sets has grounds each way and is CONTESTED.
- **UNRESOLVED(a, b)** otherwise, with reason CONTESTED when both lie in one incoherent component, INSUFFICIENT when the pair was evaluated, and NOT\_EVALUATED when it was not.

An incoherent component is quarantined as a whole: no pair inside it is SAME until adjudication or retraction makes it coherent or splits it.

### 5.5 Properties

- **P-1.** SAME is symmetric and transitive within a policy.
- **P-2.** No pair is both SAME and DISTINCT.
- **P-3.** DISTINCT is closed under SAME: if SAME(a, a′) and DISTINCT(a′, b), then DISTINCT(a, b).
- **P-4.** States are a function of references, evidence, adjudications and policy alone. Arrival order has no effect.
- **P-5.** Retracting an evidence item or adjudication changes states only for pairs with a member in a component that contained an endpoint of the affected pair, before or after the change.

A stricter policy is **not** guaranteed to refine a looser one (section 12).

### 5.6 Justification, retraction and history

- A SAME determination records a path of accept edges joining the pair and the identifier of the coherent component. A derived DISTINCT determination records the base distinct pair and the two SAME paths that reach it.
- When evidence, adjudications, models or policies change, states are recomputed. New determinations are appended and marked as superseding the old ones. Nothing is deleted.
- Every question the service answers can be asked as of a past transaction time.

### 5.7 Purpose indexing

Assessments are shared by all policies. Determinations belong to exactly one policy version. Changing a threshold creates a new policy version with its own determination and view graphs; it never rewrites an assessment or another policy's determinations.

## 6. Evidence and statistical model

### 6.1 Weights

For a comparison feature f with outcome level v, the weight is w(f, v) = log₂( m(f, v) / u(f, v) ), where m is the probability of that outcome among co-referring pairs and u the probability among non-co-referring pairs. A value missing on either side gives weight 0. The evidence weight W of a pair is the sum of its group weights (6.2), and its posterior log-odds is π + W.

### 6.2 Dependence groups

Features that predict one another are declared as one dependence group: department, role and office; name and the local part of an email address. A group has a single joint m/u table over its combined outcomes and contributes one weight. A feature derived from another belongs to its source's group. Group size is limited by the labelled data: cells with too few labelled examples are pooled.

### 6.3 Prior regimes

A model uses exactly one regime.

| Regime | Prior π | Scoring |
| --- | --- | --- |
| Full-space | Log-odds that a random admissible pair co-refers | Every feature is scored. Candidate generation only skips pairs; it never changes π or W. |
| Candidate-space | Estimated on the pairs one candidate strategy surfaces | Features used as that strategy's keys score zero |

Mixing the two is a configuration error. For populations in the thousands, exhaustive full-space execution is the reference mode against which any candidate strategy is measured.

### 6.4 Identifier schemes

An identifier counts as more than an ordinary feature only when its scheme is declared with: scope; referent type; cardinality (functional: at most one value per particular at a time; inverse-functional: at most one particular per value at a time); reuse rule; issuing authority; estimated error rate.

- Agreement on an inverse-functional identifier in overlapping validity intervals gives a weight bounded by the scheme's error rate. No weight is infinite.
- Disagreement on a functional identifier in overlapping validity intervals is a distinctness ground, available to policies that admit the scheme.
- An identifier whose scheme is undeclared is an ordinary feature. A scheme is declared either by its issuing authority or by qualification from the data under Appendix A.

### 6.5 Uncertainty

Every estimate of m, u and π carries an interval, and W carries the propagated bounds W⁻ and W⁺. Acceptance tests the lower bound; contradiction tests the upper bound. With few labelled matches the intervals are wide and the service resolves less. That is the intended behaviour, not a defect to tune away.

### 6.6 Admissible evidence

- Every evidence item cites assertions in source graphs. None may cite an entity profile, a view graph or a determination. Adjudications cite their adjudicator and rationale.
- Evidence extracted by an AI model cites the source span it was extracted from. A hypothesis suggested by an AI model carries origin `ai-suggested` and no weight on that account.
- The number of candidate strategies that surfaced a pair is not evidence.
- Semantic or embedding similarity may be a feature only if it has an estimated m/u table like any other feature.

## 7. Components and operations

![Diagram: Only the policy engine decides (ERS pipeline · 7 stages, 4 graphs written)](images/chart-2cb111821c28c775.png)

*The text below describes the image above and may be incomplete or inexact.*

+ Outlined: components. Shaded: graphs the service writes.
+ Source graphs · asserted data, read only
+ Reference extractor · designator, context, interval, type
+ Admissibility gate · could these be the same kind of thing?
+ Candidate generator · chooses what gets compared
+ Evidence evaluator · weights with bounds, no policy
+ Policy engine · SAME, DISTINCT or UNRESOLVED (outlined)
+ View builder · derives coRefersWith edges
+ Reference graph · points at source nodes
+ Adjudication desk · people rule on contested pairs
+ Evidence graph · append-only, shared by all policies
+ Determination graph · one per policy version
+ View graph · rebuilt on demand
+ Source graphs → Reference extractor
+ Reference extractor → Admissibility gate
+ Admissibility gate → Candidate generator
+ Candidate generator → Evidence evaluator
+ Evidence evaluator → Policy engine
+ Policy engine → View builder
+ Reference extractor → Reference graph
+ Evidence evaluator → Evidence graph
+ Policy engine → Determination graph
+ View builder → View graph
+ Adjudication desk → Evidence graph: adjudications

Every stage above the policy engine weighs or records evidence. Only the policy engine turns evidence into a state, and adjudications reach it as evidence like any other.

### 7.1 Components

| Component | Responsibility | What it decides |
| --- | --- | --- |
| Reference extractor | Builds references from source graphs: designator, context, interval, asserted type | Nothing |
| Admissibility gate | Checks type compatibility and selects the identity profile | Whether a hypothesis may be evaluated |
| Candidate generator | Proposes pairs to evaluate: exhaustive, blocked, semantic or AI-suggested | What gets compared, never what is true |
| Evidence evaluator | Produces evidence items and an assessment under one model version | How strongly the evidence bears on co-reference |
| Policy engine | Applies section 5 under one policy version | SAME, DISTINCT or UNRESOLVED |
| View builder | Derives shortcut edges and cluster identifiers for each policy | Nothing |
| Adjudication desk | Puts contested and requested cases before people and records their outcomes | Individual pairs, within the policy's rules |

Profile assembly and attribute survivorship sit downstream and are outside this specification.

Mappings, identifier scheme declarations, dependence groups, model parameters and policies are design-time artifacts. Each is versioned, and a run reads pinned versions only.

### 7.2 Operations

| Operation | Input | Result |
| --- | --- | --- |
| `register` | Source graph and mapping | References |
| `propose` | Two or more references, origin | A hypothesis, marked admissible or inadmissible |
| `assess` | Hypothesis, model version | Evidence items and an assessment |
| `determine` | Scope, policy version | Determinations appended; view regenerated |
| `adjudicate` | Pair, outcome (SAME, DISTINCT, HOLD), rationale, adjudicator | An adjudication; triggers `determine` |
| `retract` | Evidence item or adjudication, reason | A retraction record; triggers `determine` |
| `explain` | Pair, policy version, as-of time | State, reason, justification and weighted evidence; for UNRESOLVED, what is missing |
| `view` | Policy version, as-of time | Partition and shortcut edges |
| `diff` | Two policy versions, or two times | Pairs whose state differs |

## 8. Requirements

Each requirement is atomic and has one fixture whose stated outcome would falsify it. All are PROPOSED.

### 8.1 Graph integrity

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-01 | ERS SHALL NOT add, change or delete any triple in a source graph. | Hash every source graph before and after a full run that includes a retraction. A changed hash falsifies. |
| ERS-R-02 | ERS SHALL NOT write `owl:sameAs`, and SHALL write `ers:coRefersWith` only in view graphs. | Query every ERS-owned graph after a run. Any `owl:sameAs`, or a shortcut edge outside a view graph, falsifies. |
| ERS-R-03 | Every shortcut edge SHALL point to a determination in force under its view's policy. | Delete and regenerate a view. A changed edge set or an edge with no determination falsifies. |

### 8.2 Typing and reference

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-04 | A hypothesis whose members have disjoint asserted types SHALL be inadmissible and SHALL NOT be assessed. | A Person reference and an Account reference with identical name and email. An assessment, or any outcome other than inadmissible, falsifies. |
| ERS-R-05 | A reference whose designator belongs to a scheme that permits reuse SHALL carry a validity interval, and identifier agreement SHALL count only where intervals overlap. | One account identifier assigned to two people in disjoint intervals. SAME obtained from the identifier falsifies. |
| ERS-R-06 | For continuants, attribute disagreement across non-overlapping intervals SHALL NOT count against co-reference. For occurrents, disagreement on temporal region SHALL count against it. | Two Person references with different departments in different years: a negative weight falsifies. Two Meeting references with different dates: a non-negative date weight falsifies. |

### 8.3 Evidence

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-07 | A value missing on either side SHALL contribute weight zero. | Remove department from one reference of a pair. A non-zero weight from the department group falsifies. |
| ERS-R-08 | A dependence group SHALL contribute exactly one weight. | Add an email derived from the name to a pair that already agrees on name. A change in W beyond tolerance falsifies. |
| ERS-R-09 | The number and identity of candidate strategies that surfaced a pair SHALL NOT affect its assessment. | Surface one pair by one strategy, then by three. Differing assessments falsify. |
| ERS-R-10 | A model configuration that mixes prior regimes SHALL be rejected at design time. | A candidate-space prior combined with a scored blocking key. Acceptance of the configuration falsifies. |
| ERS-R-11 | No evidence item SHALL cite an entity profile, a view graph or a determination. | Submit an evidence item citing a profile. Acceptance falsifies. |
| ERS-R-12 | An identifier from an undeclared scheme SHALL be an ordinary feature and SHALL NOT be a distinctness ground. | Two references disagree on an undeclared identifier field. DISTINCT falsifies. |
| ERS-R-13 | No evidence item SHALL carry unbounded weight. | Agreement on a declared inverse-functional identifier. A weight above the bound implied by the scheme's error rate falsifies. |
| ERS-R-14 | Every assessment SHALL carry bounds, and acceptance SHALL test the lower bound. | A pair whose point posterior exceeds τ(p) while its lower bound does not. SAME falsifies. |
| ERS-R-15 | An AI-suggested hypothesis SHALL gain no weight from its origin, and AI-extracted evidence SHALL cite its source span. | An AI-suggested pair with no other evidence: any state but UNRESOLVED falsifies. An AI-extracted item with no span: acceptance falsifies. |
| ERS-R-16 | The service SHALL operate with no AI model configured. | Run the whole fixture suite with AI components disabled. Any failure falsifies. |

### 8.4 Determination

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-17 | A pair that was never evaluated SHALL be UNRESOLVED with reason NOT\_EVALUATED. | Two references no strategy surfaces. DISTINCT falsifies. |
| ERS-R-18 | DISTINCT SHALL require a ground admitted by the policy or an adjudication. | A pair with strong contrary evidence and no ground. DISTINCT falsifies. |
| ERS-R-19 | Properties P-1 to P-3 SHALL hold in every policy view. | Property test over randomly generated evidence and adjudication sets. Any counterexample falsifies. |
| ERS-R-20 | A component containing a base distinct pair SHALL be quarantined. | A–B and B–C accepted; A and C conflict on a functional identifier. Expected: A–C DISTINCT, A–B and B–C CONTESTED. Any SAME falsifies. |
| ERS-R-21 | A component containing an evaluated pair with W⁺ ≤ −κ(p) SHALL be quarantined. | A–B and B–C accepted; A–C evaluated with strong contrary evidence and no ground. Expected: all three CONTESTED. Any SAME or DISTINCT falsifies. |
| ERS-R-22 | Weak or absent direct evidence SHALL NOT block a coherent component. | A–B and B–C accepted; A–C never compared. Expected: A–C SAME, derived by closure. Any other state falsifies. |
| ERS-R-23 | Determinations SHALL be independent of arrival and evaluation order (P-4). | Shuffle ingestion and evaluation order across runs. Any differing determination falsifies. |
| ERS-R-24 | Each determination SHALL cite exactly one policy version, and no assessment SHALL cite any. | Re-run with a changed τ(p). A changed stored assessment, or a determination without a policy version, falsifies. |
| ERS-R-25 | Every SAME and DISTINCT determination SHALL record a justification from which its state can be re-derived. | Recompute each state from its recorded justification alone. A mismatch falsifies. |
| ERS-R-26 | Retraction SHALL trigger recomputation, and states left without support SHALL revert. | In the ERS-R-22 fixture, retract the evidence behind B–C. A–C remaining SAME falsifies. |
| ERS-R-27 | Determination history SHALL be append-only and queryable as of a past time. | After ERS-R-26, ask for A–C as of the earlier time. Any answer but SAME falsifies. |
| ERS-R-28 | An adjudication SHALL be SAME, DISTINCT or HOLD, and an adjudicated SAME that meets a distinctness ground SHALL yield CONTESTED. | Adjudicate SAME on a pair with a functional-identifier conflict. Any state but UNRESOLVED with reason CONTESTED falsifies. |
| ERS-R-29 | `explain` SHALL return, for an UNRESOLVED pair, its reason and the evidence that is missing or contrary. | Call `explain` on one pair for each reason code. A missing reason or an empty account falsifies. |

## 9. Competency questions

A conforming implementation answers each of these from its own graphs, without reading source systems.

| ID | Question |
| --- | --- |
| CQ-1 | Which references co-refer with reference r under policy p as of time t? |
| CQ-2 | Why are a and b SAME: which path, which evidence, which policy version? |
| CQ-3 | Why is the pair a, b UNRESOLVED, and what evidence would change that? |
| CQ-4 | Which determinations depend on evidence item e, source graph s, or model version m? |
| CQ-5 | Which accounts have holders determined to be the same person, without the accounts themselves being identified? |
| CQ-6 | What did the service hold about a and b on a given past date? |
| CQ-7 | Which components are contested, and what conflicting evidence does each contain? |
| CQ-8 | Which pairs change state between policy p and policy q? |
| CQ-9 | Which identifier schemes supplied distinctness grounds, and how often? |
| CQ-10 | What are the estimated false-merge and false-split rates for policy p on benchmark B, with intervals? |

## 10. Closed-world declarations

ERS reasons under the open-world assumption except where a declaration below says otherwise. Each closed-world rule is local, named and attributable.

| ID | Closed-world rule | Where it is declared | Consequence if the declaration is wrong |
| --- | --- | --- | --- |
| CW-1 | A functional identifier scheme gives each particular at most one value at a time | Identifier scheme declaration | False DISTINCT determinations |
| CW-2 | An inverse-functional scheme gives each value to at most one particular at a time | Identifier scheme declaration | Over-weighted agreement and false merges |
| CW-3 | Asserted types marked disjoint in the pinned ontology cannot share an instance | Ontology pin | Hypotheses wrongly ruled inadmissible |
| CW-4 | The prior is estimated over a declared population of references | Model version | Miscalibrated posteriors when the population drifts |

Everything else stays open. In particular, the absence of a candidate, a comparison or a matching record is never evidence that no co-referring reference exists.

## 11. Checkpoint acceptance

| Checkpoint | What is built | Accepted when |
| --- | --- | --- |
| CP-0 Residual sizing | A count of references that do not join deterministically on a declared identifier, and a count of non-person accounts | The numbers exist and justify going on. If the residual is small enough to adjudicate by hand, the statistical work in CP-2 is deferred. |
| CP-1 Model and store | Sections 4 and 5 on synthetic data | Fixtures for ERS-R-01 to R-03 and R-17 to R-29 pass |
| CP-2 Single-source Person resolution | Exhaustive full-space run with dependence groups and a labelled benchmark | Fixtures for ERS-R-04 to R-16 pass; CQ-10 is answered with intervals; the upper bound on false merges is under the policy's ceiling |
| CP-3 Multi-source and time | Declared identifier schemes for each source; interval-scoped references | ERS-R-05, R-12 and R-13 pass on real schemes; CQ-5 and CQ-9 are answered |
| CP-4 Adjudication and explanation | Adjudication desk, `explain`, `diff` | CQ-1 to CQ-8 are answered; one contested component is resolved end to end, once by adjudication and once by retraction |
| CP-5 Second category | One profile other than Person (D-5) | The profile's ERS-R-06 fixture passes on real data |

## 12. Known limits

- **L-1. Small populations.** With thousands of references and tens of labelled matches, intervals are wide and lower-bound acceptance will resolve few pairs on statistics alone. Most SAME determinations will come from declared identifiers and adjudication.
- **L-2. Policies do not nest.** A looser policy can quarantine a component that a stricter policy accepts in pieces. Consumers must not assume a stricter view refines a looser one.
- **L-3. Quarantine is coarse.** One contrary pair suspends a whole component, including pairs that are well supported (D-7).
- **L-4. Coherence is a pairwise proxy.** The service does not compute the probability that a cluster as a whole is one particular. A model over whole partitions would, and is deferred (D-2).
- **L-5. Only identity is determined.** A merged organization, a re-issued document or two parts of one process will appear as UNRESOLVED or DISTINCT with at most a hint of how they are related.
- **L-6. Untested profiles.** Every profile other than Person is a table row, not a tested design.
- **L-7. Upstream type errors.** A wrongly asserted type makes a true hypothesis inadmissible, and ERS cannot detect that.
- **L-8. Unverified labels.** The CCO parents in 3.2 have not been checked against a pinned release.
- **L-9. Personal data.** The evidence graph concentrates identifying information about people. Access control and minimisation are required and are not specified here.
- **L-10. Incremental computation.** Section 5 defines results as a full recomputation. An incremental algorithm must give the same results; none is specified.

## 13. Decisions for ratification

| ID | Question | Proposed in this draft | Alternative |
| --- | --- | --- | --- |
| D-1 | Does the service issue determinations? | Yes, as policy-indexed information artifacts, and never as `owl:sameAs` | Hypotheses only, as in the January OERS draft, with determination left to downstream systems |
| D-2 | What is the unit of determination? | Pairwise states derived from component coherence (section 5) | A posterior over whole partitions |
| D-3 | What is the version 1 scoring core? | Fellegi–Sunter weights with dependence groups, full-space regime, exhaustive execution | Deterministic rules only in version 1 |
| D-4 | What warrants DISTINCT? | Positive grounds only: functional-identifier conflict, exclusion, adjudication | Also strong contrary evidence past a threshold |
| D-5 | Which categories, and in what order? | Person in version 1; one further profile at CP-5, to be chosen | Several profiles in version 1 |
| D-6 | Is there a shortcut edge? | Yes: derived `ers:coRefersWith` in per-policy view graphs | Determination nodes only |
| D-7 | How coarse is quarantine? | The whole incoherent component | Remove the smallest set of accept edges that restores coherence and resolve the rest |
| D-8 | Name and namespace | ERS-RS-CORE; placeholder namespace | Keep the OERS name; assign a permanent namespace now |

### Open items

- **OI-1.** Pin a CCO release and confirm the labels in 3.2.
- **OI-2.** Choose the interval method for m, u and π, and the pooling rule for sparse cells.
- **OI-3.** Define the hint vocabulary for relations other than identity.
- **OI-4.** Specify access control and minimisation for the evidence graph.
- **OI-5.** Write the benchmark labelling protocol, including how uncertain labels are kept.

## 14. References

Checked for this draft:

- Olar, A. (2025). [Resolvi: A Reference Architecture for Extensible, Scalable and Interoperable Entity Resolution](https://arxiv.org/abs/2503.08087v3). Source of the reference / profile / entity vocabulary and the warning about re-ingesting merged profiles.
- Christophides, V., Efthymiou, V., Palpanas, T., Papadakis, G. and Stefanidis, K. (2019, revised 2020). [End-to-End Entity Resolution for Big Data: A Survey](https://arxiv.org/abs/1905.06397v3). Source of the candidate generation, matching and clustering stages.
- Bian, H. (2025). [LLM-empowered knowledge graph construction: A survey](https://arxiv.org/abs/2510.20345v1). Background for the AI-related constraints in 6.6.

Cited from memory and to be verified before this document leaves draft:

- Fellegi, I. P. and Sunter, A. B. (1969). A Theory for Record Linkage. DOI 10.1080/01621459.1969.10501049. Basis of section 6.1.
- Binette, O. and Steorts, R. C. (2022). (Almost) All of Entity Resolution. Relevant to D-2.
- Talburt, J. R. and Zhou, Y. (2015). Entity Information Life Cycle for Big Data. Relevant to section 5.6.
- Halpin, H. et al. (2010). When owl:sameAs Isn't the Same. Relevant to D-1 and D-6.

The Webb article on ontology layers for master data management, cited in the December review, could not be located and is not relied on here.

## Appendix A. Identifier schemes qualified from data

Status: PROPOSED, added 2026-12-15. Extends section 6.4.

### A.1 Purpose

Section 6.4 gives extra weight to an identifier only when its scheme is declared. A declaration can come from the authority that issues the identifier. This appendix defines the second route: a pair of columns earns the standing of a declared scheme from the data itself. A tax identifier, an employee number or an email address held in two sources is the typical case.

One strong key can warrant SAME without other evidence. Warrant depends on the weight of the evidence, not on how many items there are. What the appendix controls is how a column comes to be trusted as such a key.

**Two levels of evidence.** They do different jobs and SHALL NOT be mixed.

| Level | Observation | What it supports |
| --- | --- | --- |
| Column | Most values in one column also occur in another; values are nearly unique; the value space is sparse | That the two columns are one identifier scheme |
| Record | Two references carry the same value under a qualified scheme | That those two references co-refer |

Column-level observations qualify the scheme once. They never appear as evidence for an individual pair.

**Terms used here**

| Term | Meaning | Does not imply |
| --- | --- | --- |
| Column | One attribute of one source, after the scheme's declared normalization | That it identifies anything |
| Sentinel value | A placeholder or shared value that designates no single particular, such as an all-zero number or a team mailbox | That it is rare; it is usually the most frequent value |
| Qualification | The design-time act of testing a column pair under A.3 and issuing a versioned scheme declaration | A fact about any record pair |
| Precision audit | A check of sampled key-agreeing pairs against attributes not derived from the key | That unaudited pairs are correct |

### A.2 Measures

All measures are taken after the scheme's normalization (for example, hyphens stripped, case folded) and after sentinel values are removed (A.5). V(A) is the set of distinct values in column A, and n(A) the number of records that carry a value.

**On one column**

| Measure | Definition | What it detects |
| --- | --- | --- |
| Fill F(A) | n(A) ÷ all records in the source | A column too empty to be useful |
| Uniqueness U(A) | \|V(A)\| ÷ n(A) | Values shared by several records |
| Density D(A) | \|V(A)\| ÷ \|S(A)\|, where S(A) is the smallest value space that holds the observed values: the range from minimum to maximum for integers, every string the format allows for fixed formats, unbounded for free text | Sequences and small codes, whose values overlap with anything |

**On a column pair**

| Measure | Definition | What it detects |
| --- | --- | --- |
| Shared values M | V(A) ∩ V(B) | — |
| Containment C(A→B) | \|M\| ÷ \|V(A)\| | How much of A reappears in B. It is directional: a small system is often a subset of a large one. |
| Chance overlap X | \|V(A)\| × \|V(B)\| ÷ \|S\| | Matches expected if the two columns were unrelated draws from the space |
| Lift L | \|M\| ÷ X | Overlap far beyond coincidence |
| One-to-one rate O | Share of values in M that sit on exactly one record in each source | Keys that fan out |

**From the precision audit**

A random sample of key-agreeing pairs is drawn. Each sampled pair is *confirmed*, *contradicted* or *unverifiable* by attributes that are not derived from the key.

| Measure | Definition |
| --- | --- |
| Audited precision p | confirmed ÷ (confirmed + contradicted) |
| Lower bound p⁻ | The lower end of the interval on p at the model's stated confidence |
| Error bound ε⁺ | 1 − p⁻. This is the scheme's declared error rate for section 6.4. |

Unverifiable pairs are reported and are not counted as confirmed.

### A.3 Qualification tests

Thresholds are parameters of the qualification. The defaults shown are proposals and are not calibrated (D-9).

| ID | Test | Passes when | Proposed default |
| --- | --- | --- | --- |
| Q-1 | Uniqueness | U(A) and U(B) are both at least u\_min | u\_min = 0.995 |
| Q-2 | Sparsity | D(A) and D(B) are both at most d\_max | d\_max = 0.01 |
| Q-3 | Same referent | The mapping for both columns states the same referent type, and states that the value identifies the record's own subject, not a related party | Not a threshold |
| Q-4 | Containment | C(A→B) or C(B→A) is at least c\_min | c\_min = 0.5 |
| Q-5 | Lift | L is at least l\_min | l\_min = 1,000 |
| Q-6 | One-to-one | O is at least o\_min | o\_min = 0.995 |
| Q-7 | Audited precision | p⁻ meets the floor of each policy that admits the scheme, and no audit attribute is derived from the key | Set per policy |

**Outcomes**

- **QUALIFIED:** Q-1 to Q-7 pass. A versioned scheme declaration is issued. It records the two columns, the normalization, the sentinel list, every measure, the audit sample, the population and the date.
- **PROVISIONAL:** Q-1 to Q-6 pass and the audit is missing or too small. The column pair is an ordinary feature.
- **NOT QUALIFIED:** any of Q-1 to Q-6 fails. The column pair is an ordinary feature, and the failing test is recorded.

### A.4 What the data can and cannot establish

| Property | Can the data show it? | Rule |
| --- | --- | --- |
| One particular per value (inverse-functional) | Yes, within the measured population: Q-1, Q-6 and the audit | A qualified scheme is inverse-functional for that population |
| One value per particular (functional) | Not from uniqueness. It needs pairs already determined SAME on other evidence, to see whether their values ever differ. | Not assumed. A data-qualified scheme supplies no distinctness ground unless functionality is separately declared or measured. |
| Values are never reassigned | Only where the sources carry validity intervals | Without intervals the declaration says so, and policies choose whether to admit an undated scheme |
| Both columns identify the same kind of thing | No. An employee's email and a manager's email overlap equally well. | Taken from the mapping (Q-3) |
| The scheme will hold as the population grows | No. The measures describe one population at one time. | The declaration is scoped to its population (CW-4) and requalified under A.7 |

The second row is the asymmetry that matters most in practice. Agreement on a qualified key supports SAME. Disagreement on it supports nothing until functionality is shown.

### A.5 Value rules

- **Normalization.** The declaration names the canonical form. Comparison is on canonical values only.
- **Sentinels.** A value is a sentinel when it matches the declaration's sentinel list (all one digit, known test ranges, role or team mailboxes) or sits on more than f\_max records in either source. Proposed default: f\_max = 3.
- **Effect.** A sentinel value yields no identifier evidence. For those records the attribute is an ordinary feature.

A value shared by two or three records in one source is not a sentinel. Within a single source that is exactly what a duplicate looks like, and it is evidence for those records.

### A.6 Use on a pair

1. **Evidence item.** Two references that agree on a QUALIFIED scheme get one evidence item of kind `identifier`, citing the declaration version. Where validity intervals exist, they must overlap.
2. **Weight.** Under the candidate-space regime of section 6.3, with the scheme as the candidate strategy, the prior for a key-agreeing pair is the audited precision and the key scores zero as a feature. Under the full-space regime the key's weight is the audited log-odds minus the prior π. In both, the conservative value uses p⁻, and other evidence adds its weight as usual.
3. **Sufficiency.** The key alone warrants SAME under policy p when log₂( p⁻ ÷ (1 − p⁻) ) ≥ τ(p).
4. **Contradiction.** A pair that agrees on a qualified scheme and whose other evidence has W⁺ ≤ −κ(p) is UNRESOLVED with reason CONTESTED and is queued for adjudication. This amends section 5.4 (D-10).
5. **Disagreement.** Differing values are not evidence unless the scheme is also functional (A.4).

Rule 3 means the size of the audit limits what a key can do alone. With no contradicted pairs and a 95% Wilson bound:

| Clean audited pairs | p⁻ | Log-odds the key supports alone |
| --- | --- | --- |
| 246 | 0.985 | 6 bits |
| 984 | 0.996 | 8 bits |
| 3,934 | 0.999 | 10 bits |

### A.7 Requalification

- **Triggers.** A source is reloaded or grows beyond a stated fraction; a scheduled interval passes; or the running contradiction rate (contested key-agreeing pairs ÷ key-agreeing pairs that have other evidence) exceeds ε⁺.
- **Failure.** A failed requalification withdraws the declaration version. Evidence items citing it are retracted and states are recomputed under section 5.6.
- **Feedback.** Adjudications of contested key-agreeing pairs enter the next audit sample.

### A.8 Protecting identifier values

- Evidence items record the scheme, the fact of agreement and a keyed digest. They never record the value.
- Uniqueness, containment and the one-to-one rate can be computed on keyed digests, so sources can exchange digests in place of values. Density needs only the format and range, which each source can state.
- This is a minimum and not a privacy design (OI-4).

### A.9 Requirements

All are PROPOSED. Numbering continues from section 8.

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-30 | An identifier SHALL be treated as belonging to a declared scheme only when the scheme is declared by its issuing authority with an error rate, or is QUALIFIED under this appendix. | A column pair that passes Q-1 to Q-6 with no audit. Any identifier evidence item for a pair under it falsifies. |
| ERS-R-31 | A column whose density exceeds d\_max SHALL NOT qualify. | Two auto-increment columns, each 1 to 5,000, with complete overlap. QUALIFIED falsifies. |
| ERS-R-32 | A sentinel value SHALL NOT yield identifier evidence. | Two records sharing an all-zero identifier that sits on 40 records. An identifier evidence item falsifies. |
| ERS-R-33 | No column-level measure SHALL appear in, or alter, a pair's assessment. | Raise containment from 0.90 to 0.99 with the audit unchanged. Any changed pair assessment falsifies. |
| ERS-R-34 | The scheme's error bound SHALL be the conservative bound of the audit, and unverifiable pairs SHALL NOT count as confirmed. | A sample of 500 in which 300 are unverifiable and 200 confirmed. A bound computed on 500 falsifies. |
| ERS-R-35 | No audit attribute SHALL be derived from the candidate key. | Audit an email key using a username generated from the email. Acceptance of the audit falsifies. |
| ERS-R-36 | A column pair whose mapped referents differ in type or in role SHALL NOT qualify. | `manager_email` against `employee_email` with containment 0.9. QUALIFIED falsifies. |
| ERS-R-37 | A data-qualified scheme SHALL NOT supply a distinctness ground unless functionality is separately declared or measured. | Two references with different values under such a scheme and no other ground. DISTINCT falsifies. |
| ERS-R-38 | A pair that agrees on a qualified scheme and has contrary evidence with W⁺ ≤ −κ(p) SHALL be UNRESOLVED with reason CONTESTED. | Same key, different name and different birth date. SAME falsifies; so does any reason other than CONTESTED. |
| ERS-R-39 | Withdrawing a scheme declaration SHALL retract every evidence item that cites it and trigger recomputation. | Fail a requalification after pairs were accepted on the key alone. Any such pair remaining SAME falsifies. |
| ERS-R-40 | No ERS-owned graph SHALL contain an identifier value from a qualified scheme. | Search every ERS-owned graph for each value in the source key column. Any hit falsifies. |

### A.10 Worked example

The figures are invented to show the arithmetic. Two sources each hold a nine-digit tax identifier, so the value space is 10⁹.

| Measure | HR | Payroll | Test | Result |
| --- | --- | --- | --- | --- |
| Records with a value, sentinels removed | 2,994 | 3,180 | — | — |
| Distinct values | 2,994 | 3,176 | — | — |
| Uniqueness | 1.000 | 0.999 | Q-1, at least 0.995 | Pass |
| Density | 0.000003 | 0.000003 | Q-2, at most 0.01 | Pass |
| Referent | Person, record's own subject | Person, record's own subject | Q-3 | Pass |

| Pair measure | Value | Test | Result |
| --- | --- | --- | --- |
| Shared values | 2,695 | — | — |
| Containment, HR in Payroll | 0.90 | Q-4, at least 0.5 | Pass |
| Chance overlap | 0.0095 values | — | — |
| Lift | about 283,000 | Q-5, at least 1,000 | Pass |
| One-to-one rate | 0.999 | Q-6, at least 0.995 | Pass |
| Audit: 500 sampled, 12 unverifiable, 486 confirmed, 2 contradicted | p = 0.996, p⁻ = 0.985 | Q-7, per policy | 6.1 bits |

The scheme is QUALIFIED with an error bound of 0.015. A key match alone warrants SAME under a policy whose threshold is 6 bits or lower. A policy at 8 bits needs either corroborating evidence on the pair or a larger audit.

**Column pairs that look like keys and are not**

| Column pair | Fails | Why |
| --- | --- | --- |
| Two auto-increment record numbers | Q-2 | Dense ranges overlap by construction |
| `manager_email` and `employee_email` | Q-3 | Same value space, different person |
| Postal code in two sources | Q-1 | Many records per value |
| Full name in two sources | Q-1 or Q-7 | Often passes the column tests in a small population; the audit finds the namesakes, and the result does not survive growth |
| Shared household phone number | Q-6 or Q-7 | One value, several people |
| Account identifier against person identifier | Q-3 | Different kinds of thing (section 3.5) |

### A.11 Decisions and open items

| ID | Question | Proposed here | Alternative |
| --- | --- | --- | --- |
| D-9 | What are the default thresholds? | The values in A.3 and A.5, to be calibrated on real sources | Leave every threshold unset until calibrated |
| D-10 | Is a contradicted key match CONTESTED? | Yes, amending section 5.4 so that it reaches adjudication | Leave it INSUFFICIENT, as section 5.4 now implies |
| D-11 | May a data-qualified scheme ever ground DISTINCT? | Only when functionality is separately declared or measured | Never |

- **OI-6.** Write the audit protocol: sample size, sampling frame, which attributes may corroborate, and who rules on a contradicted pair.
- **OI-7.** Choose the keyed-digest method and say who holds the key.

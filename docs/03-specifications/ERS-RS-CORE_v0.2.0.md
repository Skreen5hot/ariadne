# ERS-RS-CORE: Entity Resolution Service for Realist BFO/CCO Knowledge Graphs

**Version 0.2.0 — Multi-tier semantic resolution**  
2026-12-06 · Specification owner and ratifier: Aaron Damiano

## 0. Document control

| Field | Value |
| --- | --- |
| Document ID | ERS-RS-CORE |
| Version | 0.2.0 |
| Status | Formal specification candidate; requirements and design decisions proposed, not ratified or verified |
| Predecessor | 0.1.0-draft.1, 2026-12-05 |
| Change class | Minor-version architectural revision (pre-1.0); incompatible evidence and determination contracts |
| Inputs | Predecessor specification; December 2026 discussion of descriptive, relational and spatiotemporal resolution; critique of predecessor |
| Ontology pins | BFO 2020 retained as intended foundation; exact CCO release and machine-readable mappings remain open (OI-1) |
| Canonical interchange | JSON-LD with versioned context; example namespace is non-production |
| Ratifier | Aaron |

The predecessor remains unchanged. This is a new complete specification, not an amendment requiring the reader to reconstruct the prior document. Version 0.2.0 identifies the proposed formal design; it does not imply that the owner has ratified it or that any fixtures have been executed.

**Identifier conventions.** Requirements `ERS-R-nn`; commitments `C-n`; formal properties `P-n`; generic inference rules `G-n`; decisions `D-n`; open items `OI-n`; competency questions `CQ-n`; checkpoints `CP-n`. Existing requirement IDs are retained where possible; changed semantics are listed in Appendix A. New requirements use IDs 30 and above.

**Requirement lifecycle.** PROPOSED → RATIFIED → FIXTURED → VERIFIED. Ratification and a falsifying fixture are required before implementation eligibility; VERIFIED requires execution and retained results. All requirements in this version are PROPOSED. Fixture descriptions are normative test intentions, not implemented tests or results.

**Normative language.** SHALL and SHALL NOT mark requirements. MAY denotes a permitted design option. Explanations and examples are non-normative unless referenced by a requirement.

### 0.1 Architectural delta

| 0.1.0-draft.1 | 0.2.0 |
| --- | --- |
| Descriptive comparison with a type gate and a weighted matching model | Three peer reasoning capabilities over a common semantic observation graph |
| Ontology primarily constrains admissibility and distinctness | Ontology supports positive entailment, exclusion, persistence reasoning and evidence interpretation |
| Statistical assessment is the default route to automatic SAME | Typed proof, explicitly governed qualitative warrants and optional calibrated statistical assessment |
| Pairwise accept edges and contradiction checks | Hypothesis-scoped semantic evaluation and cluster-wide compatibility; closure requires independent authorization |
| Person implementation first | Cross-category synthetic acceptance gate using the same core, followed by an operational pilot |
| Implicit dependence on configured feature models | No required domain-specific features, training, rules or lifecycle knowledge |

## 1. Purpose, scope and non-goals

**Purpose.** The Entity Resolution Service (ERS) determines, for a declared purpose and under a versioned policy, whether references in one or more semantically represented knowledge graphs designate the numerically same particular. It evaluates what is asserted about particulars, how they relate to other particulars, and how they exist and participate in processes across space and time. Each determination is a revisable information artifact with traceable grounds.

ERS resolves referents, not records. A particular is not an IRI, a profile, a collection of properties or a source-system identifier. Similarity and temporal compatibility can be evidence, but neither is identity.

**Architectural objective.** A single domain-independent core SHALL operate on the same foundational semantic contracts regardless of the source system or subject matter. The core SHALL NOT require knowledge of employment, Jira, banking, equipment, logistics, healthcare or any other application domain. Semantically equivalent inputs with renamed application classes, predicates and identifiers SHALL yield equivalent results when mapped to the same foundational contracts and evaluated under the same policy.

### 1.1 In scope

- Within-source and cross-source resolution, with no assumption that any input source is deduplicated.
- Descriptive, relational and spatiotemporal evaluation of observations about particulars; ontological constraints and inference apply across all three tiers.
- Independent continuants (including persons and material artifacts), occurrents (including processes), and information content entities as referents, subject to explicit supported semantics. Organizations and other categories are treated according to supplied foundational classifications, not inferred from application labels.
- Pair and cluster hypotheses, evidence generation, warrant assessment, accepted/rejected/deferred determinations, explanation, retraction, versioned history and policy-specific projections.
- Generic candidate generation, optional statistical calibration, optional human investigation, and optional external analysis adapters.

### 1.2 Non-goals

- No rewriting, physical merging or deletion of source graphs; no `owl:sameAs` assertions by ERS.
- No attribute survivorship, master-data platform, access authorization, general-purpose classification or adjudication of the truth of arbitrary source claims.
- No domain-specific resolution rules or mandatory domain-specific lifecycle models, dictionaries, feature weights, training data or LLMs.
- No determination of non-identity relations such as ownership, parthood, succession or participation as independent business outputs. The core MAY derive such relations as evidence under generic semantics, without asserting them into the sources.
- No guarantee of resolution for arbitrary raw or semantically impoverished data. Raw syntax alone cannot supply the intended referent or the semantics of a relation. Unsupported or missing semantics cause degraded evaluation, not invented meaning.
- No mandatory server, database, distributed processing infrastructure, network access or ontology reasoning service.

### 1.3 Core versus integration

| Responsibility | Core contract | Outside the required core |
| --- | --- | --- |
| Source interpretation | Consume normalized semantic assertions with provenance | Extractors, R2RML, source-specific mappings, ETL |
| Semantics | Versioned foundational type and relation contracts | Application ontology authoring and mapping validation |
| Computation | Pure, deterministic evaluation of supplied snapshots | Storage, orchestration, scheduling, network calls |
| Statistics | Optional supplied model and generic model evaluator | Training, labeling, model estimation |
| Human or AI assistance | Consume attributed, authorized observations or adjudications | Review UI, LLM calls, external searches |

A deployment MAY use any compatible graph store or transport. Core computation SHALL be executable against local JSON-LD snapshots in a browser or local Node.js runtime with no required external service. The implementation language and interface details remain subject to ratification (D-9).

## 2. Terms and non-implications

| Term | Meaning | Does not imply |
| --- | --- | --- |
| Particular | Individual in reality that a reference purports to designate | That it is present in the graph itself |
| Reference | Designator occurrence scoped by source context, validity and intended referent | Correct, unique, permanent or nonempty designation |
| Assertion | Source-attributed proposition about one or more purported particulars | Truth |
| Observation | Recorded assertion about a characteristic, relation, existence, participation or event, with applicable temporal/spatial scope | Direct perception, completeness or accuracy |
| Co-reference | Two or more references designate the numerically same particular | Identity of the references or their records |
| Hypothesis | Proposition of co-reference over a set of references | Acceptance; origin is not evidence |
| Semantic contract | Versioned description of the meaning, applicability and inferential behavior of a foundational type or relation | That an application mapping to it is correct |
| Evidence item | Attributed result of an observation comparison, semantic derivation, consistency check, statistical evaluation or adjudication | Truth of its premises or a determination |
| Assessment | Policy-independent collection of evidence, conditional entailments, contradictions, optional scores and unresolved obligations | A single mandatory scalar or a decision |
| Warrant | Grounds sufficient under a policy to accept or reject a hypothesis | Infallibility, ontological truth or quantified probability |
| Determination | Policy-indexed acceptance, rejection or deferral of a hypothesis | Permanent fact or validity for every purpose |
| Entity profile | Consumer-specific projection of assertions associated with accepted references | A particular or independent evidence |
| Identifier scheme | Declared designation system with scope, cardinality, referent and reuse behavior | Infallibility of the issuer |
| Semantic closure | Derived assertions under a pinned, terminating set of inference rules | Evidence independent of its premises |
| Observation completeness | Explicit, scoped claim that a specified set of observations is complete | Global closed-world semantics |

### 2.1 Orthogonal facets

| Record | Facet | Values |
| --- | --- | --- |
| Hypothesis | Admissibility | admissible; inadmissible; undetermined |
| Hypothesis | Origin | rule; statistical; semantic; ai-suggested; human |
| Evidence | Tier | descriptive; relational; spatiotemporal; cross-tier |
| Evidence | Kind | comparison; entailment; contradiction; compatibility; structural-pattern; historical-pattern; statistical; adjudication |
| Evidence | Direction | supports; opposes; neutral; indeterminate |
| Evidence | Evaluation status | established-under-premises; observed-pattern; unknown; not-applicable; invalid |
| Assessment | Coverage | evaluated and unavailable semantic capabilities, scope and budget limits |
| Determination | State | SAME; DISTINCT; UNRESOLVED |
| Determination | Primary reason (UNRESOLVED) | NOT_EVALUATED; INSUFFICIENT; CONTESTED; INADMISSIBLE; TYPE_UNDETERMINED; HELD; CHECK_INCOMPLETE |
| Determination | Basis | deductive; qualitative; statistical; adjudicated; derived-by-closure; mixed; none |
| Determination | Policy and time | exactly one policy version; transaction time; explicit supersession links |

A determination may record multiple contributing reason flags; the primary reason is selected deterministically (§5.7). No facet automatically implies another. In particular, observed-pattern is not entailment and inadmissible is not DISTINCT.

## 3. Ontological and semantic commitments

### 3.1 Realist commitments

- **C-1 — Graphs are models.** Particulars exist independently of representations; terms purport to designate them.
- **C-2 — Identity is not graded; warrant is.** Numerical identity is not a matter of policy or probability. Acceptance of a claim of identity is fallible and purpose-indexed.
- **C-3 — Designation is contextual and time-indexed.** A designator can be reassigned, shared, mistaken or empty. Different designators do not establish different particulars.
- **C-4 — Type precedes identity.** The intended referent and its foundational kind govern admissibility and applicable reasoning. An asserted type can be wrong.
- **C-5 — Other relationships are not identity.** Parthood, succession, participation, bearing, holding and concretization cannot be substituted for identity.
- **C-6 — Domain independence.** The core uses generic ontological semantics, not assumptions about the operation of a specific domain.
- **C-7 — Persistence through change.** A continuant may persist despite changes in its qualities, roles, relationships, location and designators. The semantics of a change determine its relevance.
- **C-8 — History as evidence.** Observations about existence, processes, their participants, and temporal/spatial relations may support or oppose a hypothesis.
- **C-9 — Compatibility is not co-reference.** Absence of contradiction, even across all tiers, does not positively establish identity.
- **C-10 — Entailment is conditional.** A valid inference from supplied premises does not establish that the premises are true. Source reliability and mapping correctness remain relevant.
- **C-11 — Open world and incomplete observations.** Missing records do not establish absence of an entity, relation or event. An observation interval is not automatically an existence interval.
- **C-12 — Source preservation.** Accepted, rejected and superseded claims remain distinguishable from their evidence; the core never changes source assertions to make a hypothesis consistent.

### 3.2 Foundational mapping and semantic contracts

BFO and CCO are intended to supply foundational categories and relations. The following are **ERS abstract contract names**, not claimed BFO/CCO IRIs or verified ontology labels. Concrete mappings are versioned and subject to OI-1.

| Contract | Required semantic distinction |
| --- | --- |
| `independent-continuant`, `dependent-continuant`, `occurrent` | Category and valid identity/existence rules; no substitution of a process for its participant |
| `designates` | Reference/designator versus intended particular; scope and assignment validity |
| `has-quality`, `bears-role`, `bearer-of` | Bearer versus dependent entity; time and change semantics; a contract may establish a unique bearer for a particular specifically dependent entity |
| `participates-in` | Participant versus process; optional participation interval; does not itself imply physical presence |
| `has-temporal-region`, `exists-during`, `observed-during` | Event extent versus existence versus observed coverage; no equivalence assumed |
| `located-in`, `wholly-located-in` | Physical presence with explicit scope and time; neither inferred from affiliation or virtual activity |
| `has-part`, `proper-part-of` | Qualified parthood versus identity; temporal qualification where required |
| `has-carrier`, `concretizes`, `is-about` | Content, carrier and subject matter are distinct; shared content does not identify carriers |
| `same-value`, `different-value` | Equality of comparable values; not automatically equality of their bearers |
| `precedes`, `overlaps`, `disjoint-region` | Temporal or spatial relation under a specified reference frame and uncertainty model |

Each contract specifies argument positions and applicable types; direction and inverse if supported; whether symmetry, transitivity, irreflexivity, functionality or inverse functionality apply; necessary time/space qualifications; and inference rules with named premises and conclusions. Default behavior is **no inferred cardinality, exclusivity, persistence, symmetry or transitivity unless explicitly supplied by a supported foundational contract**.

A mapping can describe a domain relation as participation or designation. It cannot install application-specific same-person, account-transition or other resolution rules in the core. Identifier scheme metadata describes how a designator works, not how the business operates. Unsupported terms remain opaque and may be preserved as source assertions. String similarity or a predicate label does not establish semantics.

#### Proposed CCO alignment for ERS records

| ERS concept | Candidate CCO parent or treatment |
| --- | --- |
| Reference/designator occurrence | Designative ICE candidate; distinguish the scoped occurrence record from a designator content entity |
| Assertion, observation, hypothesis, evidence item, determination | Descriptive ICE candidate |
| Statistical assessment | Measurement ICE candidate; general assessment may include non-measurement content |
| Semantic contract, identifier scheme, policy | Directive ICE candidate where appropriate |
| Resolution act | Planned Act candidate, with inputs and outputs |
| Entity profile | Descriptive ICE candidate |

All alignments are provisional pending ontology pin and verification. No OWL subclass axioms are prescribed by this table.

### 3.3 Identity profiles: category-dependent, domain-independent

A profile is a selection of generic capabilities appropriate to a foundational kind; it is not a set of application-specific identity heuristics. Policy governs acceptance of claims, not what makes an entity numerically identical.

| Foundational kind | Permitted change or distinction | Possible grounds for opposition or exclusion | Initial coverage |
| --- | --- | --- | --- |
| Independent continuant, spatially bounded physical object | Changes in roles, qualities, designators, location and parts may be compatible with persistence | Reliable simultaneous whole presence in disjoint regions; valid functional relation conflict; incompatible type commitments | Core fixture: person and artifact/object |
| Object aggregate / organization | Membership and designators may change; no universal merger or registration criterion | Declared incompatible relation/identifier constraints where applicable | Generic contract; no special organization algorithm |
| Occurrent / process | A process has participants and temporal extent; observations can describe fragments or parts | Incompatible exact whole-process extents, qualified proper-parthood or exclusivity constraints; mere different participant lists insufficient | Core fixture: process |
| Generically dependent continuant / information content | Multiple carriers may concretize the same content; work versus version must be distinguished at input | Explicit conflicting fixed-content assertions for the same intended referent, when semantics justify them | Core boundary fixture; no domain-specific content comparison required |
| Specifically dependent continuant | Bearer and type constraints; shared bearer alone insufficient for identity | Reliable different-bearer conflict only when dependence semantics warrant it | Boundary behavior; full resolution deferred |

A registration number, serial number, revision label or name is not an intrinsic criterion of identity. Occurrents are not compared as if their temporal parts were whole events. Type errors, ambiguous referents and insufficient observations must be surfaced rather than silently repaired.

### 3.4 Generic constraint and inference catalog

The rules below operate on normalized semantic assertions. Logical rules produce conditional entailments; heuristic rules produce patterns, not logical conclusions. Every result carries its premise IDs, applicability conditions and rule version.

| ID | Generic rule | Output and conditions |
| --- | --- | --- |
| G-01 | Type disjointness | Inadmissible comparison if intended types are known disjoint under the pin. Unknown or inconsistent typing is reported separately. |
| G-02 | Inverse-functional designation or relation | Conditional SAME when two subject references share one established target/value under an applicable inverse-functional contract, scope and overlapping validity. Requires correctly bound subject and target; fallible assertions remain premises. |
| G-03 | Functional relation conflict | Conditional DISTINCT when one subject under co-reference would have two established distinct values of a relation limited to one at the same applicable time/scope. Different IRIs alone are not distinct values. |
| G-04 | Spatial incompatibility | Conditional DISTINCT for an applicable single bounded physical particular wholly located in two reliably disjoint regions at a necessarily common time. Overlap of uncertain possible intervals alone is insufficient. |
| G-05 | Existence incompatibility | Conditional contradiction when participation requires existence at a time reliably outside a complete, asserted existence boundary. First/last observation is not such a boundary. |
| G-06 | Irreflexive relation | Conditional DISTINCT if co-reference would turn an applicable established irreflexive relation (e.g., qualified proper parthood) into a self-relation. |
| G-07 | Change compatibility | Neutral compatibility when different values are allowed at different times. A value with immutable semantics is handled according to its own contract. |
| G-08 | Shared relational context | Supporting or opposing structural pattern from shared independently grounded anchors and compatible relation roles; no universal identity entailment. |
| G-09 | Historical continuity | Pattern of sequential observations with compatible temporal ordering and continuity of grounded relationships, processes or artifacts. A gap or non-overlap alone is neutral. |
| G-10 | Whole-process incompatibility | Conditional contradiction when two reliable assertions describe incompatible temporal extents of the same purported whole process; partial observations do not trigger this rule. |
| G-11 | Typed identity substitution | Under a hypothetical equality, propagate only supported equality-preserving constraints in a temporary graph to discover consequences. Do not persist those consequences as independent evidence of the hypothesis. |
| G-12 | Unknown or incomparable semantics | Return indeterminate/not-applicable when required semantics, scope, anchors or precision are missing; no positive or negative inference from the omission. |

G-02 is an abstract inference under a genuine inverse-functional premise, not a declaration that names, ordinary emails, account holders or any CCO property are inverse-functional. It also supports a positive, non-designator semantic proof: let A and B be purported bearers of the same independently grounded dependent particular Q. If the applicable semantics establish that Q has exactly one bearer at the relevant time, the two bearer references must co-refer under those premises. Formally, `bearerOf(A,Q) ∧ bearerOf(B,Q) ∧ uniqueBearer(Q,t) ⇒ A=B`, with both bearer assertions scoped to t. This is not agreement on a descriptive role type such as "analyst"; it is a claim about one numerically identical dependent particular and its unique bearer. The uniqueness premise must be justified by the foundational contract and the asserted type of Q, not invented from a field name. G-04 does not state that two different objects cannot overlap spatially. Physical exclusivity is typed and qualified. There is no universal speed-of-travel rule; a motion bound may only be used if supplied as an applicable non-domain-specific physical constraint with uncertainty and units, and is not required in this version.

## 4. Information model and canonical contracts

### 4.1 Logical graph layout

| Named graph or logical collection | Owner | Contents | Writes |
| --- | --- | --- | --- |
| Source graphs | Source systems | Original assertions | Never by ERS |
| Semantic observation graph | ERS | Normalized assertions, references, scope, mapping and source pointers | Versioned snapshots; original source untouched |
| Evidence graph | ERS | Hypotheses, evidence items, derivations, assessments, constraint checks | Append-only |
| Determination graph | ERS | Resolution acts, determinations and supersession events | Append-only; isolated by policy version |
| View graph | ERS | Derived shortcut edges, accepted clusters, reference status | Rebuildable for one policy and snapshot |
| Configuration/manifest | Caller or ERS | Pinned ontology, mapping, rule, policy, model and input snapshot versions | Immutable versions |

These are logical responsibilities, not a mandate for a graph database. A view is a materialization of determinations, never input evidence for those determinations. Downstream materialization of unconditional semantic equivalence is outside ERS and is not recommended for defeasible matches.

### 4.2 Required record contracts

| Record | Minimum fields |
| --- | --- |
| Reference | ID, source graph/node, designator or scoped reference key, intended referent type(s), context, validity interval or explicit unknown |
| Assertion/observation | ID, subject reference, semantic relation contract or opaque source predicate, object reference or typed value, polarity if supplied, applicable time and spatial scope or unknown, observation/transaction time, original source locator, mapping version |
| Semantic contract | ID/version, argument/type constraints, scope/qualification semantics, allowed inference rules, mapping provenance |
| Hypothesis | ID, canonical member reference set (two or more), origin(s), admissibility and reasons |
| Evidence item | ID, hypothesis, tier, kind, direction, status, rule/model version, premise IDs and ultimate source roots, dependence information, applicability, result and uncertainty; numerical weight/bounds only where meaningful |
| Assessment | ID, hypothesis, snapshot and version manifest, evidence IDs, proof/constraint outcomes, coverage report, optional statistical estimate and bounds, unresolved obligations |
| Policy | ID/version, admissible premise/trust criteria, authorized warrant patterns, optional thresholds, hold/adjudication rules, cluster closure policy, resource/coverage requirements |
| Determination | ID, hypothesis or pair, policy, assessment/justification references, state, basis, reason flags, snapshot, transaction time, supersession links |
| Retraction/supersession | ID, target, reason, effective transaction time, actor/source, replacement if any |
| Execution manifest | Input snapshot IDs/hashes, ontology/rule/mapping versions, model if used, policy, canonicalization version, deterministic budget and execution ID |

All intervals distinguish unknown from unbounded. At minimum the implementation supports exact instants, bounded intervals and unknown bounds. Boundary inclusivity, precision and reference frame SHALL be explicit; possible overlap and necessary overlap SHALL be distinguished for uncertain intervals. Spatial comparisons require compatible region semantics and frame; no inference from a text address alone.

An evidence derivation is a directed acyclic graph of rule applications rooted in source assertions or attributed adjudication records. Intermediate claims retain their ultimate roots; copied observations and multiple paths to the same claim cannot become new independent evidence. A hypothesis-local substitution is marked conditional and cannot serve as its own proof.

### 4.3 Example normalized input (JSON-LD)

The namespace and compact vocabulary below are illustrative ERS terms, not an ontology release. For readability the surrounding manifest, type assertions and validity records are omitted; production input follows §4.2.

```json
{
  "@context": {
    "ers": "https://example.org/ns/ers/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@graph": [
    {
      "@id": "ers:obs/a1",
      "@type": "ers:Observation",
      "ers:subject": {"@id": "ers:ref/a"},
      "ers:relationContract": {"@id": "ers:contract/participates-in"},
      "ers:object": {"@id": "ers:ref/process-x"},
      "ers:observedAt": {"@value": "2026-01-10T12:00:00Z", "@type": "xsd:dateTime"},
      "ers:sourceAssertion": {"@id": "urn:source:assertion:101"},
      "ers:mappingVersion": "mapping/1"
    },
    {
      "@id": "ers:obs/b1",
      "@type": "ers:Observation",
      "ers:subject": {"@id": "ers:ref/b"},
      "ers:relationContract": {"@id": "ers:contract/participates-in"},
      "ers:object": {"@id": "ers:ref/process-x"},
      "ers:observedAt": {"@value": "2026-03-10T12:00:00Z", "@type": "xsd:dateTime"},
      "ers:sourceAssertion": {"@id": "urn:source:assertion:202"},
      "ers:mappingVersion": "mapping/1"
    }
  ]
}
```

These observations supply a common process reference, not proof of one participant. The recorded observation times are not necessarily process participation times. The reference to process-x must be independently grounded before claiming a shared real-world process. An unknown participation interval cannot be manufactured from a timestamp of recording.

### 4.4 Example evidence and determination (JSON-LD)

```json
{
  "@context": {"ers": "https://example.org/ns/ers/"},
  "@graph": [
    {
      "@id": "ers:ev/301",
      "@type": "ers:EvidenceItem",
      "ers:hypothesis": {"@id": "ers:hyp/ab"},
      "ers:tier": "relational",
      "ers:kind": "structural-pattern",
      "ers:direction": "supports",
      "ers:status": "observed-pattern",
      "ers:rule": "G-08/0.2.0",
      "ers:premises": [{"@id": "ers:obs/a1"}, {"@id": "ers:obs/b1"}],
      "ers:sourceRoots": [{"@id": "urn:source:assertion:101"}, {"@id": "urn:source:assertion:202"}],
      "ers:dependenceGroup": "shared-process-x",
      "ers:result": "shared-grounded-anchor",
      "ers:uncertainty": "does-not-establish-participant-identity"
    },
    {
      "@id": "ers:det/417",
      "@type": "ers:Determination",
      "ers:hypothesis": {"@id": "ers:hyp/ab"},
      "ers:policy": {"@id": "ers:policy/strict/1"},
      "ers:assessment": {"@id": "ers:assessment/17"},
      "ers:state": "UNRESOLVED",
      "ers:reason": "INSUFFICIENT",
      "ers:basis": "none",
      "ers:supportedBy": [{"@id": "ers:ev/301"}],
      "ers:missing": "independent-positive-warrant",
      "ers:snapshot": {"@id": "ers:snapshot/1"},
      "ers:txTime": "2026-12-06T19:00:00Z"
    }
  ]
}
```

This evidence example assumes process-x was independently grounded; otherwise its status would be indeterminate. A numerical score is intentionally absent. A SAME determination may generate `ers:coRefersWith` in the policy's view graph with a separate derived-from record; the shortcut is never asserted as unconditional identity.

## 5. Multi-tier reasoning and formal warrant semantics

### 5.1 Three peer tiers; one cross-cutting constraint system

```mermaid
flowchart TD
    I[Versioned semantic observations] --> C[Candidate hypotheses]
    C --> D[Tier 1: Descriptive]
    C --> R[Tier 2: Relational]
    C --> T[Tier 3: Spatiotemporal]
    D --> E[Typed evidence and proof graph]
    R --> E
    T --> E
    O[Foundational contracts and generic inference rules] --> D
    O --> R
    O --> T
    O --> K[Cluster consistency checks]
    E --> A[Policy-independent assessment]
    A --> W[Policy warrant evaluation]
    W --> K
    K --> F[Versioned determinations]
    F --> V[Rebuildable policy view]
```

The tiers are not mandatory stages, confidence rankings or escalation bands. They may execute independently or iteratively over a pinned snapshot. The policy engine is the only component that turns an assessment into a determination. A hypothesis can be resolved using a single sufficient proof, a governed combination of semantic patterns, or optional calibrated statistical evidence. No tier is required to manufacture evidence when the graph lacks it.

### 5.2 Tier 1 — Descriptive reasoning

**Question:** What do observations assert about the purported particular?

Inputs include typed designators, qualities, measured values, bearable roles, comparable descriptions and scoped identifier declarations. The evaluator normalizes comparable values only where normalization preserves relevant meaning; retains original values; evaluates agreement, disagreement, precision, temporal applicability and scheme semantics; and emits typed evidence.

| Operation | Generic semantics | Example boundary |
| --- | --- | --- |
| Value comparison | Exact, range, or declared comparable value matching | Same measured length is not same object |
| Designator comparison | Same normalized designator in a declared scope | Same name is weak or uncalibrated evidence, not a key |
| Identifier constraint | G-02/G-03 with declared cardinality and scope | Different account IDs identify different accounts only under applicable premises, not different holders |
| Change evaluation | G-07, based on changeability and time | A changed mutable value is not contradiction merely because values differ |

Approximate string/embedding similarity may generate candidates or descriptive patterns. An uncalibrated similarity value is not a posterior probability. Derived strings do not create independent corroboration.

### 5.3 Tier 2 — Relational reasoning

**Question:** How are the purported particulars situated in a network of other particulars and processes?

The evaluator SHALL compare typed, directed, scoped relations rather than undifferentiated graph adjacency. It SHALL distinguish an identical source token from an established shared referent. A common anchor is usable as grounded evidence only if its reference is unambiguously shared under an admitted scoped designation or its co-reference is supported by an independent, traceable derivation. Unresolved anchors may be considered tentative patterns but not established shared particulars.

For reference r, define its normalized relational neighborhood N(r) as tuples `(contract, direction, anchor, valid-scope, source-roots)`. For a hypothesis H, compare tuples or bounded typed paths whose contracts, directions and scopes are compatible. Output the matched subgraph, the correspondence of anchors, unmatched observations (not automatically contradictions), and evidence dependency information.

| Mechanism | Result |
| --- | --- |
| Grounded shared anchor | Pattern: both reference histories relate to one established particular |
| Typed path correspondence | Pattern: compatible chains of relations; paths and premises retained |
| Functional/inverse-functional relation | Conditional entailment or exclusion under applicable cardinality semantics |
| Irreflexive relation | Conditional exclusion if identity would produce a prohibited self-relation |
| Unresolved anchor | Indeterminate or tentative evidence, not established correspondence |

Path depth and graph traversal budget are explicit deterministic configuration. Multiple paths to the same source evidence do not independently corroborate identity. Similarity of graph topology, degree or adjacency alone is not identity. Cyclic structures cannot prove their own correspondence through mutually assumed matches; joint inference may generate a hypothesis but requires independent warrant.

### 5.4 Tier 3 — Spatiotemporal reasoning

**Question:** Can the observations be part of the history of one particular, and do they supply positive continuity evidence?

The evaluator SHALL distinguish observation time, assertion validity, existence interval, participation interval, whole-process extent and transaction time. It SHALL compare regions and times using explicit semantics, not application field names. It SHALL support event ordering, overlap/disjointness, interval containment, and applicable physical-presence constraints. Where data supports it, the evaluator builds an ordered history of qualified observations and relationships for each reference.

For a reference r, history H(r) is a partially ordered collection of observations `(event or state, referent, relation, temporal scope, spatial scope, roots)`. The partial order contains only supported ordering relations. For a candidate co-reference, construct the union history under the hypothesis-local substitution, retaining all original assertions and uncertainties. Evaluate:

1. **Compatibility:** whether any supported generic constraint is contradicted; no contradiction is neutral.
2. **Continuity:** whether grounded relationships, process participation or other state trajectories provide positive correspondence across observations. G-09 records the specific continuity anchors and the observed order; it is not a universal probability or a proof.
3. **Exclusion:** whether accepted premises conditionally entail non-co-reference, e.g., G-04 or G-06; a contradiction involving unreliable observations is a contest, not an infallible fact.
4. **Coverage:** which temporal/spatial comparisons were not possible and why; an observation gap remains an observation gap.

| Observation pattern | Generic interpretation |
| --- | --- |
| A observed until t1; B observed from t2; t1 precedes t2 | Compatible sequence only; not positive identity evidence by itself |
| Ordered observations linked to the same independently grounded process/artifact | Historical continuity pattern, subject to alternative participants or holders |
| A and B observed simultaneously | Not intrinsically contradictory; one entity can participate in multiple processes |
| Reliable whole physical presence in disjoint regions at a necessarily common time | Conditional exclusion for an applicable bounded physical particular |
| Two observations refer to different temporal parts of a process | Not grounds for rejecting common whole-process identity |
| A virtual interaction names a physical place | No physical-presence inference unless the relation explicitly establishes it |

No domain lifecycle explanation (rehire, migration, replacement, contractor conversion) is required or inferred by the core. The evaluator can compare histories without deciding the cause of the observed sequence.

### 5.5 Evidence algebra and heterogeneous assessment

For candidate hypothesis h, let S be the finite pinned assertion snapshot, K the generic contract and rule set, and E(h) the evidence DAG derived from S and K. Assessments distinguish:

- **Conditional positive entailment (Q+):** a finite proof of h from stated premises and applicable generic semantics.
- **Conditional negative entailment (Q−):** a finite proof that h cannot hold if stated premises are true.
- **Observed patterns (F):** descriptive, relational and historical correspondences or opposition, including applicability and dependence; these are defeasible and may admit multiple explanations.
- **Compatibility and coverage (U):** checks without contradiction and explicit unavailable checks. Compatibility does not belong to Q+ or constitute a positive pattern merely by itself.
- **Optional statistical assessment (B):** prior, weights, posterior bounds and calibration scope if a suitable model is supplied.

A proof may use a hypothetical equality to derive a contradiction and thereby support non-co-reference. For that use, the contradiction must depend essentially on the proposed equality: a contradictory set already present in the original premises without the substitution is not a proof of non-co-reference. The derivation shall identify the conflicting assertions, demonstrate the equality-dependent step, and reject a proof whose selected premises already contain the same contradiction independently of the hypothesis. Internal source inconsistency is separately recorded as a contest or data-quality issue. A proof may not use h as an unproven premise to establish h. Logical validity and reliability of premises are separate. In particular, conflicting source assertions can yield both Q+ and Q−. ERS SHALL retain both; it SHALL NOT apply unrestricted logical explosion. Reasoning is restricted to named rules and attributed premises; inconsistent data do not authorize arbitrary conclusions.

### 5.6 Policy and direct warrant evaluation

A policy p is a versioned, declarative contract over the generic evidence vocabulary; it SHALL NOT invoke mandatory application-specific predicates, named enterprises, business lifecycle rules or domain-specific matching algorithms. It defines admissible premise classes/trust criteria, allowed proof rules, generic qualitative warrant predicates if any, statistical thresholds if a compatible model is provided, coverage obligations, treatment of unresolved/contested premises, adjudication permissions and closure rules. Trust and authorization are policy decisions, not ontology axioms. No policy can turn absence of evidence into positive identity or authorize a known unresolved contradiction as if it were absent.

For each admissible evaluated pair e = {a,b}, compute the following booleans from its assessment and p:

- `pos(e,p)`: at least one authorized positive warrant exists (admitted proof, enabled qualitative predicate, calibrated lower-bound acceptance, or valid SAME adjudication).
- `neg(e,p)`: at least one authorized distinctness ground exists (admitted negative entailment, explicitly authorized calibrated opposition if enabled, or valid DISTINCT adjudication).
- `opp(e,p)`: material contrary evidence meets the policy's contest threshold or contradicts premises needed by a positive warrant. All applicable established semantic contradictions are surfaced; policy determines whether premises are sufficiently reliable for exclusion or instead require contest. A rejected positive premise cannot itself supply a warrant.
- `hold(e,p)`: a valid HOLD or unresolved adjudication conflict prevents acceptance for this pair.
- `complete(e,p)`: the policy's required checks for accepting the pair have been executed within budget, including admissibility. Missing facts under open-world semantics are distinguishable from skipped computation.

These are distinct from the assessment itself. A pair may have both pos and neg. Conflicting active adjudications are retained as contested unless one is explicitly superseded; HOLD is not a source assertion of non-identity.

**Reference policies (proposed):**

| Policy | Positive warrant | Negative warrant | Role |
| --- | --- | --- | --- |
| `strict/1` | Admitted G-02 or other valid positive proof with sufficiently trusted premises; authorized adjudication if enabled | Admitted G-03/G-04/G-06/G-10 or other valid exclusion; authorized adjudication | Deterministic, conservative, requires no statistical model |
| `semantic-exploratory/1` | Same proof route; optional explicitly ratified qualitative predicate over independent, grounded descriptive and relational/historical evidence | Same exclusion route; material opposition blocks acceptance | Demonstrates domain-independent defeasible warrant, not probability |
| `calibrated/1` | Same proof route plus optional compatible calibrated posterior lower bound | Same exclusion route; optional contrary-probability rule subject to separate ratification | Where independently labeled data justify a model |

The default executable acceptance route is strict. A generic qualitative template is defined below, but its sufficiency is **not established by this specification** and it SHALL remain disabled until ratified for an intended use. This avoids replacing arbitrary numerical weights with arbitrary semantic rules.

#### Illustrative qualitative warrant template QW-1

For an explicitly scoped low-consequence purpose, a policy MAY authorize a positive warrant if all of the following hold:

1. A positive descriptive correspondence of the intended referent is admitted, not merely an agreement of its carrier or record.
2. At least one grounded shared relational anchor and a positive historical continuity pattern are present; the historical evidence includes more than non-overlapping observation dates.
3. At least two independently rooted evidence groups contribute; a single relationship repeated as a structural and historical pattern is not two independent groups. Independence must be justified or conservatively treated as unknown. Multiple independent sources may still share a common upstream origin.
4. No admitted alternative-identity exclusion, material conflict, unresolved anchor needed for the warrant, HOLD or unexecuted mandatory consistency check exists.
5. The policy states what competing distinct-entity explanations remain, why this pattern is acceptable for its use, and how false merges will be evaluated. The decision records the unmet possibilities rather than claiming those explanations have been eliminated.

QW-1 is a policy rule for defeasible acceptance, not a logically sufficient identity criterion or a claim that a particular number of observations establishes identity. An evaluation harness MAY enable it on synthetic examples to test the mechanics. No default production threshold or empirical reliability is asserted. With no ratified qualitative policy, no proof and no calibrated model, the service legitimately returns UNRESOLVED. The aim is not to force resolution of impoverished inputs.

### 5.7 Cluster consistency and formal state function

Let R be the finite set of references in scope; all unordered pairs are understood to have distinct reference IDs. Hypothesis origins carry no warrant. Define an accept proposal graph with edge set:

`E(p) = { e | admissible(e) and pos(e,p) and not neg(e,p) and not opp(e,p) and not hold(e,p) and complete(e,p) }`.

Let X(p) contain pairs with admissible authorized negative warrants, including ones not considered by candidate blocking. A pair with both pos and neg, an adjudication conflict or material unresolved contradictory grounds has a direct contest flag. The graph construction alone does not accept a component.

For each connected component K of E(p), create a temporary hypothesis that all references in K co-refer and evaluate all applicable generic constraints over its combined observations, including those involving three or more references. This consistency pass SHALL inspect all required pairs or use a logically equivalent complete check over the same scope; it may not rely solely on the candidate pairs previously scored. The pass SHALL also inspect HOLD and direct contest flags for all pairs in K and evaluate contradictions discoverable through hypothesis-local semantic closure. New cross-reference proof or opposition discovered by the pass is assessed under the same policy; any admitted pairwise negative ground is retained for state computation. Hypothesis-only contradictions that cannot be attributed to one pair are recorded at cluster level. Each candidate component is processed against the original pinned inputs; closure-generated determinations never become new independent positive warrants.

A component is accepted only if:

- Every pair is type-admissible for co-reference; no pair in X(p), no material opposition/contest flag and no HOLD exists within it.
- Every required semantic check completed and the merged-history constraints expose no material contradiction under policy.
- The policy authorizes closure for the component and every edge used in its connecting justification is independently warranted. Closure may be disabled for defeasible edges. If closure is disabled for a class of edge, an accepted cluster still requires authorized warrant for each member pair, rather than outputting non-transitive SAME edges.
- A closure certificate identifies the component, spanning justifications, constraint scope, coverage, rule/policy versions, and any unobserved facts. Absence of contradiction is only a coherence condition, not a warrant for adding an edge.

If any obligation fails, quarantine the entire proposed component (no SAME inside it). The first implementation uses whole-component quarantine to avoid order-dependent greedy repair. It MAY propose alternative partitions for investigation; they are not determinations. Singleton references remain as singleton view groups but are not declared distinct from other singletons merely because they are separate.

Let `[a]p` denote the accepted component containing a, or `{a}` if none is accepted. Define projected negative grounds between accepted components when at least one direct negative ground crosses them. A projected ground is usable only if the base pair is not directly contested and no conflicting positive claim or HOLD on any pair between those components calls that projected ground into question. If such a conflict exists, mark the whole component-pair relation contested (or held if HOLD is the sole conflict), and do not propagate DISTINCT selectively. This preserves closure under accepted SAME without bypassing a contest. Negative grounds do not compose transitively with other negative grounds.

State evaluation, in priority order:

1. If an input pair is inadmissible or type-undetermined, return UNRESOLVED with the corresponding reason. Do not issue SAME/DISTINCT on ill-typed comparisons. Where a projected relation would conflict with this typing, suppress its DISTINCT projection across the entire component pair and record the blocked obligation.
2. If a and b belong to one accepted non-singleton component, return SAME with direct or closure justification.
3. If the component-pair relation is contested/held, return UNRESOLVED with CONTESTED or HELD, retaining all grounds. A direct contested/held pair cannot be bypassed by another path.
4. If an unopposed authorized negative ground exists for the pair or is projectable between the two accepted components, return DISTINCT with direct or closure justification. This permits an unopposed explicit exclusion inside a quarantined proposal (e.g., A–C) while other edges remain contested.
5. Otherwise return UNRESOLVED. Primary reason priority: CONTESTED (material conflict or quarantined for contradiction), HELD (hold/quarantine due solely to hold), CHECK_INCOMPLETE (required computation or closure authorization incomplete), INSUFFICIENT (assessed, no sufficient warrant), NOT_EVALUATED (not assessed and no closure/exclusion). Keep additional flags and distinguish a hypothesis that lacks facts from one not processed.

An unevaluated pair may be SAME or DISTINCT by authorized closure or a generic constraint discovered during the mandatory consistency pass. Candidate omission alone is never negative evidence. A HOLD prevents determinations for the held pair until lifted, including via closure; its use may quarantine connected proposals. The conservative cluster-pair projection rule is intentionally stricter than the predecessor.

#### Formal properties required

- **P-1.** SAME is symmetric and transitive for distinct reference IDs within a pinned policy/snapshot; reflexive self-identity is not emitted as an ER determination.
- **P-2.** No pair has both SAME and DISTINCT; exactly one state is reported for each query pair.
- **P-3.** DISTINCT is symmetric and substitutive under SAME in a view: if SAME(a,a′) and DISTINCT(a′,b), then DISTINCT(a,b) (for distinct reference IDs). The component-pair suppression rule enforces uniformity.
- **P-4.** States are a function of the pinned snapshot, semantics, evaluation coverage, model (if any), adjudication set and policy. Arrival and enumeration order are irrelevant; resource budgets select work canonically, not by wall-clock timing.
- **P-5.** Retraction triggers complete recomputation in reference mode; no surviving determination may depend on a withdrawn premise. Locality optimizations must account for dependency closure, not just endpoints of one comparison.
- **P-6.** No source assertion, copied observation or inference dependent on a hypothesis may be counted as independent confirmation of that hypothesis.
- **P-7.** No accepted cluster contains an unresolved applicable material semantic contradiction, an active HOLD or unexecuted required consistency check.
- **P-8.** Semantic-equivalence invariance: renaming application-specific symbols and reference IDs consistently preserves outcomes up to the same renaming for exhaustive evaluation and equivalent coverage.

These properties are specification obligations, not proven implementation results. A stricter policy need not refine a looser view because proposals and quarantines may differ. A cluster certificate is not a calibrated probability of whole-cluster identity. Pairwise probabilities do not automatically compose through closure.

### 5.8 Reference pseudocode

```text
resolve(snapshot, config, policy):
    validate_pins_and_normalized_contracts(snapshot, config, policy)
    observations = canonicalize(snapshot)
    candidates = generate_candidates(observations, config)
    evidence = derive_generic_evidence(observations, candidates, config)
    assessments = assess(evidence, optional_model=config.model)
    direct = evaluate_policy(assessments, policy, active_adjudications)
    # Blocking limits positive discovery; required constraints are not skipped.
    direct = add_applicable_exclusion_and_hold_checks(direct, observations)
    proposals = connected_components(authorized_direct_accept_edges(direct))
    checks = evaluate_combined_histories_and_constraints(proposals, observations,
                                                         config, policy)
    direct = retain_new_negative_or_contest_grounds(direct, checks)
    accepted = accept_only_certified_components(proposals, checks, direct, policy)
    component_relations = project_unopposed_negative_grounds(accepted, direct)
    states = derive_states(accepted, component_relations, direct, checks)
    return assessments, states, certificates, explainable_view(states)
```

The pseudocode defines logical responsibilities, not API code. All constraint derivations that can affect acceptance or projection must be stable before publication. If an implementation discovers new relevant grounds while evaluating a proposed component, it checks the proposal against the complete accumulated grounds before acceptance; unresolved work yields CHECK_INCOMPLETE. The conservative full-recomputation reference implementation is required before introducing incremental approximations.

## 6. Statistical evidence, provenance and uncertainty

### 6.1 Optional probabilistic evaluator

Retain the predecessor's Fellegi–Sunter-style evidence model as a pluggable capability, not the foundation of semantic validity. For feature outcome v in a declared comparison population:

`w(f,v) = log2(m(f,v)/u(f,v))`

where m and u are the probabilities of the outcome among genuinely co-referring and non-co-referring pairs, respectively. With conditional dependence modeled, `W = sum(group weights)` and `posterior log-odds = prior log-odds + W`. Posterior probability is `1/(1+2^(-log-odds))`. Probabilities and their uncertainty are meaningful only for a compatible, independently evaluated population/model. Generic patterns from any tier may be inputs to an optional calibrated model.

No model configured: no numeric posterior is returned. The semantic tiers, proof route, consistency checks, adjudication route if authorized and UNRESOLVED remain fully functional. A model supplied without compatible calibration is unavailable, not silently treated as a valid probability estimator.

### 6.2 Dependence and lineage

Evidence dependence is not a property of the tier. Descriptive, relational and historical evidence may be derived from the same assertion or latent cause. The evaluator records dependency groups, original source roots, derivation DAGs and known shared upstream provenance. Exact duplicate derivations are deduplicated. In a statistical model, correlated features are jointly evaluated or modeled conditionally; a group contributes one joint weight. Adding a genuinely informative correlated feature can change a joint weight, while repeating a deterministically derived feature cannot create independent weight. Cross-group independence must be justified or modeled conservatively; declaring two groups does not establish independence.

Missing information contributes no agreement/disagreement evidence by default. An observed missingness mechanism is only usable under a separately validated observation model; it is not a default negative fact. When a joint group contains missing values, the model marginalizes or uses a calibrated partial-outcome table, rather than setting the entire group to zero regardless of other valid information.

### 6.3 Prior regimes

| Regime | Prior and scoring |
| --- | --- |
| Full-space | Prior estimated over the admissible comparison population; score features consistently with that population; blocking skips comparisons only |
| Candidate-space | Prior conditional on a pinned candidate-selection mechanism; score the remaining variation conditional on selection; do not count selection evidence twice |

Regimes must not be mixed. A candidate-space model may condition on the union of multiple blocking mechanisms only if calibrated on that union. The number of strategies surfacing a pair is not independent evidence. Exhaustive mode is the reference for small fixtures and feasible populations. Collision probability among distinct pairs, probability of any population collision and posterior identity probability are distinct quantities.

### 6.4 Identifier schemes

Scope, intended referent type, cardinality, issuing authority, reuse rule, assignment interval, source reliability and estimated error rate (when available) are separate metadata. An undeclared scheme is an ordinary descriptive feature. A functional/inverse-functional declaration supplies a conditional semantic constraint under admitted premises, not an infallible identity assertion. Contradictory or unreliable scheme data may be contested. No infinite weight is permitted in the statistical model; where error bounds cannot support a finite estimate, use a semantic assessment or unknown rather than a fabricated weight. A scheme that is inverse-functional only within a validity window must not justify identity from disjoint windows.

### 6.5 Uncertainty and evidence admissibility

- Separate uncertainty of source claims, mapping, identity of anchor references, precision of time/space, inference applicability, statistical estimation and completeness of evaluation.
- Every numeric estimate includes stated bounds, model version, population and interval method. Acceptance uses conservative posterior lower bounds including prior uncertainty; opposition uses the relevant upper bound. No conversion of proof validity into 100% empirical confidence.
- Raw source assertions and explicitly attributed external observations/adjudications are roots. A derived claim cites its premises and roots. Profiles, views, and determinations cannot be independent evidence. A prior determination may be referenced as a conditional computational dependency for a grounded anchor only if its original policy-independent evidence and justification are expanded, still valid under the current scope, and acyclic with respect to the target hypothesis; the determination itself supplies no new support. The assessment retains the anchor proof or dependency as a conditional claim; the current policy must independently admit its grounds. A SAME under a different policy does not automatically ground an anchor under the present one.
- AI extraction must cite source content and mapping semantics. AI suggestion, origin, model confidence or reviewer status carries no inherent weight. AI is optional; an AI-generated conclusion cannot override the warrant engine.
- Alternative hypotheses (one persistent particular, multiple distinct particulars, mistaken designation, incomplete observations) are represented as possibilities, not domain-specific stories. The service must not conclude identity just because one history is imaginable.

## 7. Components, operations and execution contract

### 7.1 Logical components

| Component | Responsibility | Output / authority |
| --- | --- | --- |
| Semantic input adapter | Validate and normalize mapped, source-attributed observations | Canonical snapshot; no identity decisions |
| Contract and inference engine | Select foundational semantics, perform bounded typed inference | Applicability, derivations, constraints; no determinations |
| Admissibility gate | Evaluate intended referent types and ambiguity | Admissible, inadmissible or undetermined |
| Candidate generator | Exhaustive or generic semantic blocking/retrieval | Hypotheses; omission is not non-identity |
| Descriptive evaluator | Values, designators, qualities, scheme semantics | Tier 1 evidence |
| Relational evaluator | Grounded anchors, typed paths and constraint relations | Tier 2 evidence |
| Spatiotemporal evaluator | Qualified histories, continuity and incompatibility | Tier 3 evidence |
| Evidence assembler | Deduplicate derivations, track dependency and coverage | Policy-independent assessment |
| Statistical adapter (optional) | Evaluate compatible supplied calibration | Bounded statistical evidence |
| Warrant engine | Apply versioned policy to evidence and attributed adjudications | Direct positive/negative/contest/hold proposals |
| Cluster consistency evaluator | Check union histories and required constraints | Closure certificates or quarantine reasons |
| Determination engine | Apply §5.7 state semantics | SAME, DISTINCT, UNRESOLVED |
| View builder | Generate policy-specific shortcut and cluster views | Rebuildable projection |
| Evaluation harness | Run fixtures and independently labeled benchmarks | Quality metrics and coverage reports, not identity decisions |

Adjudication and human investigation may be external interfaces. The core consumes explicit attributed outcomes. Source extraction and profile assembly are integration/downstream responsibilities. Components are logical responsibilities; multiple responsibilities may be implemented in one pure function. A source-specific plugin may translate inputs but shall not supply required application-specific identity decision code.

### 7.2 Operations

| Operation | Inputs | Result |
| --- | --- | --- |
| `register` | Mapped JSON-LD graph, source identifiers, mapping/version manifest | Validated semantic snapshot and diagnostics |
| `propose` | References or set scope, origin, candidate configuration | Canonical hypotheses and candidate provenance |
| `assess` | Hypothesis or hypothesis set, snapshot, semantic configuration, optional model | Typed evidence, proof DAG, coverage and optional scores |
| `determine` | Scope, pinned snapshot/assessments, policy, adjudication snapshot | States, justifications, closure certificates, proposed append events |
| `adjudicate` | Pair, SAME/DISTINCT/HOLD, authority, rationale, premise references, version | Attributed adjudication event to be evaluated under policy |
| `retract` | Assertion, evidence, mapping, model or adjudication target and reason | Retraction/supersession event; reference-mode recomputation |
| `explain` | Pair, policy, snapshot or as-of transaction time | State, reason, proof/pattern grounds, uncertainty, dependency and missing checks |
| `view` | Policy, snapshot or transaction time | Accepted partition plus non-identity/uncertainty query capability; shortcut edges |
| `diff` | Two policy versions or snapshots | State transitions and causal changes in grounds |
| `evaluate` | Benchmark, configuration and policy | Per-tier, end-to-end and cluster metrics with limitations |

Operations describe pure computational contracts where possible. Persistence of returned events, as-of retrieval, access control and workflow are adapters. A run never edits its input snapshot. Transaction timestamps and execution identifiers are provided in the input manifest, not derived from wall-clock time inside computation. A local invocation is sufficient to execute the core; network or external services may enrich future input but are not prerequisites.

### 7.3 Reference execution and determinism

The reference mode runs exhaustive candidate enumeration over a finite supplied scope and executes required semantic checks deterministically. Graph traversal and inference use pinned bounded rule sets with documented termination, canonical pair/reference ordering and explicit coverage reports. Unknown or unsupported semantics do not require contacting a registry; report them in output. Resource limits are counts of deterministic work units rather than elapsed time. If budget is exhausted, do not silently label unevaluated cases distinct or accept components lacking required checks.

JSON-LD parsing, context expansion and canonicalization must use pinned local context documents. Remote context resolution is not required by the core. Blank nodes, datatype normalization, duplicate assertions and canonical snapshot hashing require an explicit deterministic strategy (OI-6). Runtime parity is evaluated using equivalent canonical inputs and normalized outputs; host-specific paths or clocks cannot affect determination semantics. Batch, incremental, graph-store and distributed implementations MAY be added if their reference-equivalence is demonstrated.

### 7.4 Candidate generation and coverage

Candidate generation MAY use exact normalized descriptors, compatible types, shared typed anchors, bounded path similarity, temporal windows or optional vector/AI suggestions. Blocking strategies may be combined by set union; evidence is evaluated after deduplication. A candidate generator never establishes DISTINCT, SAME or source completeness. Required cluster constraints remain in scope even when a pair was excluded by blocking. Report candidate coverage and comparison reduction against independently labeled or exhaustive fixtures. No temporal window is universally exclusionary: a persistent particular can reappear after a long gap.

## 8. Normative requirements and falsifying fixtures

All requirements remain PROPOSED. Each fixture defines a specific observation that would falsify conformance; executable fixture data and test results are not delivered with this document. Unless stated otherwise, fixtures use pinned synthetic source assertions and policies admitting their explicitly named premises. Absence of premises is not a default admission. Tests of semantic proof distinguish conditional entailment from policy acceptance.

### 8.1 Integrity, typing and references (retained/revised IDs)

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-01 | ERS SHALL NOT modify source assertions. | Source snapshot digest changes after resolution and retraction. |
| ERS-R-02 | ERS SHALL NOT write `owl:sameAs`; `ers:coRefersWith` SHALL appear only in derived policy views. | Query all ERS outputs; an unconditional identity assertion or a shortcut outside a view appears. |
| ERS-R-03 | Every shortcut SHALL point to an in-force SAME determination for its exact policy and snapshot. | Rebuild the view; edge set changes or an edge lacks its determination. |
| ERS-R-04 | A known disjoint-type comparison SHALL be inadmissible and SHALL NOT receive a positive or negative identity determination. | Person and account share descriptive values; either receives SAME or DISTINCT rather than UNRESOLVED/INADMISSIBLE. |
| ERS-R-05 | Reusable designators SHALL carry explicit assignment scope; agreement SHALL NOT establish identity across non-overlapping assignment intervals without other warrant. | A reused identifier assigned in separate intervals produces SAME on identifier agreement alone. |
| ERS-R-06 | Value disagreement SHALL be interpreted using its semantic changeability, referent and time scope. | Different mutable values at disjoint times are declared contradictory solely because they differ; or incompatible fixed values are dismissed solely because times differ. |

### 8.2 Evidence, uncertainty and optional statistics

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-07 | Missing data SHALL NOT constitute disagreement without a separately validated observation model. | Remove one value; the default evaluator creates new contrary evidence from the omission. |
| ERS-R-08 | Statistical dependence groups SHALL contribute joint or conditional weights without duplicate information counting. | Add an exact derivative of an existing feature; joint weight increases without any new information. An informative additional outcome is not prohibited. |
| ERS-R-09 | Candidate discovery route or multiplicity SHALL NOT independently add evidence. | Identical candidate/model/selection regime yields different assessments solely because the same pair was emitted several times. |
| ERS-R-10 | Statistical configuration SHALL NOT mix prior regimes. | A model uses a candidate-space prior and an unconditional likelihood for the same selection evidence without correcting conditioning. |
| ERS-R-11 | Derived profiles, views and determinations SHALL NOT serve as independent evidence. | Re-ingest a profile containing its own source assertions; the target hypothesis receives additional independent support. |
| ERS-R-12 | An undeclared identifier scheme SHALL NOT supply a functional or inverse-functional identity ground. | Different undeclared identifier values produce DISTINCT solely from their inequality. |
| ERS-R-13 | Numeric weights SHALL be finite and bounded where asserted. | Unverified identifier agreement generates infinite or unsupported unbounded weight. |
| ERS-R-14 | Statistical acceptance SHALL test the conservative posterior lower bound, including prior uncertainty. | Point posterior passes threshold, lower bound fails, and SAME is attributed to statistics alone. |
| ERS-R-15 | AI origin SHALL NOT confer warrant; extracted evidence SHALL be attributed to source content. | Unsupported AI proposal gains positive warrant solely from origin or confidence; ungrounded extraction is admitted. |
| ERS-R-16 | The required core SHALL operate without an AI model. | Disable all AI adapters; a required core semantic fixture fails to execute. |

### 8.3 Determination and history

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-17 | A pair without assessment, authorized closure or an established distinctness ground SHALL be UNRESOLVED/NOT_EVALUATED. | Blocking omits a pair and it is declared DISTINCT solely because it is omitted. |
| ERS-R-18 | DISTINCT SHALL require an admitted positive ground for non-co-reference, not low similarity or absent support. | Dissimilar descriptions alone, without a policy-authorized exclusion or calibrated opposition, produce DISTINCT. |
| ERS-R-19 | Every policy view SHALL satisfy P-1 through P-3. | Property test generates a pair that is both SAME and DISTINCT, a non-transitive SAME relation or a DISTINCT propagation inconsistency. |
| ERS-R-20 | A component with an admitted internal distinctness ground SHALL be quarantined. | A–B and B–C have positive warrants; A–C has an unopposed admitted exclusion. Any internal SAME falsifies; A–C remains DISTINCT unless contested. |
| ERS-R-21 | A component with material unresolved contrary evidence SHALL NOT be accepted. | A–C has material calibrated opposition but no authorized negative ground; an accepted A–B–C cluster falsifies. |
| ERS-R-22 | Closure SHALL require independent connecting warrants and a completed cluster certificate; missing direct positive evidence alone SHALL NOT prohibit authorized proof closure. | A–B, B–C have independently grounded warrants, and policy enables certified closure; A–C is not directly evaluated. Failure to produce A–C SAME after all checks pass falsifies. Conversely, absent certificate or an internal hold must prevent SAME. |
| ERS-R-23 | Outcomes SHALL be independent of ingestion, traversal and evaluation order for equivalent pinned inputs and coverage. | Shuffle canonical-equivalent observations; states differ. |
| ERS-R-24 | Determinations SHALL cite exactly one policy version; assessments SHALL be policy-independent. | Change only the acceptance policy; an existing assessment is overwritten or a determination lacks a policy reference. |
| ERS-R-25 | Every SAME and DISTINCT determination SHALL have a replayable justification, including closure scope where applicable. | Replay pinned premises, rules, policy and certificate; the stated conclusion cannot be reproduced. |
| ERS-R-26 | Retraction SHALL trigger reference-mode recomputation and withdrawal of unsupported determinations. | Retract the sole independent support for B–C; an A–C closure determination persists without alternative support. |
| ERS-R-27 | Determination and evidence history SHALL be append-only and queryable by transaction time. | Earlier state cannot be reproduced after a superseding event. |
| ERS-R-28 | Adjudications SHALL be attributed, scoped, and policy-evaluated; an active HOLD or unresolved adjudication conflict SHALL prevent bypass through closure. | Hold A–C while A–B and B–C are warranted; A–C becomes SAME. Or an adjudicated SAME silently overrides an admitted exclusion. |
| ERS-R-29 | Explanation SHALL distinguish missing facts, incomplete computation, conflicting grounds, inadmissibility, and hold conditions. | A query with skipped constraints returns only a numeric score or claims that no contradictions exist. |

### 8.4 Domain independence and semantic input

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-30 | The same core SHALL resolve across supported foundational categories without application-specific matching rules, training, or lifecycle models. | Run person, material-object and process fixtures using the same core binary and foundational contracts; any requires an employment, shipping or equipment rule. |
| ERS-R-31 | Unsupported or missing semantic mappings SHALL remain explicit and SHALL NOT be inferred from application field labels alone. | Rename an opaque predicate to `locatedAt`; physical presence is inferred without a mapping. |
| ERS-R-32 | Semantic-equivalent input renaming SHALL preserve outcomes under exhaustive equivalent evaluation. | Rename all application symbols and IDs consistently, preserving contracts and structure; corresponding results change. |
| ERS-R-33 | The required computation SHALL be executable locally without external infrastructure or a statistical model. | Disconnect network and disable model, database and services; a required semantic fixture cannot complete. |
| ERS-R-34 | Ambiguous or unknown intended referent type SHALL be reported as TYPE_UNDETERMINED, not converted to non-identity. | Compare ambiguously typed account/holder references; a definitive identity state is emitted without admissibility. |

### 8.5 Descriptive, relational and spatiotemporal evidence

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-35 | All three semantic tiers SHALL emit typed evidence and distinguish positive support, opposition, neutral compatibility and unknown. | A time gap or a shared non-exclusive property is emitted as a necessary identity entailment. |
| ERS-R-36 | Relational evidence SHALL preserve relation semantics, direction, scope and anchor grounding. | Two unresolved anchor references with the same display name are treated as an established shared particular. |
| ERS-R-37 | Hypothesis-dependent inference SHALL NOT provide circular independent support. | A=B is assumed to ground X=Y, and X=Y is used as the only warrant for A=B; SAME is emitted. |
| ERS-R-38 | Applicable functional, inverse-functional and irreflexive constraints SHALL support conditional semantic inference without requiring numerical weights. | Trusted exclusive relation premises entail a conclusion, but evaluator reports that a trained model is mandatory. |
| ERS-R-39 | Spatial exclusion SHALL require applicable whole-presence semantics, a necessarily common time and grounded disjoint spatial regions. | Two virtual meetings in different cities, partial presence or merely possibly overlapping uncertain intervals produce automatic DISTINCT. |
| ERS-R-40 | Observation, participation, existence, whole-process and transaction intervals SHALL remain distinct. | The last observed timestamp is treated as the end of existence without an explicit premise. |
| ERS-R-41 | Sequential non-overlapping observations alone SHALL NOT be sufficient positive warrant. | Two unrelated synthetic particulars with the same label have non-overlapping logs and are automatically resolved on those grounds alone. |
| ERS-R-42 | Historical continuity evidence SHALL identify concrete grounded continuity anchors and their temporal relationships. | An evaluator emits a positive continuity pattern from only a date gap and provides no anchor or relation. |
| ERS-R-43 | Inferences concerning a whole process SHALL distinguish whole-process observations from temporal parts. | Disjoint observations of two stages of one process are treated as conflicting whole-process extents. |
| ERS-R-44 | Compatibility SHALL NOT be promoted to positive identity evidence solely by accumulating more compatibility checks. | A pair with no positive evidence becomes SAME after additional non-contradictory observations. |
| ERS-R-45 | A constraint checker SHALL preserve contradictory attributed premises without unrestricted logical explosion. | Add inconsistent source assertions; unrelated identity hypotheses become entailed solely because of the inconsistency. |

### 8.6 Warrant, closure and reproducibility

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-46 | The core SHALL support proof-based warrant without a statistical model; an admitted proof's conditional premises SHALL remain visible. | A valid G-02 proof with admitted premises cannot be accepted without a score, or is reported as empirically certain. |
| ERS-R-47 | Qualitative warrant SHALL require an explicit, versioned, ratified policy and SHALL NOT masquerade as a calibrated probability. | Unapproved QW-1 or uncalibrated graph similarity silently produces a production SAME or a percentage confidence. |
| ERS-R-48 | Cluster consistency SHALL evaluate combined histories and required semantic constraints independently of blocking. | A–C was never a candidate, but its conflicting whole-presence observations are present; A–B–C is accepted without checking them. |
| ERS-R-49 | Incomplete required computation SHALL prevent acceptance and be distinguishable from open-world missing facts. | A budget stops a necessary cluster constraint check; the cluster is accepted as coherent. |
| ERS-R-50 | Negative propagation SHALL preserve component-level consistency and SHALL NOT bypass a conflicting positive claim, incompatible typing or HOLD. | A=B accepted; A distinct from C; B–C held. A–C is propagated while B–C is left held, violating P-3. |
| ERS-R-51 | Every derived evidence item SHALL preserve traceable source roots and dependencies across tiers. | A single source assertion is transformed into descriptive, relational and temporal evidence and counted as three independently rooted observations. |
| ERS-R-52 | The core SHALL accept and report semantically impoverished input as unresolved or degraded rather than invent missing observations. | A graph contains only indistinct labels; engine invents locations or process participation to reach SAME. |
| ERS-R-53 | Reference execution SHALL use deterministic, pinned snapshots and locally available semantic configuration. | Repeat equivalent input with a different network condition, clock or storage adapter; state changes. |
| ERS-R-54 | The service SHALL expose tier-specific and cluster-specific evaluation outcomes and benchmark uncertainty. | Benchmark output reports only a global match score, concealing failed constraint or candidate recall tests. |
| ERS-R-55 | Retraction SHALL account for cross-hypothesis derivation dependencies. | Withdraw an anchor's sole grounding premise; a target determination depending on that anchor remains accepted without alternative support. |
| ERS-R-56 | The service SHALL distinguish identity of an entity from identity of its representation, account, carrier, role or process participant. | Same content in two carriers is used to conclude carrier identity, or same holder is used to merge two accounts. |
| ERS-R-57 | Alternative distinct-entity explanations SHALL remain expressible for defeasible warrant; the policy SHALL identify its permitted risk and scope. | A shared project/anchor pattern is treated as logically eliminating the possibility of two participants. |
| ERS-R-58 | Logical constraints and proof applicability SHALL be versioned, independently inspectable and free of mandatory application-specific rules. | A changed hidden business rule changes the result while all manifest versions remain unchanged. |
| ERS-R-59 | The required core SHALL minimize unnecessary sensitive values in its outputs and SHALL preserve source pointers separately from displayable evidence. | Default view emits raw sensitive identifiers not needed for its declared purpose. Detailed access and retention enforcement remains a deployment requirement (OI-4). |

## 9. Cross-domain semantic fixtures and competency questions

### 9.1 Reference fixture suite

These scenarios describe synthetic fixtures, not verified facts about any organization. The same core, semantic contracts, rule versions and strict reference policy are used in F-01 through F-10. Source vocabulary and data differ; no domain rule is injected. Fixture-specific premises such as identifier cardinality are supplied explicitly as semantic data. Where QW-1 is enabled it is a separately identified synthetic policy, not the default strict policy.

| Fixture | Input observations | Required result / evidence |
| --- | --- | --- |
| F-01 Person, sparse account history | Name/designator agreement; two separate accounts; observed activity ends then begins | Tier 1 correspondence; Tier 3 temporal compatibility; strict UNRESOLVED; no inferred employment story |
| F-02 Person, grounded continuity | F-01 plus separately rooted descriptive correspondence and qualified participation in a shared grounded process, with ordered continuity observations | Tier 2 shared anchor; Tier 3 positive pattern; strict UNRESOLVED unless a proof is supplied; QW-1 synthetic policy may yield SAME only when all its premises/checks hold |
| F-03 Material artifact | Two records describe one scoped inverse-functional designator during overlapping validity; input declares correct intended referent | G-02 conditional proof; SAME under admitted strict premises; no numerical model |
| F-04 Tracked material object | Whole physical presence observations in reliable disjoint regions at a necessarily shared time | G-04 exclusion; DISTINCT under admitted premises; unknown time bounds instead prevent that conclusion |
| F-05 Process | Observations cover disjoint temporal parts of a process and share an independently grounded whole-process reference | No G-10 contradiction from parts; SAME only with applicable independent designation proof or other authorized warrant |
| F-06 Process conflict | Two asserted exact whole-process extents necessarily incompatible | G-10 conditional exclusion when premises admitted; DISTINCT without a domain event algorithm |
| F-07 Information/carrier | Same content is concretized by two distinct physical carriers | Content correspondence does not establish carrier identity; preserve distinct referent types |
| F-08 Relation constraint | Two references linked by an admitted irreflexive relation applicable at the same scope | G-06 conditional non-identity proof; DISTINCT under strict policy |
| F-09 Unresolved shared anchor | Similar labels on anchors but no grounded anchor co-reference | Indeterminate relational evidence; no independent positive warrant from assumed anchor match |
| F-10 Cluster contradiction | A–B and B–C have independent positive warrants; A–C is excluded by blocking but contains reliable incompatible physical observations | Whole component quarantined; A–C DISTINCT if unopposed; A–B and B–C UNRESOLVED/CONTESTED |
| F-11 Duplicate evidence | One source assertion copied through another graph and used by multiple tiers | One ultimate root; no artificial corroboration |
| F-12 Conditional semantics | Identical topology with relation labels remapped from physical presence to participation | Spatial exclusion only under the applicable physical-presence contract; bare graph topology does not dictate identity |
| F-13 Symbol substitution | Consistent permutation of all application labels and reference identifiers in F-01–F-10 | Corresponding assessments/determinations remain equivalent |
| F-14 Contradictory proof | One admitted positive proof and one admitted exclusion for the same pair | UNRESOLVED/CONTESTED; both proof paths retained |
| F-15 Closure and hold | Independently warranted A–B and B–C; HOLD for A–C | No internal SAME; hold cannot be bypassed |
| F-16 Negative projection conflict | A=B accepted; A distinct from C; B–C held | Accepted A=B may remain; component-pair relation held/contested, no partial DISTINCT propagation |
| F-17 Partial computation | Exhaust required constraint budget mid-component | UNRESOLVED/CHECK_INCOMPLETE; no false coherence certificate |
| F-18 Anchor retraction | Accepted target relies on independently grounded anchor; retract its only valid premise | Recompute affected assessment; withdraw unsupported target determination; history retained |
| F-19 No-infrastructure parity | Run same canonical inputs with no network, database, statistical or AI model, in browser and Node | Equivalent required semantic assessments and states |
| F-20 Candidate coverage | A true synthetic proof pair is excluded by exact-label blocking but surfaced by a second independent generic strategy | No negative determination from omission; candidate recall report exposes the loss |
| F-21 Unknown and contradictory data | Two source assertions give conflicting type or time facts; unrelated hypothesis has no evidence | Conflict visible and localized; no unrelated entailed identity |
| F-22 Qualitative controls | QW-1 evidence consists of copied descriptions, one anchor counted twice or missing coverage | No qualitative acceptance; independently grounded complete synthetic counterpart passes only when enabled under its policy |
| F-23 Partial interval uncertainty | Whole presence in disjoint regions whose uncertain time intervals may but need not overlap | Unknown/possible conflict, not G-04 definite exclusion |
| F-24 Invariance across purposes | Same assessment is evaluated by strict and synthetic exploratory policies | Assessment unchanged; determinations separate; no claim that identity itself varies |
| F-25 Non-designator positive proof | A and B are purported bearers of the same independently grounded specifically dependent particular Q; admitted semantics give Q exactly one bearer at the relevant time; names and identifiers do not match or are missing | G-02 produces a conditional positive identity proof from relational semantics; strict SAME if consistency checks pass; no statistical or domain model |
| F-26 Shared type versus shared particular | A and B bear two distinct or unresolved role instances of the same role type | No unique-bearer proof of A=B; a shared class is not a shared particular |
| F-27 Pre-existing contradiction | One reference has internally incompatible location assertions regardless of whether A=B | Data-quality conflict or contest, not an equality-dependent proof of DISTINCT between A and B |

F-02 deliberately prevents the service from equating a plausible history with a proven history. The exploratory fixture demonstrates machinery for governed practical belief, not evidence that its heuristic is safe for a real enterprise. Stronger positive identity patterns may emerge from later generic semantic research, but their premises and limits must be specified before implementation eligibility.

### 9.2 Competency questions

| ID | Question |
| --- | --- |
| CQ-1 | Which references co-refer under policy p at transaction time t? |
| CQ-2 | What proof, statistical assessment or qualitative warrant supports this SAME determination? |
| CQ-3 | Why is this hypothesis unresolved: missing facts, unprocessed checks, contradiction, type ambiguity, hold or insufficient warrant? |
| CQ-4 | Which determinations depend on an assertion, anchor derivation, mapping, rule or model version? |
| CQ-5 | Which distinct accounts have holders accepted as the same particular without identifying the accounts? |
| CQ-6 | What was accepted about a pair before a particular retraction? |
| CQ-7 | Which proposed components are quarantined and which observations conflict? |
| CQ-8 | Which determinations differ across two policy versions or snapshots and why? |
| CQ-9 | Which scoped identifier/relational constraints supplied negative or positive proofs? |
| CQ-10 | What are the estimated false merge/split rates and their uncertainty for a specified benchmark and policy? |
| CQ-11 | Which descriptive, relational and spatiotemporal observations support or oppose this identity hypothesis? |
| CQ-12 | Which combined history is implied by co-reference, and which constraints were checked? |
| CQ-13 | Are matched relational anchors independently grounded, and what are their original source roots? |
| CQ-14 | Is a reported contradiction logical under stated premises, statistical opposition or an unresolved conflict between claims? |
| CQ-15 | What was the evaluation coverage, and which semantic capabilities were unavailable? |
| CQ-16 | Can the same semantic configuration execute across foundational categories without domain-specific rules or a trained model? |
| CQ-17 | What observed evidence favors a single persistent particular beyond mere compatible histories? |
| CQ-18 | Which alternative explanations remain possible for a defeasible acceptance, and what policy permits that residual risk? |

The retained execution/evidence snapshots must be sufficient to answer these questions without re-querying a source system, subject to access controls and authorized retention constraints.

## 10. Open-world assumptions, local constraints and safeguards

ERS does not assume an exhaustive population, a complete history or distinctness of differently named references. Constraints are local, attributed and versioned. Logical axioms about a type do not assert completeness or infallibility of observations about instances.

| ID | Local commitment or declaration | Where specified | Failure risk |
| --- | --- | --- | --- |
| CW-1 | A relation or identifier is functional in a specified scope | Semantic contract / identifier scheme | False exclusion |
| CW-2 | A relation or identifier is inverse-functional in a specified scope | Semantic contract / identifier scheme | False merge |
| CW-3 | Foundational types are disjoint under the pinned ontology | Ontology/contract version | Incorrect inadmissibility if type/mapping is wrong |
| CW-4 | Statistical prior is estimated for a specified population | Model version (optional) | Miscalibration or population drift |
| CW-5 | Observation coverage is complete for a specified predicate, interval and population | Attributed explicit observation-completeness declaration | False absence or exclusion if incorrect |
| CW-6 | A temporal or spatial bound is exact, or uncertainty has declared semantics | Observation scope and units | False ordering, overlap or incompatibility |
| CW-7 | An anchor designation is unambiguous in the relevant scope | Reference semantics or independent proof | False relational correspondence |

CW-1, CW-2, CW-3 and CW-6 are constraints or semantic declarations, not blanket closed-world assumptions. Only a justified explicit scoped completeness declaration can support absence reasoning, and then only for the declared fact class. Missing a candidate, observation or relation is otherwise unknown. ERS shall not adopt a unique-name assumption for particulars.

Privacy and authorization are separate from identity. A SAME decision cannot authorize access to records or transfer permissions. The evidence graph may contain identifying relationships and sensitive values even without SSNs; core outputs should minimize disclosure and deployments must enforce purpose-based access, retention, auditing and appropriate data handling before live enterprise use. Synthetic fixtures are the default before these controls are ratified.

## 11. Implementation checkpoints and evaluation

### 11.1 Checkpoints

| Checkpoint | Deliverable | Acceptance gate |
| --- | --- | --- |
| CP-0 Semantics and scope | Pin foundational contract vocabulary, declare source mappings for synthetic examples, identify data availability and intended purpose | OI-1 and minimal contract semantics resolved; no required domain rules; fixture scope documented |
| CP-1 Canonical model and integrity | JSON-LD snapshot, proof/evidence DAG, pure core interface, policy history | Schema and determinism tests; source preservation; replayable derivations; no required infrastructure |
| CP-2 Multi-category semantic core | All three evaluators, generic constraints and strict proof policy | F-01–F-10, F-12–F-14, F-21, F-23, F-25–F-27 execute with the same core; required inference and non-inference cases pass; no model or AI |
| CP-3 Warrant and cluster mechanics | Direct policy evaluation, holds, contradiction detection, certified closure, negative projection | F-10, F-14–F-18, F-22, F-24 and P-1–P-7 property tests pass; synthetic qualitative policy isolated from production defaults |
| CP-4 Portability and evaluation | Local browser/Node execution, deterministic budgets, candidate benchmark | F-13, F-19–F-20; reference-equivalence checks, per-tier coverage and candidate recall available |
| CP-5 Operational pilot | Semantically mapped enterprise data, approved purpose policy, privacy/authorization controls, reviewed benchmark | Measure coverage and unresolved cases, false merges/splits and uncertainty; no expansion solely to force resolution; production use contingent on ratification and governance |
| CP-6 Optional probabilistic calibration | Compatible statistical model, dependence estimates and bounds; compare with model-free core | R-08/R-10/R-13/R-14 tests and calibration checks pass; demonstrated incremental value and acceptable errors for stated purpose |
| CP-7 Incremental optimization | Reference-equivalent incremental execution, optional storage/integration adapters | Retraction/dependency and shuffle tests match full recomputation; performance improvements measured |

The predecessor's residual sizing remains useful as an operational planning activity: count source references, non-person referents, and cases lacking a verified scoped identity link. A small residual is not a reason to omit generic semantic core validation. A second domain/category must be exercised before a real-data pilot, not after a person-specific engine is completed.

### 11.2 Evaluation metrics

| Metric | Measures |
| --- | --- |
| Candidate recall and reduction ratio | Retained verified co-reference pairs and reduction of comparison space |
| Per-tier evidence precision/coverage | Correctness and availability of expected normalized semantic evidence |
| Proof/constraint soundness on fixtures | Correct conditional inferences and rejection of invalid inference conditions |
| False merge and false split rates | Accepted wrong co-reference and missed/split real entities, with denominators declared |
| Pair and cluster precision/recall | Agreement with independently verified reference labels/partitions |
| Unresolved and contested rates | Reasons and distribution of cases not determined; not inherently failures |
| Calibration error (optional) | Agreement of numeric probabilities with observed outcomes on compatible data |
| Reproducibility and category invariance | Equivalent results across permutations, runtimes and foundational fixture categories |
| Explanation fidelity | Successful replay of proof, assessment, policy and closure certificate |
| Resource cost and check completion | Work units, latency measured externally, skipped checks and coverage |

Benchmarks must separate synthetic logical truth from uncertain real-world labeling. Include difficult negative examples sharing names, neighborhoods or sequential histories; include same entities with changed values, partial records, unreliable source claims and alternative plausible explanations. Report sample size, error denominators, intervals, population scope and uncertain labels. No claim of empirical false-merge rates is made from a synthetic fixture pass. Statistical models are tested on independently verified evaluation data, not the same determinations used to generate their training labels.

## 12. Known limits and unresolved scientific questions

- **L-1. Semantic input dependency.** Domain independence is not semantic independence. The service cannot reconstruct the intended semantics of arbitrary raw fields or learn missing physical observations from a graph label alone.
- **L-2. Under-determination.** Two different particulars can produce observationally indistinguishable histories. Generic ontology cannot guarantee positive identification without distinguishing evidence or a policy accepting residual risk.
- **L-3. Conditional proof.** Sound inference from false or incorrectly mapped premises can yield a false real-world determination. Ontological validity does not establish the reliability of source assertions.
- **L-4. Qualitative warrant calibration.** No universal domain-independent count of shared attributes, anchors or events is known here to imply a particular probability of co-reference. QW-1 is a proposed explicit policy template, not a validated universal rule. It may be inappropriate even for a low-risk purpose.
- **L-5. Conservative clustering.** Whole-component quarantine can defer otherwise valid pairs; closure cannot justify a whole-cluster probability. Policies need not nest.
- **L-6. Unknown observations.** Missing history, ambiguous types, unresolved anchors and coarse spatial/temporal precision limit applicability. No contradiction found is not equivalent to comprehensive knowledge of the entity.
- **L-7. Computational scale.** Exhaustive and cluster-wide checks can be costly; termination and deterministic bounds must be implemented. Incremental equivalence and distributed execution are not yet specified in algorithmic detail.
- **L-8. Ontology alignment.** The concrete CCO pin and mappings, formal treatment of reference occurrences and spatial/temporal relation implementation remain unverified.
- **L-9. Category coverage.** Process and material-object fixtures extend beyond Person, but they are not complete theories of identity for every BFO category. Organization, artifact part replacement and information-version criteria may require more specific input semantics, not business-domain matching logic.
- **L-10. Data protection.** A semantic evidence graph can expose sensitive relationships and histories; deployment safeguards remain open and mandatory before live use.
- **L-11. Statistical sparsity.** Without sufficient verified examples, bounds may be wide. The service operates without a statistical model but may resolve fewer ambiguous cases.
- **L-12. Formal verification.** The proposed state function, properties and fixtures have not been mechanically proved or executed. They require property-based testing and adversarial review, especially negative projection, anchor dependencies and closure.

## 13. Decisions for ratification and open items

### 13.1 Decisions retained or revised

| ID | Decision | Proposed in 0.2.0 | Alternative / issue |
| --- | --- | --- | --- |
| D-1 | Does ERS issue determinations? | Yes, policy-indexed information artifacts; no unconditional semantic identity assertions | Hypotheses only |
| D-2 | Unit of determination | Pair state backed by certified component hypotheses and combined-history checks | Joint partition model or different conservative clustering |
| D-3 | Required scoring core | Generic semantic evidence and proof; optional statistical adapter | Mandatory calibrated statistical scoring (not recommended for domain independence) |
| D-4 | Grounds for DISTINCT | Admitted positive non-identity grounds; optional calibrated opposition only under a separately ratified rule | Permit any score below threshold (not recommended) |
| D-5 | Category order | Multi-category core fixtures before operational Person pilot | Person-only engine first (does not establish domain independence) |
| D-6 | Shortcut edge | Derived per-policy `ers:coRefersWith` with replayable determination pointer | Determination nodes only |
| D-7 | Quarantine | Whole proposed component, with diagnostic partition suggestions only | Governed optimization for conflict repair after reference mode |
| D-8 | Name and namespace | ERS-RS-CORE retained; example namespace until ratified | Assign permanent namespace |
| D-9 | Core execution contract | Local browser/Node execution over canonical JSON-LD snapshots; state and infrastructure external | Choose another portable core contract explicitly |
| D-10 | Multi-tier model | Descriptive, relational and spatiotemporal peers; ontology cross-cutting | Fixed sequential tiers (not required) |
| D-11 | Practical qualitative warrant | Permit explicit purpose-scoped semantic warrant predicates; strict proof route is default until qualitative policy is ratified | Proof/statistics only, or alternative non-numeric warrant scheme |
| D-12 | Domain independence | No required domain-specific matching rules, lifecycle knowledge, model or external AI; semantic mappings and scoped contracts are inputs | Domain plug-ins as mandatory inference logic (rejected in proposed core) |
| D-13 | Closure authorization | Explicit policy and completed semantic cluster certificate; HOLD not bypassable | Different cluster/hold rules, with invariants maintained |
| D-14 | Unknown and conflict | Explicit UNRESOLVED reasons and separate applicability/coverage | Forced binary determination (not recommended) |
| D-15 | Semantic rule catalog | Named, bounded and versioned generic rules; no unrestricted inconsistency explosion | General-purpose ontology reasoning adapter with equivalent safeguards |

All decisions are proposals in this artifact. D-10 and D-12 reflect the direction explicitly requested by the owner; the exact contracts, algorithms, policies and default behavior still need approval. The proposed qualitative template and its disabled production default are authoring decisions made to avoid unsupported identity certainty.

### 13.2 Open items

- **OI-1.** Pin exact BFO/CCO artifacts and verify concrete IRIs, categories and relation semantics; validate the contract mapping, rather than treating provisional labels as normative ontology assertions.
- **OI-2.** Choose interval estimation and sparse-cell treatment for optional m/u/prior calibration; specify uncertainty propagation and compatible-population checks.
- **OI-3.** Define optional non-identity hint vocabulary and ensure hints cannot be promoted to determinations.
- **OI-4.** Ratify purpose policies, privacy, access control, retention and source-pointer handling before production use.
- **OI-5.** Define independent benchmark labeling protocol, uncertain labels and evaluation metrics/thresholds by purpose.
- **OI-6.** Pin JSON-LD processing/canonicalization, validation schema and deterministic handling of blank nodes and reference IDs.
- **OI-7.** Formalize and implement interval/region semantics including precision, uncertain boundaries and spatial reference systems; identify minimal supported calculations.
- **OI-8.** Define minimal executable relational path and historical-pattern extraction procedures, grounded anchor resolution and noncircular joint-hypothesis handling. The present contract defines required outputs, not every algorithm.
- **OI-9.** Ratify or replace QW-1, specify permitted generic patterns and evidence independence criteria, and evaluate their reliability for any intended practical use. Until then, no production qualitative acceptance.
- **OI-10.** Mechanically test the state algebra, component-pair projection and closure properties with generated cases and independently replayable certificates.
- **OI-11.** Define source/premise trust descriptors, mapping uncertainty, contradictory adjudications, and policies for admitted versus contested premises.
- **OI-12.** Define implementation interfaces, canonical deterministic budgets and browser/Node parity fixture harness; determine incremental invalidation only after reference-mode validation.

## 14. References and provenance of this revision

### 14.1 Revision basis

- ERS-RS-CORE 0.1.0-draft.1 (December 5, 2026), supplied Markdown specification. Source for the retained realist stance, policy-indexed determinations, evidence/history architecture, Fellegi–Sunter-style mathematics and requirement ID lineage.
- December 2026 project discussion: practical recognition of co-reference via history; owner direction that the core be generically semantic, with no domain knowledge; three-tier descriptive, relational and spatiotemporal critique. Source of the architectural expansion in this revision.

### 14.2 Bibliography inherited from the predecessor

The following source references are carried forward for traceability. Their contents, citations and current ontology versions were not independently re-verified as part of this revision. This revision does not attribute its new rule catalog, warrant predicates or formal state function to these authors.

- Olar, A. (2025). [Resolvi: A Reference Architecture for Extensible, Scalable and Interoperable Entity Resolution](https://arxiv.org/abs/2503.08087v3). Reference/profile distinction, modular pipeline and source preservation as described in the predecessor.
- Christophides, V., Efthymiou, V., Palpanas, T., Papadakis, G. and Stefanidis, K. (2019, revised 2020). [End-to-End Entity Resolution for Big Data: A Survey](https://arxiv.org/abs/1905.06397v3). Candidate generation, matching and clustering as described in the predecessor.
- Bian, H. (2025). [LLM-empowered knowledge graph construction: A survey](https://arxiv.org/abs/2510.20345v1). Optional AI and semantic integration background.
- Fellegi, I. P. and Sunter, A. B. (1969). [A Theory for Record Linkage](https://doi.org/10.1080/01621459.1969.10501049). Predecessor's statistical foundation; retained as optional evaluator.
- Binette, O. and Steorts, R. C. (2022). *(Almost) All of Entity Resolution.* Predecessor reference relevant to partition models.
- Talburt, J. R. and Zhou, Y. (2015). *Entity Information Life Cycle for Big Data.* Predecessor reference relevant to history and revision.
- Halpin, H. et al. (2010). *When owl:sameAs Isn't the Same.* Predecessor reference relevant to identity assertion semantics.

The predecessor explicitly excluded the Webb MDM article because it could not locate it. This revision preserves that exclusion and does not rely upon that source. The BFO/CCO alignment remains provisional as specified in OI-1.

## Appendix A — Requirement and decision migration ledger

| Predecessor IDs | Disposition in 0.2.0 |
| --- | --- |
| R-01–R-03 | Retained; clarify policy/snapshot scope and prohibition on ERS `owl:sameAs` |
| R-04–R-06 | Revised: distinguish inadmissible from distinct, scoped reuse, semantic changeability and whole/partial observations |
| R-07–R-10 | Revised: missingness, joint dependence, candidate provenance versus selection conditioning |
| R-11–R-16 | Retained with scope changes: proof dependency expansion, optional statistics, bounds including prior, optional AI |
| R-17–R-18 | Revised to permit authorized closure for unevaluated pairs and explicit policy-admitted distinctness grounds |
| R-19–R-21 | Retained/strengthened: coherent views and material opposition |
| R-22 | Revised: independent warrants plus cluster-wide certificate; no automatic closure solely from lack of contradiction |
| R-23–R-27 | Retained/strengthened: deterministic manifests, policy independence, replayable justification and dependency-aware history |
| R-28–R-29 | Revised: explicit HOLD, conflict propagation and differentiated reasons |
| R-30–R-59 | New requirements for domain independence, three-tier semantics, proof-based warrant, consistency, portability and safeguards |
| P-1–P-4 | Retained/refined for pinned policy/snapshot and coverage |
| P-5 | Replaced endpoint-locality guarantee with dependency-safe recomputation; prior guarantee is not valid for arbitrary relational dependencies |
| P-6–P-8 | New properties |
| D-1–D-8 | Retained or revised as §13.1 records |
| D-9–D-15 | New architecture decisions |
| CP-0–CP-5 | Reorganized around semantic contracts and cross-category validation before real-data pilot; no assumption that old checkpoint numbers identify the same deliverable |
| CP-6–CP-7 | New optional calibration and optimization gates |

## Appendix B — End-to-end illustrative trace

### B.1 Two user references, no domain knowledge

Normalized input describes two person references A and B, two separately identified account references, a matching normalized person designator, and observations of participation in a common independently grounded process or related grounded artifact. One set of observations is earlier, the other later. No source claims completeness of the activity log. Account provisioning, employment, rehire and contractor conversion are deliberately absent from the rule set.

| Evaluation | Result |
| --- | --- |
| Admissibility | Person-to-person hypothesis admissible; account-to-person comparison inadmissible |
| Descriptive tier | Matching person designator; account designators remain separate |
| Relational tier | Shared grounded process/artifact, qualified roles/relations if present |
| Spatiotemporal tier | Ordered observations and a continuity pattern only if grounded temporal/relational premises support it |
| Generic constraint check | No material contradiction in supplied facts; unknown completeness explicitly retained |
| Strict policy | UNRESOLVED absent admitted positive proof, adjudication or other authorized route |
| Synthetic exploratory policy | May yield SAME when QW-1 is enabled and all required independent evidence and coverage criteria are satisfied |
| Additional observation | A trusted, applicable inverse-functional designation may provide a positive proof; a reliable contradictory whole-presence observation may support DISTINCT instead |

The example is deliberately conservative: the core can identify and explain why a human finds continuity plausible without being required to infer an enterprise-specific lifecycle event. It does not claim a person is a contractor or returnee. Whether to treat the observed continuity pattern as sufficient practical warrant is a policy decision that must be made explicit and tested.

### B.2 The same reasoning over a material object

Two records designate purported physical objects. Both reference an independently grounded process and an established common inverse-functional designator during the applicable interval. The descriptive/relational proof and the spatiotemporal compatibility checks are the same generic mechanisms used in B.1. Replace the common designator proof with reliable simultaneous whole presence in disjoint regions and the strict outcome changes to DISTINCT, independently of whether the source calls the object a device, package or specimen.

### B.3 Positive identity without matching designators

Consider two references A and B with no shared names or identifiers. Two source assertions state that A bears Q and B bears Q, where Q is a particular specifically dependent entity independently grounded across the observations. If Q's foundational semantics and applicable scope establish exactly one bearer, then the co-reference hypothesis follows conditionally from the relational facts. The strict policy can accept it without a probabilistic model, provided the premises are admitted and consistency checks pass. If Q is only a shared role class, an unresolved reference, or an entity that can be borne by multiple particulars, the inference is not applicable.

This is a minimal example of the distinction between matching similar descriptions and deriving identity from the structure and semantics of reality represented in a graph. It does not assume that every role, quality or relation in every source has the necessary semantics. F-25 and F-26 test this boundary.

### B.4 Foundational position

Entity resolution is the governed evaluation of evidence concerning numerical identity. Descriptions, relationships and histories are ways to observe particulars; they are not the particulars themselves. Ontology determines the meaning and applicability of inference. Statistics can quantify uncertain evidence when a defensible model exists. Policy determines whether a conclusion is sufficiently warranted for a declared purpose. The service retains uncertainty when the observations do not distinguish competing histories.

**The core is domain-independent because it reasons from the general semantics of entities, their relationships and their existence through space and time, rather than from knowledge of how any particular business operates.**

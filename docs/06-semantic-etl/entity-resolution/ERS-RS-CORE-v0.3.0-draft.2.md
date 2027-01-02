# ERS-RS-CORE: Entity Resolution Service for Realist BFO/CCO Knowledge Graphs

**Version 0.3.0-draft.2 — Multi-tier semantic resolution, with keys qualified from data**  
2027-01-02 · Specification owner and ratifier: Aaron Damiano

## 0. Document control

| Field | Value |
| --- | --- |
| Document ID | ERS-RS-CORE |
| Version | 0.3.0-draft.2 |
| Status | The current version once the accepted [Manifest](../scmp/config/manifest.jsonld) names this file by its digest; a draft until then. Either way, its requirements stay PROPOSED until the owner ratifies them, and none is verified |
| Base | 0.2.0, 2026-12-06 |
| Merged in | Appendix A of 0.1.0-draft.2, 2026-12-15, which was written on 0.1.0 and not on 0.2.0 |
| Change class | Minor version (pre-1.0). Adds requirements 60 to 80; every change is listed in Appendix D. What draft.2 changed after the [review of January 2027](../reviews/05-entity-resolution.md) is in D.6 |
| Inputs | The two drafts above; the draft pipeline architecture and the owner's decisions of 2026-12-31; December 2026 discussion of descriptive, relational and spatiotemporal resolution; critique of predecessor |
| Ontology pins | BFO 2020 retained as intended foundation; CCO 2.2 proposed, to match the pipeline; machine-readable mappings remain open (OI-1) |
| Canonical interchange | JSON-LD with versioned context; example namespace is non-production |
| Ratifier | Aaron |

Cite a requirement together with the version it comes from: R-36 and R-37 mean other things in 0.1.0-draft.2.

Both source drafts remain unchanged. This is a complete specification that can be read without them. The version number identifies the proposed formal design; it does not imply that the owner has ratified it or that any fixtures have been executed.

**"Predecessor"** in sections 1 to 14 means 0.1.0.

**Identifier conventions.** Requirements `ERS-R-nn`; commitments `C-n`; formal properties `P-n`; generic inference rules `G-n`; decisions `D-n`; open items `OI-n`; competency questions `CQ-n`; checkpoints `CP-n`. Existing requirement IDs are retained where possible; changes made by 0.2.0 are listed in Appendix C and changes made by this version in Appendix D. In 0.1.0-draft.2, ERS-R-30 to R-40 meant something else; they are ERS-R-60 to R-70 here.

**Requirement lifecycle.** PROPOSED → RATIFIED → FIXTURED → VERIFIED. Ratification and a falsifying fixture are required before implementation eligibility; VERIFIED requires execution and retained results. All requirements in this version are PROPOSED. Fixture descriptions are normative test intentions, not implemented tests or results.

**Normative language.** SHALL and SHALL NOT mark requirements. MAY denotes a permitted design option. Explanations and examples are non-normative unless referenced by a requirement.

### 0.1 Architectural delta from 0.1.0 to 0.2.0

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

A deployment MAY use any compatible graph store or transport. Core computation SHALL be executable against local JSON-LD snapshots in a browser or local Node.js runtime with no required external service. The service is Edge Canonical, as the project's Constitution defines it. This document adds one requirement: the same input files SHALL give the same output bytes in a browser and in Node.js. A deployment MAY extend the service, and the core SHALL still work with every extension removed. The implementation language and interface details remain open (D-9).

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
| SAME | The policy accepts co-reference | That attributes agree or are true, or that nodes may be merged |
| DISTINCT | The policy accepts non-co-reference on positive grounds | That the particulars are unrelated. They may be part and whole, or predecessor and successor |
| UNRESOLVED | No determination is warranted | Distinctness, or that a comparison took place |
| Identity view | The file that states, for one policy and snapshot, which references are SAME, DISTINCT or UNRESOLVED (section 4.6) | A new graph of merged things |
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
| Semantic contract, identifier scheme, policy | Prescriptive ICE candidate where appropriate |
| Resolution act | Planned Act candidate, with inputs and outputs |
| Entity profile | Descriptive ICE candidate |

These parent labels exist in CCO 2.2, where Descriptive, Designative and Prescriptive ICE are mutually disjoint and Measurement ICE is a kind of Descriptive ICE. The alignments themselves are still provisional. No OWL subclass axioms are prescribed by this table.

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
| G-01 | Type disjointness | Inadmissible comparison if intended types are known disjoint under the pin, or declared incompatible in a semantic contract (section 3.6). Unknown or inconsistent typing is reported separately. |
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

### 3.5 Accounts, records and other near neighbours

*Restored from 0.1.0-draft.1 and brought up to date.*

- **An account is not its holder.** An account record is an information content entity. The agent it is about is a material entity. Under CCO 2.2 those types are disjoint, so a hypothesis between them is inadmissible (G-01). SAME is decided between the two agents, and each account stays a separate account.
- **An identifier can designate the holder.** An account identifier may be mapped as designating the agent, not only the account. Two different account identifiers then designate possibly one agent, so they are never by themselves a ground for DISTINCT.
- **Shared, service and bot accounts have no single human holder.** Where the source or its mapping marks them, their identifiers yield no identifier evidence (A.5). Where nothing marks them, ERS cannot tell, and will treat them as ordinary agents (L-15).

### 3.6 Comparing asserted types

Two sources often type the same kind of thing at different levels. In this pipeline a Jira user is typed Agent, because Jira does not show whether the user is a person, an organization or a system. An HR record can be typed Person.

| Asserted types of the two references | Admissibility |
| --- | --- |
| Disjoint in the pinned ontology, or declared incompatible in a semantic contract | Inadmissible |
| Both known, and neither of the above | Admissible |
| Missing, opaque, or in doubt between a record and the thing it is about | TYPE_UNDETERMINED |

- **A broad type is not an undetermined type.** Agent is known and general, so Agent with Person is admissible. The test is absence of disjointness, not a subclass link: in CCO 2.2 Person is not a subclass of Agent, and Agent is not a subclass of Person.
- **Declared incompatibility.** CCO 2.2 does not declare Person and Organization disjoint, so the pin alone would admit that comparison. A semantic contract therefore declares the pair incompatible, with its author and version. This is a comparison rule of ERS, not an ontology axiom.
- **SAME does not retype anything.** When agent 91 and a person are determined SAME, ERS does not assert that agent 91 is a Person. A consumer may read both types through the identity view.
- **Kind-specific rules.** A rule that needs a kind, such as G-04, applies when at least one member's asserted type establishes that kind, because under the hypothesis both references designate that one particular.
- **A broad type cannot join two incompatible ones.** If a Person matches an Agent and that Agent matches an Organization, the component contains an inadmissible pair. It is quarantined as CONTESTED (section 5.7).

## 4. Information model and canonical contracts

### 4.1 Logical graph layout

| Named graph or logical collection | Owner | Contents | Writes |
| --- | --- | --- | --- |
| Source graphs | Source systems | Original assertions | Never by ERS |
| Semantic observation graph | ERS | Normalized assertions, references, scope, mapping and source pointers | Versioned snapshots; original source untouched |
| Evidence log | ERS | Hypotheses, evidence items, derivations, assessments, constraint checks | Append-only |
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
| Policy | ID/version, admissible premise/trust criteria, authorized warrant patterns, optional key floor (section 5.6), optional thresholds, hold/adjudication rules, cluster closure policy, resource/coverage requirements |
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

### 4.5 Input: claims only

ERS reads claims: what each source, read through its accepted mapping, says about the world. It never reads operational edges or another identity view, because those already depend on identity decisions. Everything offered as evidence names its layer in its manifest, and what is not declared as claims is refused with a stable code.

| ERS needs | Taken from the claims and their trace |
| --- | --- |
| Reference | A node a source record is about, with its source. One per validity interval where the source states intervals, otherwise one with an unknown interval |
| Intended referent type | The type asserted for that node |
| Designator, and the field it came from | A value that designates that node, with the accepted mapping that names the field |
| Relations | Relations asserted between such nodes |
| Observation time | The time the source was read, from the run record. It is not a validity interval |

The caller names which types are in scope. The [projection standard, draft 4](../architecture/projection-standard-draft-4.md) supplies all five:

| ERS needs | Where the projection standard puts it |
| --- | --- |
| Reference | Each `S`, a thing a record is about. A described thing `X` is also possible. It has a new name in each extract, so its references do too |
| Interval | Nowhere yet, so it is unknown. ERS-R-05 therefore cannot separate two holders of a reassigned identifier until a source states the intervals |
| Intended referent type | The type statement on `S` or `X` |
| Designator and field | A value node that *designates* the thing. Its property is the field, which the manifest names |
| Relations | The statements between two things |
| Observation time | The manifest's reading time |

The field matters most: without it, ERS cannot tell which identifier scheme a value belongs to.

**How the files are read.** The projection writes N-Quads and a manifest, and the core works on a normalized snapshot. `register` turns the first into the second by one fixed procedure:

1. The manifest states `layer: claims`. It names the claims graph and the vocabulary graph, and gives the SHA-256 of `graph.nq`, `trace.json` and `report.json`. A missing or other layer is refused as `ERS-IN-01`, and a digest that does not match as `ERS-IN-02`.
2. Only the named claims graph is read for claims. Field names and scheme keys come from the manifest, by contract ID and field key together, never by name alone.
3. Each `S` and `X` gives one reference for each manifest that read it, so a graph read twice gives two observations of one node. The reference's identifier is the UUID version 5, in the space of the projection standard's A13, of `["reference", source node, graph, manifest SHA-256, interval]`. An unknown interval is written `unknown`.
4. A designator is an accepted value with the role *designates*. Values supplied by the contract never reach the graph, and as-written text is left out.
5. Each item keeps its graph, manifest digest and place in the trace.
6. The snapshot is the RFC 8785 form of the result, with references, designators and relations each sorted by their own RFC 8785 text. Its SHA-256 is the snapshot digest.

An identity view or an operational edge file states another layer, so step 1 refuses both.

**Other inputs are not evidence.** The policy, the configuration, adjudications and the *retract* decisions of PDM-01 each arrive as a file of their own with its SHA-256 in the view's manifest. They can change what is concluded. None of them is an observation. A *retract* names an assertion or a value node, so it can also withdraw one field's value.

**Text that was not accepted is not a designator.** The projection keeps such text apart, under an *as written* property with no role. ERS MUST NOT read it as a value of any scheme. Otherwise every record with "TBD" in its badge field would share a badge.

**Older extracts.** A claim from an earlier extract keeps counting as identity evidence when a newer extract omits it, even a complete one. Its absence is not evidence that it was wrong (C-11). It stops supporting a match in two cases (D-21):

- **It is contradicted.** Another claim supplies an admitted negative ground or material opposition. The pair is then CONTESTED under section 5.7, or DISTINCT where nothing positive remains.
- **It is retracted.** The source or an authorized person states that it was wrong. The statement is the *retract* decision of PDM-01 Section 5.9, recorded once and read by both services. A claim that is only *rejected* there, for failing one relationship's admission policy, still counts here.

A changed value is not by itself a contradiction. A person whose email differs in a newer extract may simply have a new email (G-07). An identifier that can be reassigned still counts only within its assignment interval (ERS-R-05).

Relationships follow the same rule: absence from a newer extract changes nothing by itself, and a contradiction changes only the resolved claim.

### 4.6 Output: the identity view

The view graph is delivered as one file, the identity view, for exactly one policy version and one snapshot. It is the only ERS output another service needs.

| Part | Contents |
| --- | --- |
| Manifest | ERS version, policy version, snapshot digest, SHA-256 of each input, transaction time supplied by the caller, coverage |
| References | Each reference, its source node, its interval, and the key of the one cluster it belongs to |
| Clusters | Cluster key, members, and the determinations and certificate behind it. A reference with no match is a cluster of one |
| Distinct | Cluster pairs determined DISTINCT, with the determination |
| Unresolved | Assessed or flagged pairs left UNRESOLVED, with the reason |

**Reading it**

1. Two nodes are the same thing under this policy when their references share a cluster.
2. Clusters are read first, then distinct clusters, then unresolved pairs. Two references in one cluster are the same thing even when that pair was never compared directly, because the certificate covers it. A pair that none of the three covers was not evaluated. It is **not** distinct. A consumer that counts things, for example to test a cardinality limit, may count two nodes as two things only where the view says DISTINCT.
3. If one node has references in different clusters, as when an identifier was reassigned, the view lists the node as split. A consumer must not join on that node as a whole. The split node is taken out of each cluster *before* the cluster's representative is chosen. Otherwise one node could stand for two clusters.
4. Nodes and claims are never rewritten. The cluster key is the SHA-256 of the RFC 8785 array of its member reference identifiers, sorted by code point. It changes when membership changes, and it is not an identifier for the particular.
5. A later view is used in place of an earlier one, which stays in history. When a match is withdrawn, the next view lacks it, and everything a consumer rested on that match loses that support. Every consumer states the digest of the view it used. Two products are combined only when they used the same one, and a consumer that finds another digest refuses it. Earlier products stay as they were.
6. SAME lets claims from two sources speak about one thing. It does not show that the two sources are independent.
7. A property graph may show the members of one cluster as one node. The node uses the identifier of the first member source node in code-point order, as the Relational view does. The identity view is the only authority for joining: no other service or rule may join nodes from different sources. The RDF keeps the nodes separate, and a split node is not joined.

```json
{
  "@context": {"ers": "https://example.org/ns/ers/"},
  "@type": "ers:IdentityView",
  "ers:policy": {"@id": "ers:policy/staff-directory/1"},
  "ers:snapshot": {"@id": "ers:snapshot/7"},
  "ers:txTime": "2026-12-31T17:00:00Z",
  "ers:cluster": [
    {
      "ers:clusterKey": "sha256 of the member references, as an RFC 8785 array",
      "ers:member": [
        {"@id": "ers:ref/jira-91", "ers:sourceNode": {"@id": "urn:jira:agent:91"}, "ers:interval": "unknown"},
        {"@id": "ers:ref/hr-104233", "ers:sourceNode": {"@id": "urn:hr:agent:104233"}, "ers:interval": "unknown"}
      ],
      "ers:derivedFrom": [{"@id": "ers:det/518"}]
    }
  ],
  "ers:distinct": [],
  "ers:unresolved": [],
  "ers:splitNode": []
}
```

The data is invented, and the manifest is shortened.

## 5. Multi-tier reasoning and formal warrant semantics

### 5.1 Three peer tiers; one cross-cutting constraint system

```mermaid
flowchart TD
    I[Versioned semantic observations] --> C[Candidate hypotheses]
    C --> D[Tier 1: Descriptive]
    C --> R[Tier 2: Relational]
    C --> T[Tier 3: Spatiotemporal]
    D --> E[Typed evidence and proofs]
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

Inputs include typed designators, qualities, measured values, bearable roles, comparable descriptions and scoped identifier declarations. The evaluator normalizes comparable values only where normalization preserves relevant meaning; retains original values, or digests and source pointers for a qualified scheme (A.8); evaluates agreement, disagreement, precision, temporal applicability and scheme semantics; and emits typed evidence.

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
- `complete(e,p)`: the policy's required checks for accepting the pair have been executed within budget, including admissibility. Missing facts under open-world semantics are distinguishable from skipped computation. The same checks are required before DISTINCT is issued, because an unfinished one could still reveal a contest or a hold. A fact nobody has stated does not make a check unfinished.

These are distinct from the assessment itself. A pair may have both pos and neg. Conflicting active adjudications are retained as contested unless one is explicitly superseded; HOLD is not a source assertion of non-identity.

**Reference policies (proposed):**

| Policy | Positive warrant | Negative warrant | Role |
| --- | --- | --- | --- |
| `strict/1` | Admitted G-02 or other valid positive proof with sufficiently trusted premises; authorized adjudication if enabled | Admitted G-03/G-04/G-06/G-10 or other valid exclusion; authorized adjudication | Deterministic, conservative, requires no statistical model |
| `semantic-exploratory/1` | Same proof route; optional explicitly ratified qualitative predicate over independent, grounded descriptive and relational/historical evidence | Same exclusion route; material opposition blocks acceptance | Demonstrates domain-independent defeasible warrant, not probability |
| `calibrated/1` | Same proof route plus optional compatible calibrated posterior lower bound | Same exclusion route; optional contrary-probability rule subject to separate ratification | Where independently labeled data justify a model |

The default executable acceptance route is strict. A generic qualitative template is defined below, but its sufficiency is **not established by this specification** and it SHALL remain disabled until ratified for an intended use. This avoids replacing arbitrary numerical weights with arbitrary semantic rules.

**Keys qualified from data.** An inverse-functional premise for G-02 can come from the issuer of an identifier or from the data itself, under Appendix A. The second kind carries a measured lower bound on its precision, p⁻. A policy admits it only by stating a **key floor**, and only for schemes whose p⁻ meets that floor. With no key floor, a policy admits issuer-declared schemes alone. p⁻ describes the scheme, not the pair: it is reported beside the proof and never as the probability that this pair is the same (D-16).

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

Let X(p) contain pairs with admissible authorized negative warrants, including ones not considered by candidate blocking. A pair with both pos and neg, an adjudication conflict or material unresolved contradictory grounds has a direct contest flag. A pair is directly contested when it has a positive warrant together with a negative warrant or material opposition, or when active adjudications conflict. Opposition without a positive warrant leaves a pair INSUFFICIENT, not CONTESTED. The graph construction alone does not accept a component.

For each connected component K of E(p), create a temporary hypothesis that all references in K co-refer and evaluate all applicable generic constraints over its combined observations, including those involving three or more references. This consistency pass SHALL inspect all required pairs or use a logically equivalent complete check over the same scope; it may not rely solely on the candidate pairs previously scored. The pass SHALL also inspect HOLD and direct contest flags for all pairs in K and evaluate contradictions discoverable through hypothesis-local semantic closure. New cross-reference proof or opposition discovered by the pass is assessed under the same policy; any admitted pairwise negative ground is retained for state computation. Hypothesis-only contradictions that cannot be attributed to one pair are recorded at cluster level. Each candidate component is processed against the original pinned inputs; closure-generated determinations never become new independent positive warrants.

A component is accepted only if:

- Every pair is type-admissible for co-reference; no pair in X(p), no material opposition/contest flag and no HOLD exists within it.
- Every required semantic check completed and the merged-history constraints expose no material contradiction under policy.
- The policy authorizes closure for the component and every edge used in its connecting justification is independently warranted. Closure may be disabled for defeasible edges. If closure is disabled for a class of edge, an accepted cluster still requires authorized warrant for each member pair, rather than outputting non-transitive SAME edges.
- A closure certificate identifies the component, spanning justifications, constraint scope, coverage, rule/policy versions, and any unobserved facts. Absence of contradiction is only a coherence condition, not a warrant for adding an edge.

If any obligation fails, quarantine the entire proposed component (no SAME inside it). A component that contains a type-inadmissible or type-undetermined pair is quarantined for contradiction: that pair keeps its own reason, and the other pairs are CONTESTED. The first implementation uses whole-component quarantine to avoid order-dependent greedy repair. It MAY propose alternative partitions for investigation; they are not determinations. Singleton references remain as singleton view groups but are not declared distinct from other singletons merely because they are separate.

Let `[a]p` denote the accepted component containing a, or `{a}` if none is accepted. Define projected negative grounds between accepted components when at least one direct negative ground crosses them. A projected ground is usable only if the base pair is not directly contested and no conflicting positive claim or HOLD on any pair between those components calls that projected ground into question. If such a conflict exists, mark the whole component-pair relation contested (or held if HOLD is the sole conflict), and do not propagate DISTINCT selectively. The reason is worked out once for the component pair and given to every pair across it. If one of those pairs is contested and another is held, all of them are CONTESTED, and the held one also carries the flag HELD. This preserves closure under accepted SAME without bypassing a contest. Negative grounds do not compose transitively with other negative grounds.

State evaluation, in priority order:

1. If an input pair is inadmissible or type-undetermined, return UNRESOLVED with the corresponding reason. Do not issue SAME/DISTINCT on ill-typed comparisons. Where a projected relation would conflict with this typing, suppress its DISTINCT projection across the entire component pair and record the blocked obligation.
2. If a and b belong to one accepted non-singleton component, return SAME with direct or closure justification.
3. If the component-pair relation is contested/held, return UNRESOLVED with CONTESTED or HELD, retaining all grounds. A direct contested/held pair cannot be bypassed by another path.
4. If an unopposed authorized negative ground exists for the pair or is projectable between the two accepted components, and the required checks of every pair across them are complete, return DISTINCT with direct or closure justification. If a check is unfinished, return UNRESOLVED with CHECK_INCOMPLETE and keep the ground. This permits an unopposed explicit exclusion inside a quarantined proposal (e.g., A–C) while other edges remain contested.
5. Otherwise return UNRESOLVED. Primary reason priority: CONTESTED (material conflict or quarantined for contradiction), HELD (hold/quarantine due solely to hold), CHECK_INCOMPLETE (required computation or closure authorization incomplete), INSUFFICIENT (assessed, no sufficient warrant), NOT_EVALUATED (not assessed and no closure/exclusion). Keep additional flags and distinguish a hypothesis that lacks facts from one not processed.

An unevaluated pair may be SAME or DISTINCT by authorized closure or a generic constraint discovered during the mandatory consistency pass. Candidate omission alone is never negative evidence. A HOLD prevents determinations for the held pair until lifted, including via closure; its use may quarantine connected proposals. The conservative cluster-pair projection rule is intentionally stricter than the predecessor.

#### History is kept whole

A contradiction or a retraction changes only what is concluded. It never removes or alters a claim, an evidence item or an earlier determination. Each stays on record with its source, and a new determination is appended that names the one it supersedes and the claim or event that caused the change. Like a chain of custody, the record shows what was held, on what grounds, and when and why that changed. "Retracted" and "withdrawn" in this document mean no longer relied on, never deleted.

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

Scope, intended referent type, cardinality, issuing authority, reuse rule, assignment interval, source reliability and estimated error rate (when available) are separate metadata. A scheme is declared by its issuing authority, or qualified from the data under Appendix A. An undeclared scheme is an ordinary descriptive feature. A functional/inverse-functional declaration supplies a conditional semantic constraint under admitted premises, not an infallible identity assertion. Contradictory or unreliable scheme data may be contested. No infinite weight is permitted in the statistical model; where error bounds cannot support a finite estimate, use a semantic assessment or unknown rather than a fabricated weight. A scheme that is inverse-functional only within a validity window must not justify identity from disjoint windows.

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
| ERS-R-18 | DISTINCT SHALL require an admitted positive ground for non-co-reference, not low similarity or absent support, and completed required checks. | Dissimilar descriptions alone, without a policy-authorized exclusion or calibrated opposition, produce DISTINCT. Or an exclusion is issued while a required check for that pair is unfinished. |
| ERS-R-19 | Every policy view SHALL satisfy P-1 through P-3. | Property test generates a pair that is both SAME and DISTINCT, a non-transitive SAME relation or a DISTINCT propagation inconsistency. |
| ERS-R-20 | A component with an admitted internal distinctness ground SHALL be quarantined. | A–B and B–C have positive warrants; A–C has an unopposed admitted exclusion. Any internal SAME falsifies; A–C remains DISTINCT unless contested. |
| ERS-R-21 | A component with material unresolved contrary evidence SHALL NOT be accepted. | A–C has material calibrated opposition but no authorized negative ground; an accepted A–B–C cluster falsifies. |
| ERS-R-22 | Closure SHALL require independent connecting warrants and a completed cluster certificate; missing direct positive evidence alone SHALL NOT prohibit authorized proof closure. | A–B, B–C have independently grounded warrants, and policy enables certified closure; A–C is not directly evaluated. Failure to produce A–C SAME after all checks pass falsifies. Conversely, absent certificate or an internal hold must prevent SAME. |
| ERS-R-23 | Outcomes SHALL be independent of ingestion, traversal and evaluation order for equivalent pinned inputs and coverage. | Shuffle canonical-equivalent observations; states differ. |
| ERS-R-24 | Determinations SHALL cite exactly one policy version; assessments SHALL be policy-independent. | Change only the acceptance policy; an existing assessment is overwritten or a determination lacks a policy reference. |
| ERS-R-25 | Every SAME and DISTINCT determination SHALL have a replayable justification, including closure scope where applicable. | Replay pinned premises, rules, policy and certificate; the stated conclusion cannot be reproduced. |
| ERS-R-26 | Retraction SHALL trigger reference-mode recomputation and withdrawal of unsupported determinations. | Retract the sole independent support for B–C; an A–C closure determination persists without alternative support. |
| ERS-R-27 | Determination and evidence history SHALL be append-only and queryable by transaction time. A contradiction or retraction SHALL NOT remove or alter any claim, evidence item or earlier determination, and the superseding determination SHALL name its cause. | Contradict a claim behind an accepted match. An earlier state that cannot be reproduced, a missing or altered claim, or a superseding determination with no cause falsifies. |
| ERS-R-28 | Adjudications SHALL be attributed, scoped, and policy-evaluated; an active HOLD or unresolved adjudication conflict SHALL prevent bypass through closure. | Hold A–C while A–B and B–C are warranted; A–C becomes SAME. Or an adjudicated SAME silently overrides an admitted exclusion. |
| ERS-R-29 | Explanation SHALL distinguish missing facts, incomplete computation, conflicting grounds, inadmissibility, and hold conditions. | A query with skipped constraints returns only a numeric score or claims that no contradictions exist. |

### 8.4 Domain independence and semantic input

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-30 | The same core SHALL resolve across supported foundational categories without application-specific matching rules, training, or lifecycle models. | Run person, material-object and process fixtures using the same core binary and foundational contracts; any requires an employment, shipping or equipment rule. |
| ERS-R-31 | Unsupported or missing semantic mappings SHALL remain explicit and SHALL NOT be inferred from application field labels alone. | Rename an opaque predicate to `locatedAt`; physical presence is inferred without a mapping. |
| ERS-R-32 | Semantic-equivalent input renaming SHALL preserve outcomes under exhaustive equivalent evaluation. | Rename all application symbols and IDs consistently, preserving contracts and structure; corresponding results change. |
| ERS-R-33 | The required computation SHALL be executable locally without external infrastructure, a statistical model or any deployment extension. | Disconnect network and disable model, database, services and extensions; a required semantic fixture cannot complete. |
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
| ERS-R-49 | Incomplete required computation SHALL prevent both SAME and DISTINCT, and be distinguishable from open-world missing facts. | A budget stops a necessary cluster constraint check; the cluster is accepted as coherent. |
| ERS-R-50 | Negative propagation SHALL preserve component-level consistency and SHALL NOT bypass a conflicting positive claim, incompatible typing or HOLD. | A=B accepted; A distinct from C; B–C held. A–C is propagated while B–C is left held, violating P-3. Or pairs across the same two components get different primary reasons. |
| ERS-R-51 | Every derived evidence item SHALL preserve traceable source roots and dependencies across tiers. | A single source assertion is transformed into descriptive, relational and temporal evidence and counted as three independently rooted observations. |
| ERS-R-52 | The core SHALL accept and report semantically impoverished input as unresolved or degraded rather than invent missing observations. | A graph contains only indistinct labels; engine invents locations or process participation to reach SAME. |
| ERS-R-53 | Reference execution SHALL use deterministic, pinned snapshots and locally available semantic configuration, and SHALL give identical output bytes in a browser and in Node.js. | Repeat equivalent input with a different network condition, clock, storage adapter or runtime; any output byte changes. |
| ERS-R-54 | The service SHALL expose tier-specific and cluster-specific evaluation outcomes and benchmark uncertainty. | Benchmark output reports only a global match score, concealing failed constraint or candidate recall tests. |
| ERS-R-55 | Retraction SHALL account for cross-hypothesis derivation dependencies. | Withdraw an anchor's sole grounding premise; a target determination depending on that anchor remains accepted without alternative support. |
| ERS-R-56 | The service SHALL distinguish identity of an entity from identity of its representation, account, carrier, role or process participant. | Same content in two carriers is used to conclude carrier identity, or same holder is used to merge two accounts. |
| ERS-R-57 | Alternative distinct-entity explanations SHALL remain expressible for defeasible warrant; the policy SHALL identify its permitted risk and scope. | A shared project/anchor pattern is treated as logically eliminating the possibility of two participants. |
| ERS-R-58 | Logical constraints and proof applicability SHALL be versioned, independently inspectable and free of mandatory application-specific rules. | A changed hidden business rule changes the result while all manifest versions remain unchanged. |
| ERS-R-59 | The required core SHALL minimize unnecessary sensitive values in its outputs and SHALL preserve source pointers separately from displayable evidence. | Default view emits raw sensitive identifiers not needed for its declared purpose. Detailed access and retention enforcement remains a deployment requirement (OI-4). |

### 8.7 Identifier schemes qualified from data

ERS-R-60 to ERS-R-70 are in Appendix A.9.

### 8.8 Place in the pipeline

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-71 | ERS SHALL take evidence only from inputs declared as claims, and SHALL refuse any other input with a stable code. | Supply an operational edge file or an identity view as input. Any assessment that uses it falsifies. |
| ERS-R-72 | Two references with known types SHALL be comparable unless those types are disjoint in the pin or declared incompatible, and SAME SHALL NOT add a type to either node. | An Agent and a Person agree on an admitted key. Inadmissible or TYPE_UNDETERMINED falsifies, and so does any output that types the Agent as a Person. |
| ERS-R-73 | The identity view SHALL place each reference in exactly one cluster, SHALL list split nodes, and SHALL NOT present an unevaluated pair as distinct. | A reused identifier gives one node two references in different clusters. A view that omits the node from the split list falsifies. |
| ERS-R-74 | Omission of a claim from a later extract SHALL NOT remove or weaken it as identity evidence. Only a contradiction or a retraction SHALL do so. | March's extract gives an admitted matching key and September's complete extract omits the record. Loss of SAME falsifies. Then add a conflicting birth date declared functional and unchanging: SAME remaining falsifies. |
| ERS-R-75 | A policy SHALL admit a data-qualified scheme only by stating a key floor, and only where the scheme's p⁻ meets it. | A QUALIFIED scheme with p⁻ of 0.985 is used under a policy with no key floor, or with a floor of 0.99. SAME falsifies. |
| ERS-R-76 | Text that the projection keeps only as written SHALL NOT be read as a designator or as a value of any scheme. | Two people have "TBD" in an admitted key field. Any positive evidence from it falsifies. |
| ERS-R-77 | `register` SHALL turn the projection's files into the snapshot by the procedure of section 4.5, and the same files SHALL give the same snapshot digest. | Register the projection standard's worked example in a browser and in Node.js. Different digests falsify. Change one byte of the trace: acceptance falsifies. |
| ERS-R-78 | Policies, adjudications and retractions SHALL be separate, pinned inputs, and SHALL NOT count as observations. | One adjudicated SAME is also counted as corroborating evidence for that pair. |
| ERS-R-79 | A split node SHALL be left out of every cluster before a representative is chosen, and a cluster key SHALL be computed from the encoding in section 4.6. | Two intervals of node A fall in clusters with B and with C. A view in which A stands for either falsifies. |
| ERS-R-80 | An undated scheme SHALL warrant a match only under a policy that names it as admitted without dates, and the determination SHALL say that validity was not checked. A reading time SHALL NOT stand in for an interval. | A badge number is read in two sources on one day, with no intervals, under a policy that does not name the scheme. SAME falsifies. Under one that does, a SAME without the note falsifies. |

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
| F-19 No-infrastructure parity | Run same canonical inputs with no network, database, statistical or AI model, in browser and Node | Identical bytes in every output file |
| F-20 Candidate coverage | A true synthetic proof pair is excluded by exact-label blocking but surfaced by a second independent generic strategy | No negative determination from omission; candidate recall report exposes the loss |
| F-21 Unknown and contradictory data | Two source assertions give conflicting type or time facts; unrelated hypothesis has no evidence | Conflict visible and localized; no unrelated entailed identity |
| F-22 Qualitative controls | QW-1 evidence consists of copied descriptions, one anchor counted twice or missing coverage | No qualitative acceptance; independently grounded complete synthetic counterpart passes only when enabled under its policy |
| F-23 Partial interval uncertainty | Whole presence in disjoint regions whose uncertain time intervals may but need not overlap | Unknown/possible conflict, not G-04 definite exclusion |
| F-24 Invariance across purposes | Same assessment is evaluated by strict and synthetic exploratory policies | Assessment unchanged; determinations separate; no claim that identity itself varies |
| F-25 Non-designator positive proof | A and B are purported bearers of the same independently grounded specifically dependent particular Q; admitted semantics give Q exactly one bearer at the relevant time; names and identifiers do not match or are missing | G-02 produces a conditional positive identity proof from relational semantics; strict SAME if consistency checks pass; no statistical or domain model |
| F-26 Shared type versus shared particular | A and B bear two distinct or unresolved role instances of the same role type | No unique-bearer proof of A=B; a shared class is not a shared particular |
| F-27 Pre-existing contradiction | One reference has internally incompatible location assertions regardless of whether A=B | Data-quality conflict or contest, not an equality-dependent proof of DISTINCT between A and B |
| F-28 Broad and narrow type | A Jira user typed Agent and an HR record typed Person agree on a key admitted by the policy | Admissible; SAME; neither node gains a type |
| F-29 Broad type between incompatible types | A Person matches an Agent, and that Agent matches an Organization, on two different admitted keys | No SAME. Person–Organization UNRESOLVED/INADMISSIBLE; the other two pairs UNRESOLVED/CONTESTED |
| F-30 Contradicted key | A pair agrees on an admitted key, and its values for a declared functional, unchanging attribute such as birth date differ | UNRESOLVED/CONTESTED; both grounds retained |
| F-31 Withdrawn key | A scheme fails requalification after a pair was accepted on it alone | The pair returns to UNRESOLVED/INSUFFICIENT in the next view; history retained |
| F-32 Wrong layer | An operational edge file is supplied as input | Refused with a stable code; no determination |
| F-33 Mixed conflict | A–B positive; A–C positive and excluded; B–C held | A–B SAME. A–C and B–C both UNRESOLVED/CONTESTED, in every order of the three; B–C also flagged HELD |
| F-34 Unfinished exclusion | An admitted exclusion, and a required check for the pair not run | UNRESOLVED/CHECK_INCOMPLETE; the exclusion is kept |
| F-35 Undated key | Two references agree on a qualified badge number with no intervals | UNRESOLVED/INSUFFICIENT where the policy does not admit the scheme without dates. SAME, marked *validity not checked*, where it does |
| F-36 Key moved below the floor | F-30, and then the policy's floor is raised above p⁻ | CONTESTED, then DISTINCT. The assessment is unchanged |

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

Privacy and authorization are separate from identity. A SAME decision cannot authorize access to records or transfer permissions. The evidence log may contain identifying relationships and sensitive values even without SSNs; core outputs should minimize disclosure and deployments must enforce purpose-based access, retention, auditing and appropriate data handling before live enterprise use. Synthetic fixtures are the default before these controls are ratified.

## 11. Implementation checkpoints and evaluation

### 11.0 Which parts current claims can exercise

This is information about coverage, not a build plan. Claims in this pipeline carry types, designators and relations. They do not carry physical presence, existence limits, whole-process extents or role particulars shared between records.

| Has input from current claims | Has no input until a source supplies it |
| --- | --- |
| G-01, G-02 for identifiers, G-03, G-06, G-07, G-11, G-12 | G-02 for unique bearers, G-04, G-05, G-08, G-09, G-10 |
| The strict policy with a key floor; the state function and cluster checks (section 5.7) | QW-1 and the exploratory policy; the statistical adapter and `calibrated/1` |
| Key qualification (Appendix A); the claims input and the identity view (sections 4.5 and 4.6) | |

The checkpoints below are acceptance conditions for whoever implements this specification.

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
- **L-10. Data protection.** The evidence log can expose sensitive relationships and histories; deployment safeguards remain open and mandatory before live use.
- **L-11. Statistical sparsity.** Without sufficient verified examples, bounds may be wide. The service operates without a statistical model but may resolve fewer ambiguous cases.
- **L-12. Formal verification.** The state function has been tested on a small model, exhaustively for three references and at random for four to six (Appendix D.5). It has not been proved, and no service fixture has been executed. The rules still require property-based testing and adversarial review, especially negative projection, anchor dependencies and closure.
- **L-13. Duplicates can hide a good key.** The tests in A.3 need 99.5% of values to be unique. A source in which 1% of records are duplicates fails Q-1 and Q-6 even when the identifier is perfect. The failure is safe, since the key is merely not trusted, but it falls on the sources that most need resolution. An issuer declaration avoids it; calibrating the thresholds (D-17) may too.
- **L-14. Small populations cap what a data-qualified key can do.** With 100 clean audited pairs p⁻ is 0.963. A floor of 0.985 needs 253: with 246 the value rounds to 0.985 but is 0.98462, and fails. A policy with a higher key floor needs an issuer declaration, an adjudication or more pairs.
- **L-15. Unmarked shared accounts.** An account used by several people, and marked by nothing, is resolved as one agent. A wrongly asserted type can likewise make a true hypothesis inadmissible, and ERS cannot detect either.
- **L-16. Node identifiers can expose keys.** Where a source node's identifier contains the key value, quoting that node exposes the value (A.8).

## 13. Decisions for ratification and open items

### 13.1 Decisions retained or revised

| ID | Decision | Proposed | Alternative / issue |
| --- | --- | --- | --- |
| D-1 | Does ERS issue determinations? | Yes, policy-indexed information artifacts; no unconditional semantic identity assertions | Hypotheses only |
| D-2 | Unit of determination | Pair state backed by certified component hypotheses and combined-history checks | Joint partition model or different conservative clustering |
| D-3 | Required scoring core | Generic semantic evidence and proof; optional statistical adapter | Mandatory calibrated statistical scoring (not recommended for domain independence) |
| D-4 | Grounds for DISTINCT | Admitted positive non-identity grounds, once the required checks are done; optional calibrated opposition only under a separately ratified rule | Permit any score below threshold (not recommended) |
| D-5 | Category order | Multi-category core fixtures before operational Person pilot | Person-only engine first (does not establish domain independence) |
| D-6 | Shortcut edge | Derived per-policy `ers:coRefersWith` with replayable determination pointer | Determination nodes only |
| D-7 | Quarantine | Whole proposed component, with diagnostic partition suggestions only | Governed optimization for conflict repair after reference mode |
| D-8 | Name and namespace | ERS-RS-CORE retained; example namespace until ratified | Assign permanent namespace |
| D-9 | Core execution contract | Browser and Node.js execution over local files; state and infrastructure external. **Decided** by the owner's Edge Canonical rule, 2026-12-31. Language and interface remain open | None |
| D-10 | Multi-tier model | Descriptive, relational and spatiotemporal peers; ontology cross-cutting | Fixed sequential tiers (not required) |
| D-11 | Practical qualitative warrant | Permit explicit purpose-scoped semantic warrant predicates; strict proof route is default until qualitative policy is ratified | Proof/statistics only, or alternative non-numeric warrant scheme |
| D-12 | Domain independence | No required domain-specific matching rules, lifecycle knowledge, model or external AI; semantic mappings and scoped contracts are inputs | Domain plug-ins as mandatory inference logic (rejected in proposed core) |
| D-13 | Closure authorization | Explicit policy and completed semantic cluster certificate; HOLD not bypassable | Different cluster/hold rules, with invariants maintained |
| D-14 | Unknown and conflict | Explicit UNRESOLVED reasons and separate applicability/coverage | Forced binary determination (not recommended) |
| D-15 | Semantic rule catalog | Named, bounded and versioned generic rules; no unrestricted inconsistency explosion | General-purpose ontology reasoning adapter with equivalent safeguards |
| D-16 | May a key qualified from data establish SAME by itself? | Yes, under a policy that states a key floor, as a premise of G-02 (section 5.6). **Decided** by the owner, 2026-12-31, provided the match can later be shown false (A.7) | None |
| D-17 | Default thresholds for qualifying a key (was draft.2 D-9) | The values in A.3 and A.5, to be calibrated on real sources | Leave every threshold unset until calibrated |
| D-18 | Is a contradicted key match CONTESTED? (was draft.2 D-10) | Yes, when the key meets the policy's floor and so is a warrant. Below the floor the key warrants nothing, and the exclusion stands alone (A.6). The 0.2.0 state function already gives this, so no amendment is needed | None proposed |
| D-19 | May a key qualified from data ever ground DISTINCT? (was draft.2 D-11) | Only when someone separately declares it functional | Never; or also when measured, once a procedure for that is written |
| D-20 | Can an Agent match a Person, and more generally a broad type a narrow one? | Yes, unless the types are disjoint or declared incompatible (section 3.6). **Decided** by the owner for Agent and Person, 2026-12-31 | None for Agent and Person |
| D-21 | Do claims dropped from a newer complete extract still count as identity evidence? | Yes, unless contradicted or retracted (section 4.5). **Decided** by the owner, 2026-12-31 | None |
| D-22 | What is built first? | **Withdrawn** 2026-12-31. This project finishes the specification and builds nothing | None |

All decisions are proposals in this artifact, except D-9, D-16, D-20 and D-21, which are decided, and D-22, which is withdrawn. D-10 and D-12 reflect the direction explicitly requested by the owner; the exact contracts, algorithms, policies and default behavior still need approval. The proposed qualitative template and its disabled production default are authoring decisions made to avoid unsupported identity certainty.

### 13.2 Open items

- **OI-1.** Confirm CCO 2.2, pin exact BFO/CCO artifacts and verify concrete IRIs, categories and relation semantics; validate the contract mapping, rather than treating provisional labels as normative ontology assertions.
- **OI-2.** Choose interval estimation and sparse-cell treatment for optional m/u/prior calibration; specify uncertainty propagation and compatible-population checks.
- **OI-3.** Define optional non-identity hint vocabulary and ensure hints cannot be promoted to determinations.
- **OI-4.** Ratify purpose policies, privacy, access control, retention and source-pointer handling before production use.
- **OI-5.** Define independent benchmark labeling protocol, uncertain labels and evaluation metrics/thresholds by purpose.
- **OI-6.** Pin JSON-LD processing/canonicalization, validation schema and deterministic handling of blank nodes and reference IDs.
- **OI-7.** Formalize and implement interval/region semantics including precision, uncertain boundaries and spatial reference systems; identify minimal supported calculations.
- **OI-8.** Define minimal executable relational path and historical-pattern extraction procedures, grounded anchor resolution and noncircular joint-hypothesis handling. The present contract defines required outputs, not every algorithm.
- **OI-9.** Ratify or replace QW-1, specify permitted generic patterns and evidence independence criteria, and evaluate their reliability for any intended practical use. Until then, no production qualitative acceptance.
- **OI-10.** Mechanically test the state algebra, reason priority, budget exhaustion, component-pair projection and closure properties with generated cases and independently replayable certificates.
- **OI-11.** Define source/premise trust descriptors, mapping uncertainty, contradictory adjudications, and policies for admitted versus contested premises.
- **OI-12.** Define implementation interfaces, canonical deterministic budgets and browser/Node parity fixture harness; determine incremental invalidation only after reference-mode validation.
- **OI-13.** Write the audit protocol for Appendix A: sample size, which attributes may corroborate, and who rules on a contradicted pair.
- **OI-14.** Confirm HMAC-SHA-256 as the keyed digest (A.8), and say who holds the secret.

## 14. References and provenance of this revision

### 14.1 Revision basis

- ERS-RS-CORE 0.1.0-draft.1 (December 5, 2026), supplied Markdown specification. Source for the retained realist stance, policy-indexed determinations, evidence/history architecture, Fellegi–Sunter-style mathematics and requirement ID lineage.
- December 2026 project discussion: practical recognition of co-reference via history; owner direction that the core be generically semantic, with no domain knowledge; three-tier descriptive, relational and spatiotemporal critique. Source of the architectural expansion in this revision.

- ERS-RS-CORE 0.1.0-draft.2 (December 15, 2026). Source of Appendix A. Held in ariadne as `docs/03-specifications/ERS-RS-CORE_v0.1.0-draft.2.md`.
- ERS-RS-CORE 0.2.0 (December 6, 2026). Base of this version.
- Draft pipeline architecture (December 31, 2026). Source of the claims input, the identity view and the Edge Canonical rule.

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

## Appendix A — Identifier schemes qualified from data

Status: PROPOSED. Written 2026-12-15 on 0.1.0 and adapted here to 0.2.0. Extends section 6.4. Appendix D.3 lists what changed.

### A.1 Purpose

Section 6.4 gives extra weight to an identifier only when its scheme is declared. A declaration can come from the authority that issues the identifier. This appendix defines the second route: a pair of columns earns the standing of a declared scheme from the data itself. A tax identifier, an employee number or an email address held in two sources is the typical case.

One strong key can warrant SAME without other evidence. Warrant depends on the strength of the grounds, not on how many items there are. What the appendix controls is how a column comes to be trusted as such a key.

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
| Density D(A) | \|V(A)\| ÷ \|S(A)\|, where S(A) is the smallest value space that holds the observed values: the range from minimum to maximum for integers, every string the format allows for fixed formats, unbounded for free text. Density is 0 for an unbounded space | Sequences and small codes, whose values overlap with anything |

**On a column pair**

| Measure | Definition | What it detects |
| --- | --- | --- |
| Shared values M | V(A) ∩ V(B) | — |
| Containment C(A→B) | \|M\| ÷ \|V(A)\| | How much of A reappears in B. It is directional: a small system is often a subset of a large one. |
| Chance overlap X | \|V(A)\| × \|V(B)\| ÷ \|S\| | Matches expected if the two columns were unrelated draws from the space |
| Lift L | \|M\| ÷ X | Overlap far beyond coincidence. Not defined where S is unbounded |
| One-to-one rate O | Share of values in M that sit on exactly one record in each source | Keys that fan out |

**From the precision audit**

A sample of key-agreeing pairs is drawn. To keep it repeatable, pairs are ordered by the SHA-256 of a caller-supplied seed and the pair's identifier, and the first n are taken. The declaration names the kinds of pair sampled: between the two sources, or within one. The bound covers only those kinds. Each sampled pair is *confirmed*, *contradicted* or *unverifiable* by attributes that are not derived from the key.

| Measure | Definition |
| --- | --- |
| Audited precision p | confirmed ÷ (confirmed + contradicted) |
| Lower bound p⁻ | The lower end of the two-sided 95% Wilson interval on p. It uses only basic arithmetic and square root, so every runtime gives the same value. The constant is 1.96, and the formula is evaluated in the order `check.mjs` has it, in double precision. Comparison with a floor uses the unrounded value. With nothing confirmed or contradicted there is no bound |
| Error bound ε⁺ | 1 − p⁻. This is the scheme's error rate for section 6.4. |

Unverifiable pairs are reported and are not counted as confirmed.

### A.3 Qualification tests

Thresholds are parameters of the qualification. The defaults shown are proposals and are not calibrated (D-17).

| ID | Test | Passes when | Proposed default |
| --- | --- | --- | --- |
| Q-1 | Uniqueness | U(A) and U(B) are both at least u_min | u_min = 0.995 |
| Q-2 | Sparsity | D(A) and D(B) are both at most d_max | d_max = 0.01 |
| Q-3 | Same referent | In each source's accepted mapping, the value designates the record's own subject, not a related party, and the two subjects have comparable types (section 3.6) | Not a threshold |
| Q-4 | Containment | C(A→B) or C(B→A) is at least c_min | c_min = 0.5 |
| Q-5 | Lift | L is at least l_min. Not applicable where S is unbounded; the declaration says so and the audit carries the weight | l_min = 1,000 |
| Q-6 | One-to-one | O is at least o_min | o_min = 0.995 |
| Q-7 | Audited precision | An audit exists, and no audit attribute is derived from the key. Each policy then compares p⁻ with its own key floor | Key floor set per policy |

**Outcomes**

- **QUALIFIED:** Q-1 to Q-7 pass, or Q-5 is not applicable and the rest pass. A versioned scheme declaration is issued. It records the two columns, the normalization, the sentinel list, every measure, the audit sample and its seed, the population and the date.
- **PROVISIONAL:** Q-1 to Q-6 pass and there is no valid audit, or every audited pair was unverifiable. The column pair is an ordinary feature.
- **NOT QUALIFIED:** any of Q-1 to Q-6 fails. The column pair is an ordinary feature, and the failing test is recorded. A test whose divisor is zero fails: an empty column, or two columns with no value in common. For Q-5, S is the one value space the scheme's declaration states for both columns; if they state different ones, Q-5 fails.

### A.4 What the data can and cannot establish

| Property | Can the data show it? | Rule |
| --- | --- | --- |
| One particular per value (inverse-functional) | Yes, within the measured population: Q-1, Q-6 and the audit | A qualified scheme is inverse-functional for that population |
| One value per particular (functional) | Not from uniqueness. | Not assumed. A data-qualified scheme supplies no distinctness ground unless someone separately declares it functional. |
| Values are never reassigned | Only where the sources carry validity intervals | Without intervals, only someone who knows the scheme can say so. The declaration records that, or that nobody has, and policies choose whether to admit an undated scheme |
| Both columns identify the same kind of thing | No. An employee's email and a manager's email overlap equally well. | Taken from the mapping (Q-3) |
| The scheme will hold as the population grows | No. The measures describe one population at one time. | The declaration is scoped to its population (CW-4) and requalified under A.7 |

The second row is the asymmetry that matters most in practice. Agreement on a qualified key supports SAME. Disagreement on it supports nothing until functionality is shown.

### A.5 Value rules

- **Normalization.** The declaration names the canonical form. Comparison is on canonical values only.
- **Sentinels.** A value is a sentinel when it matches the declaration's sentinel list (all one digit, known test ranges, role or team mailboxes, accounts the source marks as shared, service or bot) or sits on more than f_max records in either source. Proposed default: f_max = 3.
- **Effect.** A sentinel value yields no identifier evidence. For those records the attribute is an ordinary feature.

A value shared by two or three records in one source is not a sentinel. Within a single source that is exactly what a duplicate looks like, and it is evidence for those records.

### A.6 Use on a pair

1. **Evidence item.** Two references that agree on a QUALIFIED scheme get one evidence item from G-02: tier descriptive, kind entailment, status established-under-premises. It cites the declaration version as a premise and carries p⁻. The pair must be of a kind the audit covered. Where validity intervals exist, they must overlap. Where either reference has none, the agreement counts only if the policy names the scheme as admitted without dates. The determination then says that validity was not checked. Otherwise it is an ordinary comparison, as in step 3. The audit gives some protection: a sampled pair in which a value had passed to someone else counts as contradicted and lowers p⁻. The review would also require a declaration that values are never reassigned. That is for the owner to decide, because D-16 accepts a key match that may later be shown false. The day a source was read never stands in for an interval: a badge can change hands between two readings, or on one day.
2. **Sufficiency.** The key alone warrants SAME under policy p when the policy states a key floor and p⁻ meets it (section 5.6). Admissibility and the cluster checks of section 5.7 still apply.
3. **Below the floor.** The agreement is an ordinary descriptive comparison. It is recorded, and it is not a warrant. The assessment holds the proof and the scheme's p⁻. The comparison with the floor belongs to the determination, so a new floor changes the conclusion and not the assessment.
4. **Contradiction.** A pair that agrees on a scheme meeting the floor and also has an admitted negative ground or material opposition is CONTESTED under section 5.7, and is reported for adjudication. The cases, with no other grounds and no hold:

   | Conditions | Determination |
   | --- | --- |
   | Key at or above the floor, checks complete | SAME |
   | The same, and an admitted exclusion | UNRESOLVED / CONTESTED |
   | Key below the floor, and an admitted exclusion | DISTINCT |
   | Key below the floor, and material opposition alone | UNRESOLVED / INSUFFICIENT |
   | Key withdrawn, nothing else | UNRESOLVED / INSUFFICIENT |
5. **Disagreement.** Differing values are not evidence unless the scheme is separately declared functional (A.4).
6. **With a statistical model.** Where the optional adapter of section 6.1 is used, the scheme may also enter the model. Under the candidate-space regime, with the scheme as the candidate mechanism, the prior for a key-agreeing pair is the audited precision and the key scores zero as a feature. Under the full-space regime its weight is the audited log-odds minus the prior. The model and the G-02 proof are separate routes and are never added together.

The size of the audit limits what a key can do alone. With no contradicted pairs:

| Clean audited pairs | p⁻ | The same in log-odds |
| --- | --- | --- |
| 100 | 0.963 | 4.7 bits |
| 246 | 0.9846 | 6 bits |
| 253 | 0.98504 | 6.04 bits |
| 984 | 0.996 | 8 bits |
| 3,934 | 0.999 | 10 bits |

Accepting on p⁻ is the same rule as accepting on log₂( p⁻ ÷ (1 − p⁻) ), the form used in 0.1.0-draft.2. Only p⁻ is compared.

### A.7 Requalification

- **Who decides.** The core has no clock or scheduler, so the caller decides when to requalify. Each run reports what the caller needs for that.
- **When it is due.** A source is reloaded or grows beyond a stated fraction; a period the caller chooses passes; or the contradiction rate (contested key-agreeing pairs ÷ key-agreeing pairs that have other evidence) exceeds ε⁺. With no such pairs there is no rate, and the report says so.
- **Failure.** A failed requalification withdraws the declaration version. Evidence items citing it are retracted and states are recomputed under section 5.7 (P-5).
- **One match shown false.** The scheme may still be sound when a single match is wrong. Retracting the wrong assertion, or an authorized DISTINCT or HOLD adjudication, ends SAME for that pair. If the key agreement still stands against a DISTINCT adjudication, the pair is CONTESTED (section 5.7). The next identity view omits the match, and the earlier one stays in history.
- **Feedback.** Adjudications of contested key-agreeing pairs are reported beside the next audit. They are not added to its random sample, because they were picked for being in doubt and would bias the bound.

### A.8 Protecting identifier values

- No file ERS writes contains a value from a qualified scheme, and that includes its normalized snapshot. In place of the value it holds the scheme, a keyed digest and a pointer to the source. The value stays in the source.
- The proposed digest is HMAC-SHA-256 over the canonical value, which browsers and Node.js both provide. The caller supplies the secret. Outputs name the secret by an identifier and never contain it (OI-14).
- ERS quotes source node identifiers unchanged. If one contains the key value, ERS reports that and cannot repair it. The fix is in how nodes are named upstream.
- Uniqueness, containment and the one-to-one rate can be computed on keyed digests, so sources can exchange digests in place of values. Density needs only the format and range, which each source can state.
- This is a minimum and not a privacy design (OI-4).

### A.9 Requirements

All are PROPOSED. Appendix D.1 gives the numbers these had in 0.1.0-draft.2.

| ID | Requirement | Falsifying fixture |
| --- | --- | --- |
| ERS-R-60 | An identifier SHALL be treated as belonging to a declared scheme only when the scheme is declared by its issuing authority, with its error rate or the statement that none is known, or is QUALIFIED under this appendix. | A column pair that passes Q-1 to Q-6 with no audit. Any identifier evidence item for a pair under it falsifies. |
| ERS-R-61 | A column whose density exceeds d_max SHALL NOT qualify. | Two auto-increment columns, each 1 to 5,000, with complete overlap. QUALIFIED falsifies. |
| ERS-R-62 | A sentinel value SHALL NOT yield identifier evidence. | Two records sharing an all-zero identifier that sits on 40 records. An identifier evidence item falsifies. |
| ERS-R-63 | No column-level measure SHALL appear in, or alter, a pair's assessment. | Raise containment from 0.90 to 0.99 with the audit unchanged. Any changed pair assessment falsifies. |
| ERS-R-64 | The scheme's error bound SHALL be the conservative bound of the audit, and unverifiable pairs SHALL NOT count as confirmed. | A sample of 500 in which 300 are unverifiable and 200 confirmed. A bound computed on 500 falsifies. |
| ERS-R-65 | No audit attribute SHALL be derived from the candidate key. | Audit an email key using a username generated from the email. Acceptance of the audit falsifies. |
| ERS-R-66 | A column pair whose mapped referents have incomparable types (section 3.6), or differ in role, SHALL NOT qualify. | `manager_email` against `employee_email` with containment 0.9: QUALIFIED falsifies. An Agent and a Person column that both designate the record's own subject: failure on Q-3 falsifies. |
| ERS-R-67 | A data-qualified scheme SHALL NOT supply a distinctness ground unless it is separately declared functional. | Two references with different values under such a scheme and no other ground. DISTINCT falsifies. |
| ERS-R-68 | A pair that agrees on a qualified scheme whose p⁻ meets the policy's floor, and has an admitted negative ground or material opposition SHALL be UNRESOLVED with reason CONTESTED. | Same key, and different values of a birth date declared functional and unchanging. SAME falsifies; so does any reason other than CONTESTED. |
| ERS-R-69 | Withdrawing a scheme declaration SHALL retract every evidence item that cites it and trigger recomputation. | Fail a requalification after pairs were accepted on the key alone. Any such pair remaining SAME falsifies. |
| ERS-R-70 | No ERS output SHALL contain an identifier value from a qualified scheme, except inside a source node identifier it quotes, which it SHALL report. | Search every ERS output for each value in the source key column. A hit outside a quoted and reported source node identifier falsifies. |

### A.10 Worked example

The figures are invented to show the arithmetic. Two sources each hold a nine-digit tax identifier, so the value space is 10⁹.

| Measure | HR | Payroll | Test | Result |
| --- | --- | --- | --- | --- |
| Records with a value, sentinels removed | 2,994 | 3,180 | — | — |
| Distinct values | 2,994 | 3,176 | — | — |
| Uniqueness | 1.000 | 0.999 | Q-1, at least 0.995 | Pass |
| Density | 0.000003 | 0.000003 | Q-2, at most 0.01 | Pass |
| Referent | Person, record's own subject | Agent, record's own subject | Q-3 | Pass |

| Pair measure | Value | Test | Result |
| --- | --- | --- | --- |
| Shared values | 2,695 | — | — |
| Containment, HR in Payroll | 0.90 | Q-4, at least 0.5 | Pass |
| Chance overlap | 0.0095 values | — | — |
| Lift | about 283,000 | Q-5, at least 1,000 | Pass |
| One-to-one rate | 0.999 | Q-6, at least 0.995 | Pass |
| Audit: 500 sampled, 12 unverifiable, 486 confirmed, 2 contradicted | p = 0.996, p⁻ = 0.98518 | Q-7, then the key floor | p⁻ = 0.98518 |

The scheme is QUALIFIED with an error bound of 0.015. A key match alone warrants SAME under a policy whose key floor is 0.985 or lower. A policy with a floor of 0.996 needs a larger audit, an issuer declaration or an adjudication.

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

D-16 to D-19 are in section 13.1. OI-13 and OI-14 are in section 13.2.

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

## Appendix C — Migration ledger from 0.1.0 to 0.2.0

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

## Appendix D — Changes from 0.2.0

Everything not listed here is the text of 0.2.0. No 0.2.0 requirement, decision or open item was removed or renumbered.

### D.1 New numbers for what came from 0.1.0-draft.2

| Draft.2 | Here | Change to the text |
| --- | --- | --- |
| ERS-R-30 | ERS-R-60 | An issuer's error rate may be unknown, as in 0.2.0 section 6.4 |
| ERS-R-31 | ERS-R-61 | None |
| ERS-R-32 | ERS-R-62 | None |
| ERS-R-33 | ERS-R-63 | None |
| ERS-R-34 | ERS-R-64 | None |
| ERS-R-35 | ERS-R-65 | None |
| ERS-R-36 | ERS-R-66 | **Meaning changed:** types must be comparable, not equal |
| ERS-R-37 | ERS-R-67 | **Meaning changed:** functionality must be declared; "or measured" removed |
| ERS-R-38 | ERS-R-68 | Restated with the 0.2.0 contest rule in place of a numeric threshold |
| ERS-R-39 | ERS-R-69 | None |
| ERS-R-40 | ERS-R-70 | **Meaning changed:** covers all ERS outputs, except values inside quoted source node identifiers |
| D-9, D-10, D-11 | D-17, D-18, D-19 | D-18 needs no amendment now; D-19 as ERS-R-67 |
| OI-6, OI-7 | OI-13, OI-14 | OI-14 now proposes a method |

### D.2 Other changes

| Where | Change | Why |
| --- | --- | --- |
| Section 0, 13.1, 13.2, 14.1 | Version, status, inputs, provenance; D-16 to D-22; OI-1, OI-13 and OI-14 | New draft |
| 1.3, R-33, R-53, D-9 | Same bytes in a browser and in Node.js; extensions allowed, but the core works without them | The owner's Edge Canonical rule |
| Section 2 | SAME, DISTINCT and UNRESOLVED defined; "identity view" added | In draft.1, missing from 0.2.0 |
| 3.2 | "Directive ICE" corrected to "Prescriptive ICE"; other parent labels found in CCO 2.2 | CCO 2.2 has no class labelled Directive Information Content Entity |
| 3.5 | Accounts and shared accounts | In draft.1, missing from 0.2.0 |
| 3.4 (G-01), 3.6, R-72, D-20 | How types are compared | 0.2.0 did not say whether Agent and Person can match |
| 4.1, 10, L-10 | "Evidence graph" renamed "evidence log" | It is an append-only collection, not necessarily a graph |
| 4.2, 5.6, R-75, D-16 | Key floor | Connects Appendix A to the 0.2.0 warrant rules |
| 4.5, R-71 | Claims are the only input | Pipeline architecture |
| 4.5, R-74, D-21 | Claims from older extracts keep counting unless contradicted or retracted | The owner's decision of 2026-12-31 |
| 4.6, R-73 | The identity view as an output contract, and the only authority for showing matched things as one property graph node | Other services need a defined file to read; the owner's decision of 2026-12-31 |
| 5.2 | Digests in place of original values for qualified schemes | Otherwise conflicts with R-70 |
| 5.7 | What makes a pair directly contested, and the reason given to a component with incompatible types | 0.2.0 left both open |
| 5.7, R-27 | History is kept whole; a superseding determination names its cause | The owner's decision of 2027-01-01: keep the history intact, as in a chain of custody |
| 6.4 | The two routes by which a scheme is declared | Appendix A |
| 9.1 | F-28 to F-32 | New rules |
| 4.5, 4.6, R-76 | Where each input is found in the projection standard; text kept as written is not a value; one record for retractions; which identifier a joined node shows | Alignment with the projection standard and PDM-01, 2027-01-01 |
| 11.0 | Which parts current claims can exercise | Most of tiers 2 and 3 has no input in this pipeline yet |
| 12 | L-13 to L-16; L-12 updated | Found while merging |
| Appendices | Appendix A is now key qualification. The 0.2.0 Appendix A, the migration ledger, is Appendix C | Keeps the name the owner used for it |

### D.3 Changes inside Appendix A

| Where | Change | Why |
| --- | --- | --- |
| A.2, A.3 | Q-5 does not apply where the value space has no stated size | Its formula divides by that size |
| A.2 | The audit sample is drawn with a seed and covers named kinds of pair | A random sample would break determinism, and a bound measured across sources says nothing about pairs within one |
| A.2 | The bound is a two-sided 95% Wilson bound, computed with basic arithmetic and square root only | The draft tied it to a statistical model the core does not require. Logarithms can differ between JavaScript engines |
| A.3 Q-3 | Comparable types, read from the accepted mapping | Equal types would reject the Jira and HR case |
| A.6 | Rewritten for the 0.2.0 warrant rules. The thresholds in bits are now floors on p⁻, with the same effect | 0.2.0 replaced the scores the draft relied on |
| A.7 | The caller decides when to requalify | The core has no clock or scheduler |
| A.7 | How a single false match is withdrawn | The owner's condition on D-16; the draft covered only a whole scheme failing |
| A.8 | A keyed digest method, and the limit on node identifiers | Needed to make R-70 testable |
| A.10 | 6.1 bits restated as p⁻ of 0.985 (6.05 bits) | Recomputed |

### D.4 What was not carried over from 0.1.0-draft.2

Its sections 1 to 14 describe themselves as 0.1.0 with only Appendix A added, and 0.2.0 replaced them. Not carried over: Person as the only implemented category, statistical scoring as the main route, and thresholds in bits as the general acceptance rule. The advice to count unmatched references before building anything statistical remains in section 11.1.

### D.5 What was checked

`check.mjs`, beside this file, models section 5.7 and recomputes Appendix A. It was changed with draft.2 and run again: the numbers of cases below are the same, 2,926 fewer of the random directed pairs are DISTINCT because of the new wait for unfinished checks, and every pair across two accepted components now gets one primary reason. P-1 to P-3 hold for all 287,496 combinations of pair conditions over three references. P-1 to P-4 hold in 60,000 random cases of four to six references. F-10, F-15, F-16, F-29, F-30, F-33, F-34 and F-36 give the results stated here. This tests the rules as written. It does not test a service, because none exists. The CCO statements in 3.2, 3.5 and 3.6 were checked against the merged file of CCO release v2.2.

### D.6 Changes in draft.2, from the review of January 2027

| Where | Change | What happened before |
| --- | --- | --- |
| 4.5, R-71, R-77, R-78 | How the projection's files become the snapshot, with refusal codes; inputs that are not evidence | Each side was defined, and nothing connected them. The worked example did not even name its layer |
| 4.6, R-79 | Order of reading; split nodes leave before a representative is chosen; exact bytes of the cluster key | One split node could have stood for two clusters |
| 5.6, 5.7, R-18, R-49, F-34 | DISTINCT waits for the required checks | An exclusion could be issued while a contest or hold was still unknown |
| 5.7, R-50, F-33 | One primary reason for each component pair | Two pairs of one conflict were reported as HELD and CONTESTED |
| A.4, A.6, R-80, F-35 | A key without dates counts only where the policy names it, and the match says so | The draft left open what a missing date implies. Decided by Aaron on 2 January 2027 |
| A.6, R-68, D-18, F-36 | A key below the floor does not contest an exclusion | Two sections gave different answers |
| A.2, A.3, A.6, A.7, L-14 | Unrounded comparison, 253 pairs for 0.985, and what to do with empty samples | 246 pairs were said to reach 0.985, and an empty audit gave no number |

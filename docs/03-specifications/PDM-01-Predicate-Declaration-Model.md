# PDM-01 — Predicate Declaration Model

Fandaws Ontology Service · Subordinate to PRA-01 · Draft for review

Nov 24, 2026 · @Aaron Damiano

## 1. Scope and Authority

This document specifies how predicates and relational assertions are declared. It implements PRA-01 and may not redefine it; where the two appear to differ, PRA-01 governs.

It covers grounding kinds, computational strategy, declaration fields, definition status, assertion status, time and provenance. How a relation is derived from, or expanded into, a grounding structure is specified in RPM-01.

**How to read it.** Each section is marked in one of two ways:

- *Extracted* means the content is moved from Version 2.1 with no change of substance. The source section is named.
- *Amended* means the content changes Version 2.1. Each amendment has an identifier, PDM-A1 to PDM-A13, and Section 7 gives the declaration that justifies it.

The rule for amendment is the one adopted for the investigations: the model is extended only where a concrete declaration shows that it cannot express the semantics.

The vocabulary in examples (`pra:` for this specification, `ex:` for domain terms) is illustrative. No formal BFO conformance claim and no performance claim is made.

## 2. Grounding Kind and Computational Strategy

What makes a relation true and how the relation is served are independent decisions. Each predicate declares one grounding kind and one strategy.

### 2.1 Grounding kinds

*Extracted from Version 2.1 Section 5.1, with amendments PDM-A2 and PDM-A3.*

| Grounding kind | Truth conditions refer to | Examples | Origin |
| --- | --- | --- | --- |
| Process-grounded | A further occurrent that the relation abbreviates | uses, inhibits, owns, purchased from, employed by | Version 2.1 |
| Formal or structural | Formal or structural conditions that need no processual explanation, including temporal ordering | part of, located in, participates in, precedes, interval is before, member of when declared through a role | Version 2.1 |
| Quality-grounded | Qualities or measured values of the two relata | heavier than, older than | Version 2.1; untested, CCO has no such predicate |
| Informational | A relation between information and what it concerns | is about, designates, prescribes, is a measurement of | PDM-A2 |
| Causal | A causal relation between two occurrents, with no further occurrent in the truth condition | is cause of, process starts, disrupts | PDM-A3 |

**Boundary between causal and process-grounded (PDM-A3).** If the truth condition quantifies over a third occurrent that the relation abbreviates, the predicate is process-grounded, even where the expansion contains causal links. `inhibits` is process-grounded for this reason.

A predicate has one kind. A relation that can be established in several ways has several projection rules under RPM-01 and still one kind. The classification remains extensible: a graph may add a kind, provided it states what the truth conditions of that kind refer to.

**Kind follows the declared truth condition (PDM-A11).** The kind is read off the truth condition as declared, not off the predicate's name. `member of`, declared as "the person bears a membership role within the team", refers to a role and to no occurrent. A role is a dependent continuant, and bearing it is a dependence relation, so that declaration is formal or structural. The same word declared CCO's way, as an Act of Social Group Membership that is occurring, would be process-grounded. No category is added or changed.

A predicate of any kind MAY name a continuant that mediates it, such as a role or disposition. A mediator does not make a predicate process-grounded. A formal or structural relation between continuants can change over time; the assertion record carries the time, so the edge stays binary.

### 2.2 Computational strategy

*Extracted from Version 2.1 Section 5.2.*

| Strategy | Meaning |
| --- | --- |
| Stored | The edge is written when an assertion is accepted. |
| Materialized | The edge is produced by a projection rule and kept up to date. |
| Computed | The edge is evaluated from its rule when queried. |

Defaults: Stored for asserted relations of any kind, Materialized for derived process-grounded relations, Computed for comparisons, including temporal ordering. A declaration may override the default.

## 3. Predicate Declarations

Every domain-level relational predicate has one versioned declaration.

*Extracted from Version 2.1 Section 6, with two fields added by PDM-A1 and PDM-A4 and three clarified by PDM-A5, PDM-A6 and PDM-A7.*

**Scope: source definitions and operational declarations (PDM-A9).** Two different things can be said about an imported predicate, and they do not conflict.

|  | Source definition | Fandaws operational declaration |
| --- | --- | --- |
| Owner | The source ontology, such as BFO or CCO | This graph |
| Content | Label, definition or elucidation, domain, range, logical axioms | Definition status as assessed, grounding kind, source temporal reading, persistence, admission, strategy, rules, tests or exemplars |
| How it is used | By reference to its IRI. It is never restated, edited or redeclared | Written here, citing the source IRI |
| Needed when | Always, for an imported term | Only when the predicate is exposed as an operational edge |

An imported predicate that appears only inside grounding structures and rules, such as `bearer of` or `has agent`, needs no operational declaration. The `pra:` vocabulary, RDF, RDFS and OWL need none, which stops the regress of declaring the predicates used in declarations.

An operational declaration SHALL NOT contradict the source definition. Where it supplies wording the source lacks, such as an elucidation of a primitive, that wording SHALL be labelled as this graph's and not attributed to the source. Where the intended use cannot honour the source's domain or range, the declaration SHALL be of a new predicate that cites the source, not of the source predicate (Section 3.3).

| Field | Purpose | Required | Origin |
| --- | --- | --- | --- |
| Identifier and version | Stable identity; assertions cite the version they were made under | Always | Version 2.1 |
| Definition | Human-readable meaning | Always | Version 2.1 |
| Definition status | Primitive, defined or rule-defined (Section 4) | Always | PDM-A1 |
| Domain and range | Types of the relata | Always | Version 2.1 |
| Grounding kind | Section 2.1 | Always | Version 2.1 |
| Truth conditions | When the relation holds; for a primitive, an elucidation. Must bound the relation (Section 4.3) | Always | Version 2.1; PDM-A6 |
| Cardinality | Whether one subject may hold the relation to several objects, evaluated over current assertions of the binary relation | Always | Version 2.1; PDM-A5 |
| Source temporal reading | For an imported predicate, what its source definition says about time (Section 5.3) | If imported | PDM-A4 |
| Persistence policy | How the relation starts, continues and ends, and where a closed world is assumed (Section 5.2) | Unless atemporal | Version 2.1; PDM-A7 |
| Admission policy | Which sources are accepted on record and which need corroboration | Always | Version 2.1 |
| Computational strategy | Section 2.2 | Always | Version 2.1 |
| Projection rules | One or more executable rules, specified in RPM-01 | If derivable | Version 2.1 |
| Entailed expansion | Entities whose existence follows necessarily from the relation, specified in RPM-01 | If any | Version 2.1 |
| Possible groundings | Process types that could have established the relation | Optional | Version 2.1 |
| Projection note | Places of the full relation that the binary edge keeps and omits | If any are omitted | Version 2.1 |
| Tests or exemplars | At least one case where the relation holds and one where it does not | Always | Version 2.1; PDM-A1 |

### 3.1 A defined, process-grounded predicate

```turtle
ex:member_of a pra:DeclaredPredicate ;
    pra:version            "1.2.0" ;
    pra:definition         "A person belongs to a team." ;
    pra:definitionStatus   pra:Defined ;
    pra:domain             ex:Person ;
    pra:range              ex:Team ;
    pra:grounding          pra:FormalOrStructural ;     # corrected by PDM-A11; was ProcessGrounded
    pra:mediatedBy         ex:MembershipRole ;
    pra:truthCondition     "The person bears a membership role within the team at the time of evaluation." ;
    pra:cardinality        pra:ManyToMany ;
    pra:persistence        ex:member_of_persistence ;
    pra:admission          ex:member_of_admission ;
    pra:strategy           pra:Materialized ;
    pra:projectionRule     ex:member_of_projection ;
    pra:entails            ex:member_of_entailed ;
    pra:possibleGrounding  ex:ActOfJoining , ex:ActOfTeamMerger , ex:ActOfReassignment ;
    pra:tests              ex:member_of_tests .

ex:member_of_persistence
    pra:presumes         pra:ContinuesUntilTerminated ;
    pra:terminatedBy     ex:ActOfLeaving , ex:ActOfTeamDissolution ;
    pra:closedWorldFor   ex:hr_system ;
    pra:reconfirmWithin  "P180D"^^xsd:duration .

ex:member_of_admission
    pra:acceptOnRecordFrom  ex:hr_system ;
    pra:otherwise           pra:RequiresCorroboration .
```

### 3.2 An operational declaration of a primitive, imported predicate

This is the Fandaws operational declaration of CCO `is about`, `ont00001808`. CCO's own definition says only that the relation is primitive and holds between an Information Content Entity and an Entity. Everything below that goes beyond that sentence is this graph's wording.

```turtle
ex:decl_is_about a pra:OperationalDeclaration ;
    pra:declares               cco:ont00001808 ;         # source definition used by reference
    pra:version                "1.1.0" ;
    pra:definitionStatus       pra:Primitive ;
    pra:primitiveReason        "Declared primitive by the source ontology." ;
    pra:grounding              pra:Informational ;
    pra:elucidation            ex:is_about_elucidation ;  # ours, below
    pra:differsFrom            cco:ont00001916 ;          # designates
    pra:cardinality            pra:ManyToMany ;
    pra:sourceTemporalReading  pra:Unstated ;
    pra:persistence            ex:is_about_persistence ;
    pra:admission              ex:is_about_admission ;
    pra:strategy               pra:Stored ;
    pra:exemplars              ex:is_about_exemplars .
```

**Fandaws elucidation.** An information content entity is about an entity when that entity is, or is part of, its subject matter: what the content says something of, such that the content cannot be understood or assessed for truth without reference to it. The relation does not hold merely because the entity is an intended recipient of the information, because it produced or caused the information, or because it carries the information.

**Differentiation.** `designates` additionally requires that the entity be uniquely distinguished in a context. A serial number designates a vehicle and is about it; a report about the vehicle does not designate it.

**Exemplars.** Maintenance report 17 records that pump 7 has a worn bearing. It was written by a technician during an inspection, is addressed to the shift supervisor, and exists as a PDF file.

| Subject | Object | Holds | Reason |
| --- | --- | --- | --- |
| Report 17 | Pump 7 | Yes | Subject matter |
| Report 17 | The worn bearing | Yes | Part of the subject matter |
| Report 17 | The shift supervisor | No | Intended recipient |
| Report 17 | The technician | No | Causal origin. It would hold only if the content concerned the technician |
| Report 17 | The inspection | No | Causal origin. It would hold only if the report described the inspection itself |
| Report 17 | The PDF file | No | Physical carrier. The relation there is `is carrier of` |
| A temperature reading | The room's temperature | Yes | Subject matter |
| The same reading | The thermometer | No | Instrument and causal origin |

Exemplars are agreed by reviewers. They are not derived and cannot be executed as tests.

### 3.3 Declarations of prohibits, permits and requires

*Written to answer an open question; PDM-A12 records the result.*

CCO declares all three between a Process Regulation and a Process, as subproperties of `prescribes`. Their definitions say that the regulation prescribes that some process must not, may, or must occur, at a time.

| Field | prohibits `ont00001800` | permits `ont00001910` | requires `ont00001974` |
| --- | --- | --- | --- |
| Definition status | Defined, through `prescribes` | Defined | Defined |
| Grounding kind | Informational | Informational | Informational |
| Truth condition | While in force, the regulation prescribes that no process of the kind occur within its scope | ...that a process of the kind may occur | ...that a process of the kind occur |
| Cardinality | Many-to-many | Many-to-many | Many-to-many |
| Source temporal reading | At a stated time | At a stated time | At a stated time |
| Persistence | Continues until repealed or superseded; closed-world for the policy register | Same | Same |
| Entailed expansion | None. In particular no process of the kind | None | None. A requirement does not entail that the required process occurred |
| Projection note | Omits scope and addressees | Same | Same |
| Tests | Positive: lab regulation 12 and smoking in the lab. Negative: regulation 12 and eating in the canteen | Analogous | Analogous |
| Consistency | No regulation both requires and prohibits the same kind |  |  |

**Can the model represent this without asserting a regulated process instance?** Yes, in two ways, and not with CCO's predicates as ranged.

| Representation | Object of the edge | Asserts an instance of the regulated process | Query for "what does regulation 12 prohibit" |
| --- | --- | --- | --- |
| Instance as object, CCO's range | A process instance | Yes. For a prohibition that is obeyed, the instance never exists | One hop |
| OWL existential restriction on the regulation | A class expression | Yes, by the semantics of the restriction | Not a graph query |
| Kind as object | The process kind, used as a node | No | One hop |
| Specification as object | An information entity that specifies the kind | No | Two hops |

The existing declaration fields were sufficient for both viable representations. One clarification was needed: a relatum may be a kind, and the declaration says so in its range. Neither viable form can be a declaration of the CCO predicates, whose range is a process instance; each is a new predicate that cites CCO's as its source, under the scope rule above. No representation is selected.

## 4. Definition Status and Validation

*Amended: PDM-A1 and PDM-A6. Version 2.1 required truth conditions and tests of every predicate and had no place for a relation that is deliberately undefined.*

### 4.1 Statuses

| Status | Meaning | Validated by |
| --- | --- | --- |
| Primitive | Deliberately not defined in terms of other relations | The five obligations in 4.2 |
| Defined | Has necessary and sufficient conditions in prose | Tests derived from the truth conditions |
| Rule-defined | Has an executable rule that carries its meaning | Tests run against the rule, and the soundness check in RPM-01 |

### 4.2 Obligations of a primitive

A primitive is exempt from reductive definition. It is not exempt from validation. Its declaration SHALL supply:

1. An explicit statement that the relation is primitive, with an elucidation in plain language.
2. The reason it is not defined: a definition would be circular, or the source ontology treats it as primitive.
3. Domain and range, and the formal characteristics that apply.
4. Exemplars: at least one pair that stands in the relation and one that does not.
5. Differentiation from its nearest sibling or parent relation.

### 4.3 Defects

Defective is a validation outcome and SHALL NOT be recorded as a status. A declaration is defective, and fails the first exposure test in PRA-01, when its definition:

| Defect | Sign | Example in CCO v2.2 |
| --- | --- | --- |
| Circular | Each of an inverse pair is defined only by the other | `supervises` and `is supervised by` |
| Uninformative | The definition restates the label or uses a synonym | `has interest in`; `is cause of` as written |
| Unbounded | No negative case can be derived from the truth conditions | `is affiliated with` |

A defective definition SHALL NOT be reclassified as primitive to make it valid. It may be declared primitive only by meeting all five obligations in 4.2, which is a deliberate act with its own evidence. An inverse defined by its partner is sound when the partner has a definition of its own.

### 4.4 Tests

*Extracted from Version 2.1 Section 6.4.*

A defined or rule-defined declaration is valid when its tests pass: each positive case satisfies the truth conditions, each negative case does not, and every projection rule agrees with both.

## 5. Assertions and Time

Every relational assertion is an addressable record with a status, explicit times and provenance that never changes.

### 5.1 Status, time and provenance

*Extracted from Version 2.1 Sections 7.1 to 7.3.*

| Status | Meaning |
| --- | --- |
| Recorded | A source has made the claim. |
| Accepted | The claim satisfies the predicate's admission policy. |
| Contested | Conflicting accepted evidence exists and has not been resolved. |
| Superseded | A later assertion replaces its operational use. |
| Rejected | The claim fails the admission policy. |

| Time property | Meaning |
| --- | --- |
| `effectiveFrom` | When the relation began, if known. |
| `effectiveTo` | When the relation ended, if known. |
| `observedAt` | When the source observed or reported the relation as holding. |
| `recordedAt` | When the assertion entered the graph. |

Subject, predicate, object, basis, source or rule, supports, `observedAt`, `recordedAt` and declaration version are fixed when the assertion is recorded. Status and `effectiveTo` are lifecycle fields, and each change to them is logged. New evidence for the same relation produces a new assertion, so one edge may rest on several independent assertions.

The reference binding is an explicit assertion resource:

```turtle
ex:a17 a pra:RelationalAssertion ;
    pra:subject             ex:alice ;
    pra:predicate           ex:member_of ;
    pra:object              ex:team_atlas ;
    pra:declarationVersion  "1.1.0" ;
    pra:basis               pra:Asserted ;
    pra:source              ex:hr_roster_2026_03 ;
    pra:observedAt          "2026-03-02"^^xsd:date ;
    pra:recordedAt          "2026-03-05"^^xsd:date ;
    pra:status              pra:Accepted .
```

RDF 1.2 triple terms, named graphs and property-graph edge properties conform if they carry the same fields.

### 5.2 Persistence policy

*Extracted from Version 2.1 Sections 6.1 and 7.2. The list of presumptions is set out in full by PDM-A7.*

A persistence policy states one presumption, the events that end the relation, the sources for which the absence of an ending event may be relied on, and a reconfirmation period for all other sources.

| Presumption | An accepted assertion is current | Example |
| --- | --- | --- |
| Atemporal | Always | precedes, is cause of |
| Holds at a time | At the observed time, and after it only as the policy allows | located in |
| Continues until terminated | Until an ending event is recorded, or the reconfirmation period lapses | member of |
| Holds while the process is occurring | While the grounding process has not ended | owns and employed by, as projected from CCO acts |
| Holds permanently once established | Always, once the establishing event is complete | purchased from, uses |

A closed-world assumption SHALL be declared in the policy, per source or domain. Without it, a missing ending event is not evidence that the relation continues.

**Start of currency (PDM-A13).** An assertion is not current at any time earlier than its `effectiveFrom`, or, where that is unknown, its `observedAt`. A policy presumes that a relation continues forward from when it was known to hold. It does not project it backward.

### 5.3 Source temporal reading of imported predicates

*Amended: PDM-A4.*

Two things are recorded separately. The source temporal reading is what the source ontology says about time, including the scope of any quantifier. Currency is whether an accepted assertion supports an operational edge now, under the persistence policy. Neither is inferred from the other, and no reading is assumed for imported predicates as a class.

The readings below were checked against the Common Logic axioms in the BFO 2020 repository, commit `bd1fb61`, files `temporalized-relations.cl` and `specific-dependency.cl`. They were not checked against the text of ISO/IEC 21838-2. This table replaces the one in the first draft, which was wrong about relations that hold at all times (PDM-A10).

| BFO 2020 form | Predicates | What the binary relation says | Supports a current edge when |
| --- | --- | --- | --- |
| Time-indexed in the axioms. The binary form is "at some time" | located in, continuant part of, member part of, occupies spatial region, generically depends on, is carrier of, concretizes, has material basis, participates in | There is a time at which both exist and the relation holds | The assertion has an observation time and the persistence policy treats it as current |
| The same relations in their separate "at all times" form | located in at all times, and the others | The relation holds at every time at which the first relatum exists, and at least once | There is evidence that the first relatum exists now. Existence of the second then follows from the relation; it is not a condition to be checked in its place |
| Not time-indexed: dependence | specifically depends on, inheres in, bearer of | At every time the dependent exists, the other exists | There is evidence that the dependent exists now |
| Not time-indexed: a fact about an occurrent | realizes, precedes, occurrent part of | Fixed by the occurrents involved | Always, once accepted. The edge says nothing about whether a continuant relatum exists now; for `realizes`, BFO guarantees only that the realizable exists when the process begins |
| At a stated time, in CCO | prohibits, permits, requires, is subordinate role to | Indexed to a time in the definition | The stated time satisfies the persistence policy |
| Unstated | Most CCO relations between continuants | The definition is silent | The declarer states a reading. No default is assumed |

The scope of a quantifier is part of the reading. "At all times" in BFO means all times at which the first relatum exists, so the second relatum's present existence is a consequence of the edge and never grounds for it. Mere co-existence of two entities establishes nothing.

An imported triple enters as an assertion carrying its predicate's reading. The reading never changes what the operational edge means, which PRA-01 fixes.

## 6. Requirements

SHALL marks a mandatory requirement, SHOULD a recommended one, and MAY a permitted one. Requirements 2, 3, 11 and 14 of Version 2.1 are in PRA-01. Requirements 8, 9 and 13, and the materialization part of 12, are in RPM-01.

| # | Requirement | Origin |
| --- | --- | --- |
| PDM-R1 | **Ontological Fidelity.** The graph SHALL be able to represent the entities, processes, roles and dependencies needed to describe the relevant aspects of reality. Fidelity is secured at the type level by declarations and at the instance level wherever the grounding is known. | v2.1 R1 |
| PDM-R2 | **Predicate Declaration.** Every domain-level relational predicate exposed as an operational edge SHALL have a versioned operational declaration with the fields Section 3 marks as required. Source definitions are used by reference and SHALL NOT be restated or contradicted. | v2.1 R4 |
| PDM-R3 | **Definition Status.** Every declaration SHALL state a definition status. A primitive SHALL meet the obligations in 4.2. A defective definition SHALL NOT be made valid by declaring it primitive. | PDM-A1 |
| PDM-R4 | **Bounded Truth Conditions.** The truth conditions of a defined predicate SHALL permit at least one negative case to be derived from them. | PDM-A6 |
| PDM-R5 | **Grounding Kind.** Every declaration SHALL state exactly one grounding kind. | v2.1 Section 5; PDM-A2, PDM-A3 |
| PDM-R6 | **Computational Strategy.** Every declaration SHALL state a strategy. Strategy SHALL NOT be inferred from grounding kind. | v2.1 R12, first sentence |
| PDM-R7 | **Assertion Identity.** Every relational assertion SHALL be individually addressable and SHALL carry the fields in Section 5.1. | v2.1 R5 |
| PDM-R8 | **Admission.** Every assertion SHALL have a status. Only Accepted assertions SHALL contribute edges to the operational view. A source establishes provenance; acceptance is decided by the admission policy. | v2.1 R6 |
| PDM-R9 | **Immutable Provenance.** The provenance fields of an assertion SHALL NOT be altered after recording. New evidence SHALL be recorded as a new assertion. | v2.1 R7 |
| PDM-R10 | **Temporal Integrity.** An assertion SHALL distinguish when a relation is effective from when it was observed and recorded. Currency SHALL be decided by the declared persistence policy. Any closed-world assumption SHALL be declared in that policy. | v2.1 R10 |
| PDM-R11 | **Imported Predicates.** The operational declaration of an imported predicate SHALL record its source temporal reading with the scope of its quantifier. Currency SHALL NOT be inferred from that reading alone or from the co-existence of the relata, and no reading SHALL be assumed where the source is silent. | PDM-A4 |

## 7. Amendment Register

Thirteen changes separate this document from Version 2.1. The first eight came from the declaration investigations. The last five came from semantic verification, and each names the declaration or failing test that motivated it.

| ID | Change | Kind | Justifying declaration |
| --- | --- | --- | --- |
| PDM-A1 | Definition status field; obligations of a primitive; defects as a validation outcome | Substantive | `is about`: the source declares it primitive, so mandatory truth conditions could not be filled. `supervises`, `has interest in`, `is cause of`: show that failing definitions must not pass as primitive |
| PDM-A2 | Informational grounding kind | Substantive | `is about`, `designates`, `prescribes`, `is a measurement of`, `describes condition`: none fits another kind, and one kind covered all five |
| PDM-A3 | Causal grounding kind, with the third-occurrent boundary test | Substantive | `is cause of`, `process starts`, `disrupts`: causal. `inhibits`: process-grounded, because its definition runs through a Decrease of Realizable Entity |
| PDM-A4 | Source temporal reading field for imported predicates | Substantive | `located in`: defined at some time. `realizes`: at all times. `prohibits`: at a stated time. No single rule covers them |
| PDM-A5 | Cardinality is evaluated over current assertions of the binary relation | Clarification | `designates`: unique within a context, many-to-many as a binary edge |
| PDM-A6 | Truth conditions must bound the relation | Clarification of the tests requirement | `is affiliated with`: "any kind of" relationship permits no derived negative case |
| PDM-A7 | Persistence presumptions listed in full | Clarification | `owns` and `employed by`: hold while the CCO act is occurring. `uses`, `purchased from`: hold permanently once established |
| PDM-A8 | Temporal ordering is formal or structural, with a computed default | Clarification | `precedes`, `interval is before`: defined by comparing instants; no separate kind needed |

### Amendments from semantic verification

| ID | Change | Kind | Motivating declaration or test |
| --- | --- | --- | --- |
| PDM-A9 | Source definition and operational declaration distinguished; the scope rule rewritten | Substantive | `is about`: the draft both exempted imported predicates from declaration and declared one |
| PDM-A10 | Temporal readings corrected against BFO 2020; quantifier scope recorded; co-existence is not currency | Correction | The draft rule "at all times: current when both relata exist". Tests T37, T38, T39 |
| PDM-A11 | Kind follows the declared truth condition; `member of` reclassified as formal or structural; process-grounded no longer described as "often through a role" | Correction | `member of`: its truth condition names a role and no occurrent, so it failed the boundary test of PDM-A3 |
| PDM-A12 | A relatum may be a kind, stated in the range | Clarification | `prohibits`, `permits`, `requires`. Tests T40 to T44 |
| PDM-A13 | No currency before `effectiveFrom` or `observedAt` | Correction | Test T34 failed on first run: an assertion observed in 2026 was treated as current in 2025. Now covered by T45 |

PDM-A1 is also revised in its example: the `is about` elucidation now separates subject matter from recipients, causal origins and carriers, is labelled as this graph's wording, and has eight exemplars.

### Proposals examined and not adopted

| Proposal | Evidence |
| --- | --- |
| Multidimensional declaration model | No declaration needed it |
| Non-exclusive grounding | `is affiliated with` needed several rules under one kind |
| Relational function field | No declaration needed it |
| Projection type as a predicate field | `owns` has rules of two types; the type belongs to the rule, in RPM-01 |
| Context qualifier on assertions | `designates` can be declared truthfully without it; no consumer requires the uniqueness to be checked |

### Open

- [ ] Choose between kind-as-object and specification-as-object for the deontic predicates. Both pass the tests.
- [ ] The quality-grounded kind is tested by one fixture, T36, and by no CCO predicate.
- [ ] Twenty-four of 32 informational predicates are undeclared.
- [ ] Check the temporal readings against the text of ISO/IEC 21838-2.
- [ ] `is organizational context of` was classed process-grounded in the inventory. Under PDM-A11 its definition, which names an affiliation and an ascription but no occurrent, needs re-examination.

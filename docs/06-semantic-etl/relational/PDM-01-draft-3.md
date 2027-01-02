# PDM-01 — Predicate Declaration Model

Fandaws Ontology Service · Subordinate to PRA-01 · Draft 3 · In force once the accepted [Manifest](../scmp/config/manifest.jsonld) names this file by its digest

Jan 2, 2027 · @Aaron Damiano

## 1. Scope and Authority

This document specifies how predicates and relational assertions are declared. It implements PRA-01 and may not redefine it; where the two appear to differ, PRA-01 governs.

It covers grounding kinds, computational strategy, declaration fields, definition status, assertion status, time and provenance. How a relation is derived from, or expanded into, a grounding structure is specified in RPM-01.

**How to read it.** Each section is marked in one of two ways:

- *Extracted* means the content is moved from Version 2.1 with no change of substance. The source section is named.
- *Amended* means the content changes Version 2.1. Each amendment has an identifier, PDM-A1 to PDM-A31, and Section 7 gives the declaration or failing test that justifies it. PDM-A14 to PDM-A26 were new in [draft 2](PDM-01-draft-2.md). PDM-A27 to PDM-A31 are new in draft 3 and answer the [review of January 2027](../reviews/02-relationship-rules.md). Section 7 says which were decided by the author.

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
| Persistence policy | How the relation starts, continues and ends, and where a closed world is assumed (Section 5.2) | Unless atemporal | Version 2.1; PDM-A7, PDM-A17, PDM-A20 |
| Admission policy | Which sources are accepted on record, which need corroboration, and which share an origin (Section 5.4) | Always | Version 2.1; PDM-A16 |
| Computational strategy | Section 2.2 | Always | Version 2.1 |
| Projection rules | One or more executable rules, specified in RPM-01 | If derivable | Version 2.1 |
| Entailed expansion | Entities whose existence follows necessarily from the relation, specified in RPM-01 | If any | Version 2.1 |
| Possible groundings | Process types that could have established the relation | Optional | Version 2.1 |
| Projection note | Places of the full relation that the binary edge keeps and omits | If any are omitted | Version 2.1 |
| Tests or exemplars | At least one case where the relation holds and one where it does not | Always | Version 2.1; PDM-A1 |

### 3.1 A defined, formal or structural predicate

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
    pra:endingCondition  ex:member_of_ending ;           # the executable form, RPM-01 Section 5.1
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

Every relational assertion is an addressable record with explicit times and provenance that never changes. Its status is worked out from the record and kept beside it.

### 5.1 Status, time and provenance

*Extracted from Version 2.1 Sections 7.1 to 7.3.*

| Status | Meaning |
| --- | --- |
| Recorded | A source has made the claim. |
| Accepted | The claim satisfies the predicate's admission policy. |
| Contested | Conflicting accepted evidence exists and has not been resolved. |
| Superseded | A later assertion replaces its operational use (Section 5.6). |
| Rejected | The claim fails the admission policy. |

**Status is relative to the evaluation date (PDM-A21).** Rejecting an assertion, or superseding it by hand, is a decision and is stored. Every other status is worked out for the date asked about, from everything on record, or from what was on record by a stated cut-off. A contest therefore ends when one side is rejected, and the answer for a past date does not depend on the order in which claims arrived or on earlier evaluations (T61, T79, T82).

**Two dates, not one (PDM-A28).** A question about a past date can mean two things, and the evaluation SHALL say which was asked.

| Question | Date asked about | Cut-off |
| --- | --- | --- |
| Was Mia a member on 1 February, as far as we know now? | 1 February | None |
| What did we have grounds to say on 1 February? | 1 February | 1 February |

The cut-off is a date. Only readings and decisions made by then are used. With no cut-off, everything on record is used. The two answers can differ: a source read in March may say that Mia joined in January. The first question then gets "yes" and the second "no". This holds alike for one trusted source and for two sources that agree (T92). For today's date the two questions are one.

| Time property | Meaning |
| --- | --- |
| `effectiveFrom` | When the relation began, if known. |
| `effectiveTo` | When the relation ended, if known. |
| `observedAt` | When the source was read. |
| `sourceObservedAt` | When the source itself observed the relation, if a declared field says so (PDM-A30). |
| `recordedAt` | When the assertion entered the graph. |

Subject, predicate, object, basis, source and extract or rule, supports, `effectiveFrom`, `observedAt`, `sourceObservedAt`, `recordedAt` and declaration version are fixed when the assertion is recorded. Status, operational state and `effectiveTo` are results. They are written in the evaluation for a date, never on the assertion (PDM-A26, Section 5.9). When the evidence for an ending event is corrected or retracted, `effectiveTo` follows it (T62). An assertion is evaluated under the declaration supplied to the evaluation; the version it cites records what it was made under. New evidence for the same relation produces a new assertion, so one edge may rest on several independent assertions.

`effectiveTo` is the first date on which the relation no longer holds. An end date recorded in advance takes effect on that date and not before (T60).

**Source and extract (PDM-A14).** The source is the system that makes the claim. The extract is one reading of that system. An assertion from a source system names both, and its `observedAt` is the time of the reading. Admission, corroboration and closed-world policies refer to the source, never to the extract. Two readings of one system are one source (T52).

**When the source itself looked (PDM-A30).** A file read today may hold a sighting from 2001. A declaration MAY name the field that states the source's own observation date. That date is kept beside the reading date and never replaces it. Where it is present and no later than the reading, every rule about the age or order of claims uses it: start of currency, reconfirmation, ending events and supersession. The cut-off always uses the reading date. So a location seen in 2001 and read today is not current, and of two sightings in one file the later one counts (T98).

The reference binding is an explicit assertion resource:

```turtle
ex:a17 a pra:RelationalAssertion ;
    pra:subject             ex:alice ;
    pra:predicate           ex:member_of ;
    pra:object              ex:team_atlas ;
    pra:declarationVersion  "1.1.0" ;
    pra:basis               pra:Asserted ;
    pra:source              ex:hr_system ;               # the system; was ex:hr_roster_2026_03
    pra:extract             ex:hr_roster_2026_03 ;       # the reading of it
    pra:observedAt          "2026-03-02"^^xsd:date ;
    pra:recordedAt          "2026-03-05"^^xsd:date .

ex:ev_2026_03_05_a17 a pra:AssertionEvaluation ;         # a result, kept apart from the claim
    pra:evaluates           ex:a17 ;
    pra:evaluatedFor        "2026-03-05"^^xsd:date ;
    pra:status              pra:Accepted .
```

RDF 1.2 triple terms, named graphs and property-graph edge properties conform if they carry the same fields.

### 5.2 Persistence policy

*Extracted from Version 2.1 Sections 6.1 and 7.2. The list of presumptions is set out in full by PDM-A7.*

A persistence policy states one presumption, the events that end the relation, the sources for which the absence of an ending event may be relied on, and a reconfirmation period for all other sources. A policy that accepts an open-world source under a presumption that can lapse SHALL state the period. If it does not, the period is zero: the claim is current only on the day it was observed (PDM-A20, T63).

| Presumption | An accepted assertion is current | Example |
| --- | --- | --- |
| Atemporal | Always | precedes, is cause of |
| Holds at a time | At the observed time, and after it only as the policy allows | located in |
| Continues until terminated | Until an ending event is recorded, or the reconfirmation period lapses | member of |
| Holds while the process is occurring | While the grounding process has not ended | owns and employed by, as projected from CCO acts |
| Holds while the subject exists | While there is evidence, within the reconfirmation period, that the subject exists | specifically depends on |
| Holds permanently once established | Always, once the establishing event is complete | purchased from, uses |

A closed-world assumption SHALL be declared in the policy, per source or domain. Without it, a missing ending event is not evidence that the relation continues.

**Start of currency (PDM-A13).** An assertion is not current at any time earlier than its `effectiveFrom`, or, where that is unknown, its `observedAt`. A policy presumes that a relation continues forward from when it was known to hold. It does not project it backward. This applies to asserted and derived assertions alike (T59). Atemporal relations are exempt. A derived assertion whose start is unknown is current from the earliest reading that supports it (T66).

**Ending events (PDM-A17, PDM-A31).** The events that end a relation are declared as an executable condition over its subject and object. A dated ending event ends the relation itself. It therefore ends every assertion of that relation that began before it, whether asserted or derived, and by whichever rule (T68, T76).

| The ending event is dated | Effect |
| --- | --- |
| Before the stated start of the relation, even if the start is still to come | None. It ended an earlier period (T96) |
| On or after the source last reported the relation | Terminated; `effectiveTo` is the date of the event |
| After the relation began, and before the source last reported it | Contested. The source still reports what another record says has ended (T69) |
| Not dated | None on the relation, since it cannot be placed in time |

The rows are read from the top, and the first that fits applies.

If the source did not say when the relation began, the answer depends on what it said before. If the same source had also reported the relation on or before the ending date, the new report is Contested: it may be an old entry nobody removed, or a return. If it had not, the ending event is taken to belong to an earlier period. A derived assertion has no report of its own, so any ending event after its start terminates it.

**A recorded ending stands until it is corrected (PDM-A31).** An ending is an event that happened on a date. It does not grow old, so the reconfirmation period, which limits how long an ongoing relation is presumed to continue, does not apply to it. Only three things undo it:

- the record of the ending is retracted or its date is corrected;
- a claim states a new start after it;
- the source reports the relation again, which makes the two records contested.

Until then the relation stays ended, however long ago the ending was recorded (T97). The author decided this on 2 January 2027. The cost is that a wrong departure lasts until somebody corrects it or a source contradicts it. The same holds for the events that RPM-01 uses as conflicting evidence.

**A claim missing from a later extract (PDM-A15).** Every claim is part of the history, as in a chain of custody. A later extract that lacks a claim says nothing about it. The claim stays on record, and its absence changes neither its status, its currency nor its `effectiveTo` (T49, T51). This holds however complete the later extract is.

- What can change how a claim is resolved is a contradicting claim, an ending event, a retraction, a decision to reject it, or the lapse of its reconfirmation period (T50).
- Even then only the resolution changes: its status, its operational state and its `effectiveTo`. What the source said, and when, is never altered or removed (T87). A retraction is itself recorded, and the retracted claim stays beside it.
- All claims, whatever their status, currency or extract, remain available as input to other services, entity resolution among them.
- Where the source is closed-world, an absent claim stays current until something contradicts or ends it. A source that drops people from a list without recording that they left SHOULD NOT be declared closed-world.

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

### 5.4 Corroboration

*Amended: PDM-A16. The first draft used `pra:RequiresCorroboration` without saying what satisfies it.*

A claim whose source is not accepted on record is Accepted when at least two independent sources have each made a claim of the same relation that had begun by the date asked about and that nothing contradicts. Where a cut-off is given, both must have been read by then (PDM-A28). Age does not matter: past evidence counts.

- **Independent** means two different source systems, neither known to copy the other. The admission policy lists groups of sources that share an origin, and each group counts once. **Groups that share a member are one group (PDM-A29).** If HR and the directory are listed together, and the directory and the badge system are too, then HR and the badge system are one witness (T95). The author decided this on 2 January 2027. The cost is that a true relation can wait for an outside witness where the directory merely collects from two separate systems. Such a claim stays Recorded, and the report SHALL name the groups that were joined, so that the declaration can be corrected.
- **Contradicted** means rejected or retracted, ended by an ending event, or replaced by the same source's later answer for a functional predicate. Such a claim corroborates nothing. A claim that has only lapsed still does (T90).
- **Corroboration does not make a claim current.** An edge still needs at least one Accepted claim that is current at the date. Two old notes that agree give no edge. An old note and a new one do (T56, T90).
- A claim that is rejected, or that names no source, corroborates nothing (T56).
- A match of a sufficient rule within one source's data counts as a claim by that source (T54). The match must be complete within that source today. Older claims cannot confirm a match that has to be put together from several sources (RPM-A22, T94).

### 5.5 Identity

*Amended: PDM-A18.*

Sources name the same thing differently. Whether two claims are about the same relation, and whether a functional predicate has two objects, SHALL be judged through one named identity view. An identity view is the file the entity resolution service produces under one policy. Where none is supplied, two nodes are the same only when they are the same node.

| The view says of two nodes | Corroboration | Functional predicate |
| --- | --- | --- |
| Same | Their claims are about one thing (T46) | One object; no contest (T47) |
| Distinct | Separate things | Two objects; both Contested |
| Nothing, or unresolved | Not combined | Both Contested, and the pair is reported as *identity undetermined*. The view has not shown that they differ (T84) |

- An assertion keeps the nodes its source used. Nothing is merged or renamed in the record.
- The operational view writes one edge for one relation. It uses one of the matched source nodes, the first in code-point order, and publishes the groups it used. The view's cluster key is never used as an identifier, because it changes with membership.
- A node the view lists as split is not joined with any other (T85).
- When a match is withdrawn, the next evaluation lacks it, and whatever rested on it loses that support (T46).
- Sameness is not independence. Section 5.4 still applies.

### 5.6 Supersession

*Amended: PDM-A19 and PDM-A27. The first draft defined the status and gave no rule for it.*

For a functional predicate, a source's later statement supersedes its earlier one when it names a different object, was observed later, and does not begin earlier. The superseded assertion receives no `effectiveTo`, because the source has not said when the change happened (T77). Two objects from two sources are contested, and so are two in one reading, unless the source dates its own observations apart (T78, T14, T98).

**The earlier answer does not come back (PDM-A27).** When the later answer itself ends or lapses, the earlier one stays superseded. If HR names Lou, then Kai, and Kai's period ends in March, the graph shows no manager from March: nobody has said that Lou returned. The earlier object counts again only when the source names it again, or when a decision rejects or retracts the later claim (T91). A later answer that starts in the future replaces the earlier one on that date and not before.

**The same description stated again (PDM-A24).** Some things are only described, by values such as a site name, and have no identifier. The projection standard calls them `X` and gives them a new name in each extract. So March's "a site named North" and September's are two nodes, and nobody has said they are one site. When one source repeats, for the same subject and mapping, a described object with the same values, the later assertion supersedes the earlier one from the later reading onward. Such an object is recognized by its trace, which names an ordinary field and not a reference. Without this, every reading would add one more edge. Nothing is matched, and both claims stay (T88). A description with other values supersedes nothing here; for a functional predicate the rule above applies (T89).

### 5.7 What this document does not decide: types

*Amended: PDM-A22.*

This document gives relations a status and a currency. It gives none to types. "This node is an agent" is a claim made by a source through its accepted mapping. When a rule relies on a type, the type is part of the grounding structure and is admitted with it (RPM-01 Section 3.6). A type stated only by a source that is not accepted does not complete an accepted match (T55). Domain and range are conditions on the declaration. A missing type is missing information, not a violation, and nothing here infers a type from a domain or range.

### 5.8 From RDF claims to assertions

*Amended: PDM-A23 and PDM-A25. The drafts did not say where assertions come from.*

Part A of the projection standard writes each source's claims as RDF. Every relation between two things in a claims graph, `S` *relation* `S′` or `S` *relation* `X`, is one assertion for each reading that gave it. The caller lists the graphs in use, each with its manifest and the time it was added. Where one extract was projected more than once, the list names the graph that counts. The others stay as history, because a corrected mapping is our change and not the source's.

| Assertion field | Taken from |
| --- | --- |
| Identifier | UUID version 5, in the space of the projection standard's A13, of `["assertion", graph, manifest SHA-256, subject, predicate, object]`. The manifest is part of it, because one graph can have several readings |
| Subject, predicate, object | The statement, unchanged |
| Basis | Asserted |
| Source | `sourceSystem` in the manifest. One system has one name in all its contracts and extracts, since two names would count as two sources |
| Extract | The extract digest in the manifest |
| Supports | Every place that `trace.json` gives for the statement. Several places in one reading are one assertion |
| `observedAt` | The reading time in the manifest, as its UTC date |
| `recordedAt` | The time the caller gives for adding the graph. It is never read from a clock |
| `effectiveFrom`, `effectiveTo` as stated, and `sourceObservedAt` | A field named by the declaration, as below. Otherwise unknown |
| Declaration version | The declaration in use when the graph was added |

Reading identical bytes again gives the same graph and a second manifest, so it gives a second assertion with a later `observedAt`. That is right: the source said it again.

A relation with no operational declaration gives no edge (PDM-R2). It is reported, and the claim stays.

**Times stated by a source (PDM-A25).** The projection writes a start date as a value about a thing, and nothing in it says that the date starts a relation. A declaration MAY name, for one contract, the field that states when a relation began or ended. The value is then read from the same record as the relation. Only an accepted value counts: text kept as written, such as "TBD", states no time. A date with a time and an offset is taken as its UTC date, and one without an offset as the date written. Without such a field the start is unknown, and the relation is current from its reading (PDM-A13).

**Places that disagree about a date (PDM-A30).** Several places in one reading can state one relation with different starts or ends. Both places are kept in the supports. The disputed date is treated as unknown, and the difference is reported with every value and place. No place is preferred (T99).

**What is not an assertion here.** Values have no admission rule. The property graph shows them as what a source says (projection standard, B5). Types are covered in Section 5.7.

### 5.9 Claims, decisions and results are three records

*Amended: PDM-A26.*

| Record | Holds | Changes |
| --- | --- | --- |
| Assertion | What a source said, or a rule derived, with its fixed fields | Never |
| Decision | Identifier, kind, target, reason, who made it and when. The kind is *retract*, *reject* or *supersede* | Never. It is withdrawn by a later decision that names it |
| Evaluation | Status, operational state, `effectiveTo` and reasons, for one date, one cut-off if any, and one set of inputs | Made again from the other two |

- **Retract** says that a claim was wrong. It comes from the source or an authorized person. The assertion is then no longer used for any edge. Entity resolution reads the same retractions, because ERS stops counting a retracted claim too (its Section 4.5).
- **Reject** says that a claim does not meet one predicate's admission policy. It says nothing about identity, so ERS still counts the claim.
- Every decision carries the date it was made, so that a cut-off can leave it out (T92).
- The act of asserting or deciding is one thing, and the record of it another. These are records. No class is assigned to the act here, because SHML leaves it open.
- A new mapping is neither. It gives a new graph (Section 5.8).

This is the form SHML already requires: an assertion is never changed, and a retraction is a new record that points to it (C-11, C-12).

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
| PDM-R8 | **Admission.** Every assertion SHALL have a status. Only Accepted assertions SHALL contribute edges to the operational view. A source establishes provenance; acceptance is decided by the admission policy, for asserted and derived assertions alike. Corroboration SHALL require independent sources whose claims nothing contradicts. Groups of sources with a shared origin that overlap SHALL count as one. The age of a claim SHALL NOT prevent it from corroborating. | v2.1 R6; PDM-A16, PDM-A29 |
| PDM-R9 | **Immutable Provenance.** The provenance fields of an assertion SHALL NOT be altered after recording. New evidence SHALL be recorded as a new assertion. | v2.1 R7 |
| PDM-R10 | **Temporal Integrity.** An assertion SHALL distinguish when a relation is effective from when it was observed and recorded. Currency SHALL be decided by the declared persistence policy. Any closed-world assumption SHALL be declared in that policy. No assertion other than an atemporal one SHALL be current before it began. An accepted ending event SHALL NOT lapse. A superseded answer SHALL NOT become current again because its replacement ended. | v2.1 R10; PDM-A13, PDM-A20, PDM-A27, PDM-A31 |
| PDM-R11 | **Imported Predicates.** The operational declaration of an imported predicate SHALL record its source temporal reading with the scope of its quantifier. Currency SHALL NOT be inferred from that reading alone or from the co-existence of the relata, and no reading SHALL be assumed where the source is silent. | PDM-A4 |
| PDM-R12 | **Source and Extract.** An assertion from a source system SHALL name the source and the extract. Absence from a later extract SHALL NOT change a claim's status, currency or `effectiveTo`. No claim SHALL be removed, and its fixed fields SHALL NOT be altered, however it is resolved. | PDM-A14, PDM-A15 |
| PDM-R13 | **Identity.** Corroboration and cardinality SHALL be judged through at most one named identity view. Two nodes that view has not determined SHALL NOT be reported as distinct. Assertions SHALL keep the nodes their sources used. | PDM-A18 |
| PDM-R14 | **One Answer.** For given claims, extracts, grounding, declarations, identity view, decisions, evaluation date and cut-off, the operational edges SHALL be the same whatever the order of arrival and whatever was evaluated before. An evaluation SHALL state its date, its cut-off or that there is none, and its identity view. | PDM-A21, PDM-A28 |
| PDM-R15 | **Traceable Intake.** Every asserted relation SHALL lead to one statement in one claims graph, and through its trace to a place in the source. `observedAt` SHALL be the reading time. A start, an end or the source's own observation date SHALL be unknown unless a declared field states it, and also where the places that state it disagree. | PDM-A23, PDM-A25, PDM-A30 |
| PDM-R16 | **Separate Records.** Assertions, decisions and evaluations SHALL be separate records, and none of the first two SHALL be altered. | PDM-A26 |

## 7. Amendment Register

Thirty-one changes separate this document from Version 2.1. The first eight came from the declaration investigations. The next five came from semantic verification, the next thirteen from hardening in draft 2, and the last five from the review of January 2027. Of the thirteen, the last four came from aligning this document with SHML, the entity resolution draft and the projection standard. Each names the declaration or failing test that motivated it.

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

### Amendments from hardening, draft 2

"Before" is what the first evaluator did, unless the row says the text was silent.

| ID | Change | Kind | Before |
| --- | --- | --- | --- |
| PDM-A14 | Source and extract are separate fields | Correction | The example assertion named a roster while its policy named `hr_system`, so the policy could never match it. Two rosters of one system corroborated each other. T52 |
| PDM-A15 | Absence from a later extract changes nothing; claims are never removed | Clarification; follows the author's answer of 1 January 2027 | The evaluator already did this, and the text was silent. An earlier version of draft 2 withdrew the support of an absent claim; that rule is gone. T49 to T51, T53, T87 |
| PDM-A16 | Corroboration defined: independent and not contradicted, whatever its age | Substantive. Decided by the author, 1 January 2027: an old claim confirms a new one "unless something contradicts it" | Undefined in the text. A claim stayed Accepted after its only corroborator was rejected. T56, T90 |
| PDM-A17 | Ending events are executable and end the relation for every assertion of it | Substantive | A leaving act had no effect on an asserted membership. T68, T69, T76 |
| PDM-A18 | Corroboration and cardinality judged through a named identity view | Substantive. Settled: matched things are one node in the property graph, by the author's decision of 31 December 2026 | One membership under two sets of IDs got no edge; one manager with two IDs was Contested. T46 to T48, T84, T85 |
| PDM-A19 | Rule for supersession of functional predicates | Substantive. Settled by the author's answer of 1 January 2027: a contradiction updates the resolved claim | An ordinary change of manager in one HR system left both Contested for good. T77, T78 |
| PDM-A20 | Period required for open-world sources; no currency before the start for any kind; the presumption for relations that hold while the subject exists added to the list | Correction of PDM-A7 and PDM-A13 | A location observed in 2001 with no stated period was current in 2026. An August purchase counted in January. T59, T63, T66, T67 |
| PDM-A21 | Status relative to the evaluation date; `effectiveFrom` fixed; `effectiveTo` follows its evidence | Correction | Contested never cleared, a corrected end date was ignored, and results depended on order. T60 to T62, T79, T82 |
| PDM-A22 | Limit stated: types have no status or currency here | Clarification | Silent. T55 |
| PDM-A23 | How an RDF claim becomes an assertion | Substantive | Silent. The projection standard and this document met only through the words "accepted and current". Checked by `check_handover.py` |
| PDM-A24 | A description repeated by one source supersedes its earlier self | Substantive | A source read twelve times gave twelve edges to twelve sites named North, because a described thing is named anew in each extract. T88, T89 |
| PDM-A25 | A declaration may name the field that states a start or end | Substantive | Every projected relation had an unknown start, since nothing connected a date to it. Checked by `check_handover.py` |
| PDM-A26 | Assertion, decision and evaluation are separate records; retract and reject are different decisions | Clarification | Status was a field of the assertion that changed, which SHML C-11 forbids, and retraction had no form |

### Amendments from the review, draft 3

"Before" is what draft 2 and its evaluator did. The letters are those of the [review](../reviews/02-relationship-rules.md#where-the-model-changes-the-answer).

| ID | Change | Kind | Before |
| --- | --- | --- | --- |
| PDM-A27 | A superseded answer does not return when its replacement ends | Correction (A) | Lou, Kai, and then Lou again with no new statement. T91 |
| PDM-A28 | The date asked about and the cut-off are two dates | Substantive (B). Differs from the review, which would have the cut-off always equal the date. Decided by Aaron on 2 January 2027 | The text said "by that date" and the evaluator used everything on record. T92 |
| PDM-A29 | Overlapping groups of sources are one origin | Substantive (E). Decided by the author, 2 January 2027 | The first group in the list won, so the answer depended on its order. T95 |
| PDM-A30 | The reading date and the source's own observation date are separate; places that disagree about a date give none | Correction | Section 5.1 let the source's date replace the reading date, and 5.8 forbade it. T98, T99 |
| PDM-A31 | A recorded ending does not lapse; an ending before a stated start ends nothing; a repeat report after an ending is contested | Substantive (F, G). The first part decided by the author, 2 January 2027 | A departure expired after 180 days, and a March departure cancelled a membership starting in April. T96, T97 |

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
- [x] **Decision 4, closed without a change.** A closed-world source is trusted to record every ending. Its claims never lapse, even if nobody has read it for years (T12), and absence does not end them (PDM-A15). Draft 2 had recommended that such claims also lapse when the source is not read. The author's rule is that only a contradiction changes what is concluded, and the declaration says this source can be relied on, so T12 stands. A source that may fall silent should not be declared closed-world.
- [ ] Times are dates. Two events on one date have no known order (RPM-01 Section 5.3). Finer times need no new rule, and no fixture uses them.

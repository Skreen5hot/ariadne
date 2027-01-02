# PRA-01 — The Principle of Relational Accessibility

Fandaws Ontology Service · Draft 3, a proposed clarification of the baseline frozen 24 November 2026 · The frozen baseline governs until the author approves this draft

Jan 2, 2027 · @Aaron Damiano

## 1. Purpose and Status

This document states the principles that govern access to, and assertion of, relational knowledge in a BFO-aligned operational knowledge graph. It is the stable member of a family of three.

| Document | Responsibility | Status |
| --- | --- | --- |
| PRA-01, this document | Principles, operational edge semantics, exposure tests, grounds for objection | Governing |
| PDM-01, Predicate Declaration Model | How predicates and assertions are declared: grounding, truth conditions, time, admission, provenance | Draft 3, 2 January 2027 |
| RPM-01, Relational Projection Methodology | How grounding structures are projected into direct relations and expanded | Draft 3, 2 January 2027 |

PDM-01 and RPM-01 implement these principles and may not redefine them. They may change as evidence accumulates without this document changing.

This document is BFO-aligned in intent. It has not been verified against ISO/IEC 21838-2 and makes no formal conformance claim. It makes no performance claim.

## 2. The Two Principles

The first principle protects the consumer of knowledge and the second protects the producer.

**The Principle of Relational Accessibility.** Ontological detail SHALL NOT obstruct access to justified relational knowledge. Representing a relationship through processes, roles, dispositions or other intermediate entities SHALL NOT preclude a direct relation between the entities concerned.

**The Principle of Independent Relational Assertion.** Knowledge of a relationship does not require knowledge of the complete causal, historical or ontological structure that establishes it. A relational assertion MAY be admitted independently of its decomposition, provided its semantics, evidentiary basis and conditions of validity are explicit. Instance-level decomposition SHALL NOT be a precondition for recording or accepting a relational assertion.

Together they say that knowledge of a relationship and knowledge of its grounding structure are acquired independently. A person can know that a wheel is part of a car without knowing who fitted it.

## 3. Reality, Claims and Representations

Three things are kept distinct: the relation in reality, a claim that the relation holds, and the graph's acceptance of that claim.

- *Alice is a member of Team Atlas* is a fact about the domain, true or false regardless of the graph.
- *An HR roster says Alice is a member of Team Atlas* is a fact about a source. It can be true while the first is false.
- *The graph accepts that Alice is a member of Team Atlas* is a fact about the graph's admission policy.

A source is provenance, not proof. Recording a claim and accepting it are separate steps.

A predicate declaration and an assertion record are information content entities. They are about relations and about claims; they are not the relations themselves. Creating an information artifact that describes a relation does not introduce an additional instance of that relation into the domain being represented.

## 4. The Operational Edge

A direct edge has one meaning, and a relation earns its edge by passing three tests.

### 4.1 Meaning

> `s p o` holds in the operational view when at least one assertion of `s p o` is accepted and is current under the persistence policy declared for `p`.

The edge does not mean "was once true" or "has been reported". Past and reported relations are found in the assertion records. The presence of an edge does not imply that its grounding structure has been instantiated.

**Two things the definition depends on.** *Proposed clarification, PRA-C1.* "Current" is relative to a date, and "`s p o`" is relative to what counts as the same `s` and the same `o`. An operational view SHALL therefore state the date it was evaluated for, the cut-off for what was known, if one was set, and the identity view it was read through, if any. Without an identity view, two nodes are the same only when they are the same node.

The edge remains while at least one accepted, current assertion supports it, and is withdrawn when none does. Withdrawing an edge removes nothing else: assertion history and grounding entities are kept.

Exposure is logical. Whether an edge is stored, materialized from a rule or computed when queried is an implementation decision that does not alter its meaning.

### 4.2 Exposure tests

| Test | Passes when |
| --- | --- |
| Declared and valid | The predicate has a declaration that conforms to PDM-01, and the declaration's tests pass. |
| Used | At least one consumer query, competency question or integration names the relation, or a consumer has requested it. |
| Warranted | At least one assertion of the relation is accepted under the predicate's admission policy and current under its persistence policy. |

A relation that passes all three SHALL be exposed as a direct edge, queryable in one hop. Consumers SHALL NOT be required to rebuild an established relational fact by repeated traversal.

These tests replace the phrases "ontologically justified", "operationally significant" and "adequately established", each of which could be read as a veto.

## 5. Grounds for Objection

An objection to a direct relation SHALL identify a specific deficiency in its semantics, ontological grounding, logical derivation, evidentiary warrant, temporal validity, consistency or computational fitness.

It SHALL name the declaration field, rule, policy or assertion at fault, and SHOULD supply a counterexample or failing test.

The availability of a more granular representation SHALL NOT be grounds for rejecting an otherwise justified direct relation.

This keeps every legitimate ground for ontological criticism. It removes only the objection that a relation should be decomposed because it can be.

## 6. Architectural Position

BFO gives an account of the fundamental categories of reality. It does not prescribe a graph topology, a query strategy, a materialization policy or an order of data entry.

These principles do not depend on any particular predicate classification, declaration syntax, expansion method or storage design. A predicate that fits no current classification is a finding about the classification. It is not an exception to the principles.

An ontologist working on an operational graph has three responsibilities: to represent reality accurately, to preserve the distinction between what is known, inferred and unknown, and to deliver knowledge in a computationally accessible form. Meeting the first does not excuse failing the other two.

**Decompose for ontological fidelity. Compose for computational accessibility. Assert what is known. Infer only what is warranted. Preserve what remains unknown.**

## Appendix A. Provenance of This Extraction

Every normative statement above comes from Version 2.1. Two things are new: the document-family table in Section 1, and the sentence in Section 6 about predicates that fit no classification, which records the reason for the split.

| Version 2.1 | Destination |
| --- | --- |
| Sections 1 to 3; Section 4 edge meaning; Section 11; maxim and responsibilities from Section 12 | PRA-01 |
| Requirements 2, 3, 11 and 14 | PRA-01, Sections 2, 4 and 5 |
| Section 5 grounding kinds and strategy; Section 6 declaration fields; Section 7 assertions | PDM-01 |
| Requirements 4 to 7, 10 and 12 | PDM-01 |
| Sections 6.2 and 6.3 rules; Section 10 operations | RPM-01 |
| Requirements 8, 9 and 13 | RPM-01 |
| Section 9 worked examples | The subordinate document each example illustrates |
| Requirement 1, Ontological Fidelity | PDM-01, as the reason declarations exist |

### Differences from the provisional draft extraction

The draft was written without access to Version 2.1. Four points were corrected against it.

| Draft | Correction |
| --- | --- |
| "Operationally significant" and "adequately warranted" as the conditions for exposure | Replaced by the three exposure tests. Version 2.1 removed those phrases because each could be used as a veto. |
| Edge meaning given as "accepted under the applicable evidentiary and temporal policies" | Restored to the exact definition: accepted and current, with the explicit exclusion of "once true" and "reported". |
| "Operational validity SHALL be maintained independently of the preservation of historical assertions" | Restated as two plain rules: the edge is withdrawn when no current support remains, and history is kept. |
| Objection rule without the duty to name the item at fault | Restored. Without it an objection can stay general. |

The draft also omitted the distinction between a relation, a claim and its acceptance, and the limits on what the specification claims. Both are restored in Sections 1 and 3.

### Proposed clarification

| ID | Change | Why |
| --- | --- | --- |
| PRA-C1 | Section 4.1 says that an operational view names its evaluation date, its cut-off and its identity view | The edge definition was silent on all three. Two sources with different identifiers could never support one edge, and the same data gave different answers for one past date (tests T46, T47, T61). The cut-off was added in draft 3, after the review of January 2027 showed that "on 1 February" can mean what is known now about that date or what was known then (T92) |

Nothing else in this document has changed except its status lines. The principles, the exposure tests and the grounds for objection are as frozen.

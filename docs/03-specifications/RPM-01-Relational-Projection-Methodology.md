# RPM-01 — Relational Projection Methodology

Fandaws Ontology Service · Subordinate to PRA-01 · Draft for review

Nov 24, 2026 · @Aaron Damiano

## 1. Scope and Authority

This document specifies how a grounding structure is projected into a direct relation, how an accepted relation is expanded into the entities it entails, and how derived edges are kept true. It implements PRA-01 and may not redefine it. It relies on PDM-01 for what a declaration and an assertion contain.

**How to read it.** *Extracted* marks content moved from Version 2.1 with no change of substance, with its source section. *Amended* marks a change, identified RPM-A1 to RPM-A12; Section 7 gives the declaration that justifies each.

Rules are written as SPARQL CONSTRUCT for reference. OWL property chains and SHACL rules may be used where they suffice. The `ex:`, `cco:`, `pra:` and `bind:` names are illustrative. The rules in Section 5 were executed against small correctness fixtures, reported in the Verification report; they have not been run against production data.

## 2. The Three Operations

*Extracted from Version 2.1 Section 10.*

Projection and expansion are complementary operations, not inverses. A sufficient condition cannot be reversed into a necessary one.

Projection says that a grounding structure G is enough to establish the relation R:

```latex
G(x, y) \rightarrow R(x, y)
```

Entailed expansion says that the relation guarantees the existence of some entity z standing in a pattern E:

```latex
R(x, y) \rightarrow \exists z \, E(x, y, z)
```

E is usually smaller than G.

- **Projection**: deriving a direct relation from a grounding structure by a declared rule, keeping the link back.
- **Entailed expansion**: generating the entities that must exist given an accepted relation, marked as entailed and carrying no invented detail.
- **Hypothesis**: recording possible groundings as open questions about how the relation came to hold. A hypothesis is an information artifact and asserts nothing about the domain.

An entailed pattern must follow from the predicate's truth condition. If a case can be described where the relation holds and the pattern does not, the pattern is not entailed and moves to possible groundings.

## 3. Projection Rules

A projection rule states sufficient conditions for a relation and is executable.

### 3.1 Derivation

*Extracted from Version 2.1 Section 6.2 and Requirement 8.*

A derived relation is produced by a rule named in the predicate's declaration. Its assertion cites the rule and the assertions or grounding entities that satisfy it. Shared participation in a process is not enough to relate two participants.

### 3.2 Sufficient rules and candidate rules

*Amended: RPM-A1, restated by RPM-A8. The first draft both forbade a rule wider than its truth conditions and permitted one. The two cases are now separate classes of rule.*

|  | Sufficient rule | Candidate rule |
| --- | --- | --- |
| What a match shows | The truth conditions are satisfied | Some of the truth conditions are satisfied; others are not checked |
| Declares | Nothing further | The conditions it does not check |
| Status of its assertions | Accepted | Recorded |
| Contributes an edge | Yes | No |
| How its output becomes accepted | Already accepted | A sufficient rule fires for the same relation, or the admission policy accepts separate evidence for each unchecked condition |

Every rule SHALL be declared as one class or the other. A rule that has not been shown to be sufficient SHALL be declared a candidate rule. A sufficient rule SHALL NOT match a case that the truth conditions exclude.

CCO's formal rule for `describes condition` is a candidate rule. Its property chain is `has continuant part` followed by `describes`. It does not check that the specification prescribes something, or that the described entity is causally relevant to it. With only the chain satisfied the relation is recorded and no edge appears; with both further conditions evidenced, a sufficient rule accepts it (tests T23, T24).

### 3.3 Several rules for one predicate

*Amended: RPM-A2.*

A predicate MAY have several projection rules. Each is sufficient on its own, and an edge may rest on assertions derived by different rules. Several rules do not imply several grounding kinds.

`is affiliated with`, in its bounded form, has one rule per kind of association and one per subproperty. `owns` has two rules (Section 5).

### 3.4 Rule type

*Amended: RPM-A3, scoped by RPM-A11.*

A rule whose pattern contains an occurrent records its type. A rule whose pattern contains no occurrent has no type. The type is a property of the rule and is not a field of the predicate declaration.

| Type | The relation holds | Effective from | Example |
| --- | --- | --- | --- |
| Event | Permanently, once a process of the stated kind is complete | Completion | purchased from, from Act of Buying |
| Ongoing | While a process of the stated kind is occurring | Start of the process | owns, from Act of Ownership; employed by, from Act of Employment |
| Consequence | From the completion of an establishing process until an ending condition is met | Completion | owns, from Act of Buying |

A consequence rule SHALL state its establishing conditions and its continuing conditions separately (RPM-A5).

**Rules with no occurrent.** The three types describe how a relation's time relates to a process's time. A rule over structural relations or over qualities has no process, so the question does not arise. Its conclusion is current exactly while its premises are current.

| Rule | Pattern | Type | Currency of the conclusion |
| --- | --- | --- | --- |
| located in, by transitivity | Two `located in` edges | None | While both premise assertions are current (tests T34, T35) |
| member of, through a role | Bearer of a membership role within a team | None | While the role is borne; its end is shown by a terminating event (Section 6.1) |
| heavier than | Two mass measurements on the same date | None | Computed from the values at query time (test T36) |

Requiring a type of these rules would force an arbitrary label, so the requirement applies to process-based rules only.

### 3.5 Participant binding

*Amended: RPM-A4, restated as a contract by RPM-A12.*

A rule is written against named positions. How a graph supplies those positions is a separate matter, and several ways can satisfy the same rule.

**The contract.** For each act type a rule uses, the declaration states:

- the positions the rule keeps, by name, such as buyer, seller and good;
- the type of entity each position takes;
- which positions are required and which are optional;
- which positions must be distinct from one another.

A binding satisfies the contract for an act when each required position resolves to exactly one entity and the distinctness conditions hold. If a position resolves to more than one entity, a required position is missing, or two positions that must differ resolve to the same entity, the rule derives nothing for that act and the failure is reported.

**Satisfiers.** These are alternative ways to meet the contract. They are not competing architectures, and one graph may use different ones for different sources.

| Satisfier | Buyer position resolved by |
| --- | --- |
| Specialized participant predicate | `?act ex:has_buyer ?buyer` |
| Role instance | `?act realizes ?r . ?r a BuyerRole ; inheres in ?buyer` |
| Source mapping | `?act ex:crm_customer ?buyer`, declared for one source system |

**Results.**

| Act type | Finding | Test |
| --- | --- | --- |
| Act of Buying | All three satisfiers produce identical `purchased from` and `owns` edges from the same rules | T31 |
| Act of Buying, CCO as published | Both agents attached by `has agent`: buyer and seller each resolve to two entities. Nothing is derived and the ambiguity is reported | T06 |
| Act of Buying, one agent in both positions | Rejected as not distinct | T07 |
| Act of Buying, seller not recorded | `owns` is derived, since its rule does not keep the seller; `purchased from` is not | T09 |
| Act of Employment | CCO's Occupation Role for the employee and `has agent` for the employer satisfy the contract, and give the same edge as specialized predicates. CCO defines the role by reference to the act and supplies no axiom linking them, so one `realizes` link must be present in the data | T32 |

Rules in this document use `bind:` names for positions. Which satisfier to recommend for new data remains open. The contract does not depend on that choice.

## 4. Entailed Expansion and Partial Projection

### 4.1 Entailed expansion

*Extracted from Version 2.1 Section 6.3 and Requirement 9, with clarification RPM-A6.*

Expansion of an accepted assertion generates only the entities in the predicate's declared entailed expansion. Each generated entity is marked as entailed by that assertion and is given no detail the assertion does not supply. Possible groundings are recorded only as hypotheses and never appear as facts.

```turtle
# Expansion of assertion ex:a17, Alice member of Team Atlas
ex:alice  ex:bearer_of  ex:role_a17 .

ex:role_a17 a ex:MembershipRole ;
    ex:within       ex:team_atlas ;
    pra:status      pra:Entailed ;
    pra:entailedBy  ex:a17 .

# How she came to bear the role is not entailed
ex:h1 a pra:GroundingHypothesis ;
    pra:about     ex:a17 ;
    pra:proposes  ex:ActOfJoining , ex:ActOfTeamMerger , ex:ActOfReassignment .
```

**Clarification (RPM-A6).** An entailed entity may be generic. CCO defines `uses` by the existence of some process in which both take part, so a process is entailed and its type is not. The expansion generates a process of the most general type the truth condition supports, and nothing narrower. Act of Artifact Employment is a possible grounding only, because the range of `uses` is wider than artifacts.

### 4.2 Partial projection

*Extracted from Version 2.1 Requirement 13, with clarification RPM-A7.*

A binary relation projected from a structure with more than two places declares which places it keeps, links to the structure where it is instantiated, and is not presented as a complete account.

**Clarification (RPM-A7).** The omitted place need not be a participant in a process. A context and a scale are omitted places too.

| Predicate | Keeps | Omits |
| --- | --- | --- |
| purchased from | Buyer, seller | Good, financial instrument, price, date |
| designates | Designator, designated entity | The context in which the designation is unique |
| is a measurement of | Measurement, measured entity | The scale or classification scheme |
| accessory in | Agent, process | The agent who was assisted |

## 5. Worked Rules

Four rules follow. The first has no occurrent and no type; the other three show the three types. All four were executed against the fixtures in the Verification report.

### 5.1 member of: a rule with no occurrent

*Extracted from Version 2.1 Section 6.2. The first draft of this document labelled it a consequence rule; RPM-A11 removes the label.*

```sparql
# ex:member_of_projection   sufficient; no type
CONSTRUCT { ?person ex:member_of ?team }
WHERE {
  ?person ex:bearer_of ?role .
  ?role   a ex:MembershipRole ;
          ex:within ?team .
  FILTER NOT EXISTS { ?end ex:terminates ?role }
}

# Termination evidence for a derived assertion (Section 6.1)
SELECT ?endedOn WHERE {
  ?person ex:bearer_of ?role .
  ?role   ex:within ?team .
  ?end    ex:terminates ?role ;
          ex:occurred_on ?endedOn .
}
```

The filter shows only that the graph holds no termination record. It is legitimate where the persistence policy declares a closed world for the source.

### 5.2 owns: an ongoing rule

```sparql
# ex:owns_from_ownership   type: ongoing
CONSTRUCT { ?owner ex:owns ?thing }
WHERE {
  ?act a cco:ActOfOwnership ;
       bind:owner ?owner ;
       bind:thing ?thing .
  FILTER NOT EXISTS { ?act pra:endedOn ?t }
}
```

CCO models ownership as an act that lasts as long as the ownership does, so the edge and the act cover the same interval.

### 5.3 owns: a consequence rule from buying

*Corrected by RPM-A9. The first draft stopped the rule on any later buying, donating or destruction of the same good. A later event involving the good is not necessarily one that ends this owner's ownership.*

```sparql
# ex:owns_from_buying   sufficient; type: consequence
# Establishing conditions
CONSTRUCT { ?buyer ex:owns ?good }
WHERE {
  ?act a cco:ActOfBuying ;            # buying, not purchasing in general
       bind:buyer      ?buyer ;
       bind:good       ?good ;
       pra:completedOn ?t .
}

# Termination evidence: this owner disposes of the good, or the good is destroyed
SELECT ?endedOn WHERE {
  { ?l a cco:ActOfBuying   ; bind:seller ?buyer ; bind:good ?good ; pra:completedOn ?endedOn }
  UNION
  { ?l a cco:ActOfDonating ; bind:donor  ?buyer ; bind:good ?good ; pra:completedOn ?endedOn }
  UNION
  { ?l a ex:Destruction    ; bind:good ?good ; pra:completedOn ?endedOn }
}

# Conflicting evidence: someone else later sells the good, with no disposal by this owner in between
ASK {
  ?mine a cco:ActOfBuying ; bind:buyer ?buyer ; bind:good ?good ; pra:completedOn ?t1 .
  ?l    a cco:ActOfBuying ; bind:seller ?other ; bind:good ?good ; pra:completedOn ?t2 .
  FILTER (?other != ?buyer && ?t2 > ?t1)
  FILTER NOT EXISTS {
    ?x bind:good ?good ; pra:completedOn ?t3 .
    { ?x bind:seller ?buyer } UNION { ?x bind:donor ?buyer }
    FILTER (?t3 > ?t1 && ?t3 <= ?t2)
  }
}
```

| Later event involving the good | Effect on this owner's `owns` | Test |
| --- | --- | --- |
| The owner sells or donates it | Terminated; `effectiveTo` is the date of that event | T28 |
| The good is destroyed | Terminated | Not yet tested |
| The owner rents it out | None. Renting does not transfer ownership | T26 |
| A third party sells it, with no disposal by the owner on record | Contested. No `effectiveTo` is set, because nothing shows when or whether the owner's ownership ended | T29 |

Under the first draft the third-party sale silently withdrew the edge with no conflict raised (T27).

| Condition | Where it is enforced |
| --- | --- |
| The act is an Act of Buying | Rule: class of the act |
| The act is complete | Rule: completion date |
| Buyer and good identified unambiguously | Binding contract (Section 3.5) |
| The sale was valid | Admission policy of `owns`. The rule cannot verify the seller's title |
| The owner has not disposed of the good, and it has not been destroyed | Termination evidence |
| Absence of such an event is reliable | Persistence policy: only for sources declared closed-world for transfers |
| Otherwise the assertion lapses | Persistence policy: reconfirmation period |

Buying alone is not sufficient for a current edge.

### 5.4 purchased from: an event rule

```sparql
# ex:purchased_from_projection   type: event
CONSTRUCT { ?buyer ex:purchased_from ?seller }
WHERE {
  ?act a cco:ActOfBuying ;
       bind:buyer      ?buyer ;
       bind:seller     ?seller ;
       pra:completedOn ?t .
}
```

The edge stays true after the buyer sells the good. It says nothing about who owns the good now.

## 6. Maintenance and Requirements

### 6.1 Materialization and maintenance

*Extracted from Version 2.1 Requirements 7 and 12, and corrected by RPM-A10. The first draft said that when a rule stops firing the derived assertion receives its `effectiveTo`. That confused two different things.*

Derived relations SHOULD be materialized where workload analysis shows a benefit. An edge remains while at least one accepted, current assertion supports it and is withdrawn when none does.

An edge can be withdrawn for two unrelated reasons, and the record SHALL keep them apart.

|  | Genuine termination | Loss of operational warrant |
| --- | --- | --- |
| What happened | The relation ended in reality | The graph no longer has grounds to assert it |
| Shown by | Evidence of an ending event: a leaving act, a sale by the owner, an act recorded as ended | Expired evidence, retracted or missing supporting data, a rule that no longer fires, a contest, a supersession |
| `effectiveTo` | Set to the time of the ending event | Not set |
| What the record says afterwards | The relation held until that time | Whether the relation still holds is unknown |
| Edge | Withdrawn | Withdrawn |

A rule ceasing to fire is not evidence that the relation ended. `effectiveTo` SHALL be set only from evidence of an ending event.

The reason an accepted assertion does not support an edge is a computed operational state. It is not a new stored status, and the change log records the reason.

| Operational state | Meaning | `effectiveTo` |
| --- | --- | --- |
| Current | Supports the edge | Empty |
| Terminated | An ending event is evidenced | Set |
| Lapsed | The reconfirmation period has passed for an open-world source | Empty |
| Unsupported | A derived assertion's rule is no longer satisfied and no ending event is evidenced | Empty |
| Undated | No observation time, so currency cannot be established | Empty |

Assertion history and grounding entities are kept in every case (tests T17, T18, T19, T11).

### 6.2 Requirements

| # | Requirement | Origin |
| --- | --- | --- |
| RPM-R1 | **Projection.** A derived relation SHALL be produced by an executable rule named in its declaration, and its assertion SHALL cite that rule and the assertions or grounding entities that satisfy it. | v2.1 R8 |
| RPM-R2 | **Rule Class.** Every rule SHALL be declared sufficient or candidate. A sufficient rule SHALL NOT match a case its truth conditions exclude. A candidate rule SHALL list the conditions it does not check, and its assertions SHALL enter as Recorded and SHALL NOT be accepted on the rule alone. | RPM-A1, RPM-A8 |
| RPM-R3 | **Rule Type.** A rule whose pattern contains an occurrent SHALL record whether it is an event, ongoing or consequence rule. A rule with no occurrent SHALL NOT be given a type; its conclusion is current while its premises are. | RPM-A3, RPM-A11 |
| RPM-R4 | **Consequence Conditions.** A consequence rule SHALL state establishing and continuing conditions separately, and SHALL say which are enforced by the rule and which by the declaration's policies. An ending condition SHALL be an event that ends this relation for these relata, not any later event involving one of them. | RPM-A5, RPM-A9 |
| RPM-R5 | **Participant Binding.** A rule SHALL be written against named positions under a binding contract. It SHALL derive nothing for an act whose required positions do not each resolve to exactly one entity, or whose distinctness conditions fail, and SHALL report the failure. | RPM-A4, RPM-A12 |
| RPM-R6 | **Entailed Expansion.** Expansion SHALL generate only declared entailed entities, each marked as entailed, of the most general type the truth condition supports, and with no detail the assertion does not supply. Possible groundings SHALL be recorded only as hypotheses. | v2.1 R9; RPM-A6 |
| RPM-R7 | **Partial Projection.** A binary relation projected from a structure with more than two places SHALL declare the places it keeps and omits, SHALL link to the structure where instantiated, and SHALL NOT be presented as complete. | v2.1 R13; RPM-A7 |
| RPM-R8 | **Maintenance.** A stored or materialized edge SHALL be withdrawn when no accepted, current assertion supports it. Withdrawal SHALL NOT remove assertion history or grounding entities. | v2.1 R7, R12 |
| RPM-R9 | **Termination and Warrant.** `effectiveTo` SHALL be set only from evidence of an ending event. Loss of operational warrant SHALL NOT set it. | RPM-A10 |

## 7. Amendment Register

Twelve changes separate this document from Version 2.1. The first seven came from the declaration investigations. The last five came from semantic verification, and each names the declaration or failing test that motivated it.

| ID | Change | Kind | Justifying declaration |
| --- | --- | --- | --- |
| RPM-A1 | Rule soundness against truth conditions | Substantive | `describes condition`: CCO's property chain omits two conditions of its own prose definition |
| RPM-A2 | Several projection rules per predicate | Substantive | `is affiliated with`: one rule per kind of association. `owns`: two rules |
| RPM-A3 | Rule type recorded on the rule: event, ongoing, consequence | Substantive | `owns` from Act of Ownership is ongoing and from Act of Buying is a consequence; `purchased from` is an event. The type cannot be a property of the predicate |
| RPM-A4 | Participant binding requirement; mechanism left open | Substantive | Act of Buying: buyer and seller are both Agents, and CCO has no axiom, predicate or role to tell them apart |
| RPM-A5 | Consequence rules state establishing and continuing conditions | Substantive | `owns` from Act of Buying: buying is not sufficient for current ownership |
| RPM-A6 | Entailed entities may be generic | Clarification | `uses`: defined by the existence of some process of unspecified type |
| RPM-A7 | Omitted places include context and scale | Clarification | `designates`: context. `is a measurement of`: scale |

### Amendments from semantic verification

| ID | Change | Kind | Motivating declaration or test |
| --- | --- | --- | --- |
| RPM-A8 | Sufficient and candidate rules are separate classes; candidate output is Recorded | Correction of RPM-A1 | RPM-R2 as drafted contradicted itself. `describes condition`: tests T23, T24 |
| RPM-A9 | An ending condition must end this owner's ownership; a third-party sale is a contest | Correction of the ownership rule | Tests T26, T27, T28, T29 |
| RPM-A10 | Termination distinguished from loss of warrant; `effectiveTo` only from an ending event | Correction of Section 6.1 | Tests T17, T18, T19, T11 |
| RPM-A11 | Rule type required only of rules that contain an occurrent | Correction of RPM-A3 | `member of` through a role, `located in` by transitivity, `heavier than`: tests T34, T35, T36 |
| RPM-A12 | Participant binding stated as a representation-independent contract with three satisfiers | Restatement of RPM-A4 | Act of Buying and Act of Employment: tests T06, T07, T09, T31, T32 |

The participation projection discussed in review is covered by the event type: `uses` is an event rule that keeps two participants of one process. No fourth type was needed.

### Open

- [ ] Which satisfier to recommend for new data. The contract is fixed; the recommendation is not.
- [ ] Confirm that `has object` may be read as the good in a purchase.
- [ ] Add a fixture for destruction of the good.
- [ ] Run the rules against real instance data. The fixtures are small and hand-written.

# Relational view specification (draft 1)

Jan 2, 2027 · For Aaron's review · Corrected after the [completeness review](../reviews/08-completeness.md)

The Relational view takes what sources claim and says which relationships hold on a given date, and why. [PRA-01](../relational/PRA-01-draft-3.md), [PDM-01](../relational/PDM-01-draft-3.md) and [RPM-01](../relational/RPM-01-draft-3.md) decide what is true of a relationship. This document adds what a program needs to apply them: its files, how a declaration and a decision are written, what a rule's query runs over, and when it stops.

**State.** A draft. It governs nothing until an accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest. It gives no permission to build. It closes gaps 1 to 9 of the [completeness pass](../alignment/completeness-pass.md), and part of gap 23. Some of its answers change texts in force. The wording is in [Amendments](#amendments-to-texts-in-force), and those texts are untouched. MUST, MUST NOT, SHOULD and MAY have their BCP 14 meanings.

## What it does

|  |  |
| --- | --- |
| **Takes in** | A request, the claims in use with their traces and manifests, declarations, and optionally decisions, statements by people, and one identity view |
| **Gives back** | Five files, or a refusal with a stable code |
| **Never does** | Write a declaration, match two things, choose between conflicting claims, change a claim, or use a clock, network, database or language model |

The same code runs in a browser and in Node.js. It needs a SPARQL 1.1 engine, which Aaron allowed on 31 December.

## Two contradictions, settled

**How a rule tells buyer from seller.** The architecture says by the mapping named in the trace, never by the label. RPM-A21 reads the label. The architecture is the higher text, and it is right on the facts: two fields can have one name. So a declaration names the *mapping*, the service reads the trace, and the rule receives a named position (RV9). No rule ever sees a label.

**Whether a withdrawn value still shows.** The architecture says the property graph uses the decisions, and the projection standard leaves them out. The architecture governs here too. A withdrawn value or type stays on record and no longer counts, in the relations, in the property graph and in entity resolution alike (RV15).

## Inputs

All are JSON files in UTF-8, except `graph.nq`. Their layouts are in the [schema](relational-view.schema.json). A member the schema does not list is refused.

| Input | Contents |
| --- | --- |
| Request | The date asked about, the cut-off or `null`, which question the cut-off asks (RV2), the namespace for things this service names, and the people whose decisions count, each with what they may decide |
| Graphs in use | For each reading: the SHA-256 of its manifest, and when the caller added it |
| For each reading | The `graph.nq`, `trace.json`, `report.json` and `manifest.json` of the projection standard |
| Declarations | One file for each relation |
| Decisions, optional | One file with every decision on record |
| Statements, optional | One file with the relations that people state directly |
| Identity view, optional | The file of ERS §4.6 |

- **RV1. Readings in use.** Only listed readings are used. The list gives the day each graph was added. One reading MAY be listed with several graphs, when its mapping was corrected. Then only the one added last counts, or the one added last by the cut-off (RV2). Two added at the same moment are refused. The others stay on record, so the same words never count twice, and a corrected mapping is no second witness. One graph MAY be listed with two manifests: the source was read twice.
- **RV2. Cut-off.** A cut-off asks one of two questions, and the request MUST say which:

| `asKnown` | Question | What counts |
| --- | --- | --- |
| `then` | What could we have said on that day? | Graphs added, decisions taken, statements made and declarations accepted by that day, and an identity view that used nothing later |
| `reprocessed` | What would today's mappings and declarations have made of what we had that day? | Readings *received*, statements made and decisions taken by that day. Mappings and declarations as they are now. The output says so |

  The first follows from Aaron's decision on past dates (PDM-A28): "what did we have grounds to say". A mapping corrected in March was no ground in February. The second is useful after such a correction, and is never shown as the first. The [review](../reviews/08-completeness.md) asked for this separation (C4, D2).
  - The day a file was received is in its run record ([intake](../intake/intake-and-repeat-extracts-draft-1.md), IN2). A file exported in March and received in June was no ground in April.
  - Old mappings, declarations and identity views must therefore be kept with the day they were added, as the graphs already are.
- **RV3. The identity view must fit.** Its manifest lists the readings it was made from, and its own cut-off. The run is refused when one of those readings is not in use, or when the request has a cut-off and the view has none or a later one. Otherwise a match first found in March could answer a question about what was known in February. Readings in use that the view did not see are reported, and their things stay unmatched.

## Declarations

PDM-01 §3 says what a declaration contains. This is how it is written.

- **RV4. One file, one relation.** Members have the names in the schema. A field that PDM-01 requires is required there. Two files for one relation are refused.
- **RV5. Accepted by a person.** `acceptance` holds who accepted it, when, and the digest of what was accepted: the SHA-256 of the file's RFC 8785 form without `acceptance`. When the digest does not match, the declaration changed after it was accepted, and it counts as not accepted. A declaration that is not accepted gives no edge. Its claims are kept and reported.
- **RV6. Tests run first.** Each rule needs at least one test that holds and one that does not. A test is a small list of bound facts, a date, and whether the relation holds between two things. If one fails, the declaration is defective and gives no edge (PDM-01 §4.3). Relations without a rule have exemplars for people instead.
- **RV7. Where the facts come from.** `bindings` says which claims fill which position. Each entry is one of these:

| Form | Gives |
| --- | --- |
| `{"name": "buyer", "contract": …, "mapping": …, "from": "subject"}` | For each relation the trace ties to that mapping: *subject* `buyer` *object*. With `"from": "object"`, the two are turned round |
| `{"name": "completedOn", "contract": …, "field": …}` | For each accepted value of that field: *the thing it is about* `completedOn` *value*. A field about the record itself gives nothing |
| `{"name": "partOf", "predicate": …}` | Each claimed relation with that IRI, from any contract |

- **RV8. Positions.** `positions` lists, for a class of act, which names are required, which are optional and which must differ. Each resolves to at most one entity. An act that fails gets none of the listed bindings, and the failure is reported (RPM-R5). Types and matches are applied before the check.
- `times` names, for one mapping of one contract, the fields that hold the relation's start, its end or the source's own observation date (PDM-A25, PDM-A30). They are read at the same record as the relation. That works only for a field that holds at most one object. When one record lists several, nothing says which date belongs to which, so the declaration is defective. Two *fields* with a date each are two entries.
- `existence` names a binding whose dates show that the subject exists. A record about a thing does not show it: staff lists keep people who have died. A declaration with the presumption *holds while the subject exists* and no such binding is defective.

```json
{"kind": "relation-declaration", "predicate": "https://example.org/rel/purchasedFrom", "version": "1.0.0",
 "label": "purchased from",
 "bindings": [
  {"name": "buyer",  "contract": "nsc:example:shop", "mapping": "att:order.buyer",  "from": "subject"},
  {"name": "seller", "contract": "nsc:example:shop", "mapping": "att:order.seller", "from": "subject"},
  {"name": "completedOn", "contract": "nsc:example:shop", "field": "att:order.date"}],
 "positions": [{"class": "https://example.org/class/ActOfBuying", "required": ["buyer"], "distinct": [["buyer", "seller"]]}]}
```

That is a part of the [full example](example/declaration.purchased-from.json).

## What a rule's query runs over

The projection's statements are in named graphs, and a rule names none. Run on the projected file as it stands, a rule finds nothing.

- **RV9. The facts graph.** The service makes one plain graph for a query, and it is the query's default graph. It holds only two things: the `rdf:type` statements of things, and the bindings of RV7 under `urn:semantic-etl:bind:`. It holds no labels, roles, records, field properties or named graphs. So a rule does not depend on how the RDF is laid out, and a change of mapping changes the declaration and not the rule.
- **RV10. How it is made,** in this order: take the readings in question; leave out what was withdrawn (RV15); keep only the latest answers (below); leave out readings that have lapsed for this relation (RPM-A14), except for ends and conflicts; replace each matched thing by the first node of its group in code-point order, with split nodes left alone; write the bindings; check the positions. A date with a time becomes its UTC date.
  - *Latest answers.* For a value, and for a name that `positions` lists, only the latest reading in which that source answers for that subject counts. Two readings at the same time both count. Without this, a date or a buyer that the source has corrected would block the relation for good, because the old answer stays on record. A reading that is silent changes nothing. For every other relation, all readings count, so nothing is lost when a later one leaves it out. This is the rule of projection B5 and PDM-01 §5.6, applied to what a rule reads.
- **RV11. Three runs.** Each rule runs over the facts of the sources accepted on record together, over each source alone, and over all together. The first two decide admission, as RPM-01 §3.6 says. What only the third finds is Recorded. Ends and conflicts use the first alone.
- **RV12. Rules over current relations** run over the current edges instead. Each edge is one statement with its own IRI. Each assertion behind it is also a node, `urn:uuid:` and its identifier, with `subject`, `predicate` and `object` under the same prefix as the bindings.
- **RV13. What a query may use.** SPARQL 1.1 SELECT for rules and ends, ASK for conflicts. `$now`, `$s`, `$o` and `$support` are replaced by their terms before the query is read. These are refused, because they make an answer depend on the engine, the moment or something outside the files: `SERVICE`, `FROM`, `GRAPH`, `NOW`, `RAND`, `UUID`, `STRUUID`, `BNODE`, `SAMPLE`, `GROUP_CONCAT`, `LIMIT`, `OFFSET`, and a name in the bind prefix that neither the declaration nor RV12 defines. A support MUST be an IRI.

## Decisions and statements by people

- **RV14. A decision** has an identifier, a kind, a target, a reason, who took it and when. A *retract* may also state a scope (RV16). To *supersede* also names the replacement. A decision is never changed.

| Kind | Target | Effect |
| --- | --- | --- |
| `retract` | An assertion, a value or a type | It was wrong, and counts nowhere |
| `reject` | An assertion | It does not meet this relation's policy. Entity resolution still counts it |
| `supersede` | An assertion | Another one is used in its place. Entity resolution still counts it |
| `withdraw` | An earlier decision | That decision no longer applies, from this date on |

- **RV15. What a retraction does.** A retracted assertion supports no edge. A retracted value is not a start, an end, a binding, a name for matching or a property. A retracted type is not a label and does not complete a rule. A thing that loses its last type stays, without a label. Each stays on record, with the decision beside it. A retracted assertion has the status Rejected, and its reason names the decision. When the newest value is retracted, the one before it counts again, as PDM-A27 already has it for relations.
- **RV16. How far a retraction reaches.** It can say one of two things, and means the first when it says neither. `this-reading`: what this one reading says. `this-source`: the same statement by the same source in every reading, earlier or later, until the retraction is withdrawn. Each later repeat is kept and reported. The same statement from another source counts in both cases. *Aaron decided the default on 2 January 2027: see [below](#decided-by-aaron).*
  - A value node alone does not name a reading, because identical bytes read twice give one node. So the target of a value or a type also names the manifest.
  - *This reading* is the contract ID, the extract and the reading time. A corrected mapping gives the same reading a new graph, a new manifest and new assertion identifiers. A retraction that hung on those would silently end with the next correction. It stays, as long as the corrected graph makes the same statement.
  - For a relation, the same statement means the same source, contract, mapping, subject and object. For a value, the same thing, field and value. For a type, the same thing and class. A described thing is compared by its values, as in PDM-A24.
- **RV17. Who may decide.** A source may retract its own claims. A person's decision counts only when the request names that person, and only for the sources and relations it gives that person. With none given, that is all of them. Any other decision is kept, not applied, and reported.
  - *Several decisions.* A target counts for nothing as long as one applied *retract* stands against it, and not for the relation as long as one *reject* does. So the order in which decisions were taken or listed never matters. A *withdraw* lifts exactly the decision it names, and can itself be withdrawn. Two that name each other are refused. The service compares names. It cannot tell who typed them, so whoever runs it has to protect the files.
- **RV18. A statement by a person** is a relation between two things already in the claims in use, with the day it was made and, if known, its start and end. The person is the source, written `person:` and the name. So the declaration's admission policy decides whether that person is believed, exactly as for a system. Two people are two sources. Nothing enters without a source. Values and types are not stated this way: they go in a file with a contract.

## The evaluation

PDM-01 and RPM-01 state the rules. They are applied in this order, and the result never depends on the order of the input.

1. Check the inputs, and leave out what the cut-off excludes.
2. Apply the decisions.
3. Make one assertion from each claimed relation of each reading, and from each statement (PDM-01 §5.8).
4. Run the rules over the facts. Each match gives one derived assertion for each support and start.
5. Find the ends, then decide which assertions are current on the date.
6. Admit: on record, or by corroboration.
7. Supersede: a source's later answer, then a description stated again.
8. Contest: an end that the source contradicts, a rule's conflict, then two objects where only one is possible.
9. Run the rules over current relations until nothing new follows, and repeat the last check of step 8. Drop what rests on a contested premise.
10. Write one edge for each relation with an Accepted, current assertion.

- **RV19. Identifiers.** An asserted relation has the identifier of PDM-01 §5.8, in the space of its own graph's namespace: the graph's name up to `graph/`. So two graphs with different namespaces cause no doubt. The others are UUID version 5 in the space of the request's namespace, from the RFC 8785 form of:

| For | Array |
| --- | --- |
| Statement by a person | `["statement", person, subject, predicate, object, day, start, end]` |
| Derived assertion | `["derived", predicate, rule ID, SHA-256 of the query, subject, object, supports, start]` |
| Entailed thing | `["entailed", assertion identifier, its key in the declaration]` |

  An unknown date is `null`. Supports are sorted by code point. Subject, object and supports are as the rule returned them, after matching, so a changed match gives a new derived assertion.
- **RV20. Start of an edge.** When the supporting assertions that state a start all state the same one, it is the edge's start. When they differ, the start is `null` and the difference is reported. No source is preferred (as in PDM-A30).

## Outputs

Five files in canonical form (RFC 8785). Lists are sorted by the RFC 8785 text of their entries.

| File | Contents |
| --- | --- |
| `assertions.json` | Every assertion, with the fields PDM-01 §5.1 fixes, and the places in the source. Derived ones name the rule and supports, and have no reading or recording time. Claims and statements in it do not depend on the date asked about. A derived one is there when its rule matches on that date |
| `evaluation.json` | For each assertion: status, operational state (`null` without an accepted declaration), end, reasons, and for a derived one what it rests on: the assertions and value nodes that filled its positions |
| `relations.json` | Each edge: subject, relation, object, start, the assertions that support it, and what it omits of a larger event |
| `entailed.json` | Each thing that must exist, its class, its statements and the assertion that entails it. Only for edges |
| `manifest.json` | `layer: relations`, the date, the cut-off, the SHA-256 of every input and of the other outputs, matched groups, the report, and the versions of this text and of the SPARQL engine |

- **RV21. Entailed things are kept apart.** They are never evidence (RPM-A17), and no other service reads them as claims. The property graph does not show them: its nodes are the things in the claims. It counts them as left out.
- **RV22. Possible groundings are not written.** The declaration lists how a relation could have come about. The same list on every edge would say nothing about any one of them.
- **RV23. The manifest cannot hold its own digest.** Whoever needs it computes it.

### Report codes

| Code | Meaning |
| --- | --- |
| `no-declaration`, `not-accepted`, `defective` | Why a relation can give no edge |
| `position-missing`, `position-ambiguous`, `positions-not-distinct` | RV8, with the act and position |
| `binding-empty` | A binding names a contract, mapping or field that no reading in use has |
| `identity-undetermined` | Two objects where one is possible, and the view does not say they differ |
| `view-narrower` | A reading in use that the identity view did not see |
| `dates-disagree`, `starts-disagree`, `end-before-start` | PDM-A30, RV20, and an end placed before the start of its own support |
| `origins-joined` | Groups of sources counted as one (PDM-A29) |
| `decision-not-applied` | The person is not named in the request, or the target is not in use |
| `retracted-repeated` | RV16 |
| `statement-unknown-thing` | RV18 |

### Refusals

| Code | When |
| --- | --- |
| `RVW-01` | An input is missing, unreadable, of an unknown version or breaks the schema, or a file does not match its manifest's digest |
| `RVW-02` | A reading's manifest does not say `layer: claims` |
| `RVW-03` | Two graphs of one reading were added at the same moment (RV1) |
| `RVW-04` | The identity view does not fit (RV3) |
| `RVW-05` | Two declarations for one relation, or a query breaks RV13 |
| `RVW-06` | The input or the result is larger than the caller's limit |

They are checked in this order. The first that applies stops the run with nothing written, and names every fault of that kind.

## Decided by Aaron

**A retraction that does not say how far it reaches covers only that one reading.** Aaron chose this on 2 January 2027. These were the options.

Someone finds that HR has the wrong manager for Lee, and retracts the claim with a reason. Next month HR's file still says the same. Each retraction can say how far it reaches. What should it mean when it does not say?

| | What you get | What it costs |
| --- | --- | --- |
| **That one reading (chosen; the [review](../reviews/08-completeness.md) recommended it too)** | Nobody silences a source by accident. Whoever wants more says so once | A known error comes back with the next file when the person forgot to say more. Until someone notices, it shows as true |
| **Every repeat by that source** | An error is corrected once | If HR turns out to be right, the relation stays hidden until someone withdraws the retraction |

My first version had only the second. An explicit scope makes both available, so the default can be the one that hides less.

## Amendments to texts in force

These take effect only through a Change Set.

| Text | Where | New wording |
| --- | --- | --- |
| RPM-01 | §3.5, satisfier "Projected reference", and the first point of "Reading projected claims" | "The mapping named in the trace, declared for one contract, as in the Relational view specification, RV7. The role node's label is for people and MUST NOT be used." New amendment RPM-A24. The query beside it is removed |
| RPM-01 | §3.6, last sentence on local data | "A person's statement names that person as its source, and the admission policy decides. No data enters without a source." |
| PDM-01 | §3, table of fields | Add: "Bindings, positions, times and existence: which claims fill the declaration's names. Required if a rule or a declared date uses them" |
| PDM-01 | §5.1, "Two dates, not one" | Add the two questions of RV2. "Used" includes the mapping, the declaration and the identity view |
| PDM-01 | §5.9 | The target of *retract* may also be a value or a type. Add the kind *withdraw*. "Authorized person" means a person named in the evaluation's request. New amendment PDM-A32 |
| Projection standard | B1 | Add to the inputs: the decisions. They MUST be the ones the Relational view used, by digest. If they differ or are missing, nothing is written |
| Projection standard | B2, B5 | A retracted value or type does not count. If the newest value is retracted, the one before it counts. It stays in the evidence, marked with the decision |
| Projection standard | B9 | `assertions.json` is the Relational view's file, copied unchanged. An entry without a graph is a derived assertion or a person's statement, and says which |
| Projection standard | B15 | Add a category: entailed things |
| Projection standard | B12 | "Only the graph that RV1 and RV2 select" in place of "only the graph the caller names as current" |
| Projection standard | B14 | Add the digests of the decisions, of the identity view and of the Relational view's manifest, and `asKnown`. A changed decision then shows even when no edge changed |
| Projection standard | A17, B14 | A17 covers every file of Part B too: RFC 8785, lists sorted as in Part A. A member that is unknown is `null`, and is never left out. A digest is taken of the file's bytes |
| Architecture | Property graph, "Takes in" | Add: the decisions |
| ERS-RS-CORE | §4.5, "It is retracted" | A retraction reaches as far as its scope says (RV16), and a value is named with its reading |
| ERS-RS-CORE | §4.6, manifest | Add `ers:reading`, the SHA-256 of the manifest of each reading used, and `ers:cutOff`, the last day of anything used, or `null`. The list of all inputs does not say which of them are readings |

Until ERS has those two members, RV3 cannot be checked, and a run with an identity view is refused.

## When it is done

1. The 99 fixtures of the relational drafts give the same answers through these files, in Node.js and in a browser.
2. Each refusal has a case that writes nothing, and a case with two faults gives the earlier code.
3. Each report code has a case.
4. Shuffling every input list changes no byte, except the digests of the shuffled inputs.
5. Two SPARQL engines give the same output, except the engine's name.
6. Someone other than the builder wrote or checked the expected results.

None of this is done. What exists is an [example](example/) on invented data: the checks of the new rules, written by the author of this text. Its README says what they leave out.


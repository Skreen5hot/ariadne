# Projection standard (draft 4)

Jan 2, 2027 · Aaron Damiano

This is the one standard for turning source records into graphs. **Part A** writes what a source says as RDF claims. **Part B** builds a property graph from that RDF, as the standard way for developers to use the data. The RDF stays the source of truth, and nothing is written back from the property graph.

It would replace the Graph Pattern Standard v0.3 and PROJECTION v0.2. [Annex 1](#annex-1-what-happened-to-every-earlier-rule) says what happened to every rule of both.

**State.** This file is in force once the accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest. Until then it is a draft. Nothing is built from it yet. Rules that rest on the NSC revision, among them parts of A8, A9, A27 and A28, have no effect until the nsc repository takes that revision in. MUST, MUST NOT, SHOULD and MAY have their BCP 14 meanings. Rules A1 to A18 and B1 to B11 keep their numbers and subjects from [draft 2](projection-standard-draft-2.md).

**Changed from [draft 3](projection-standard-draft-3.md)**, after the [review of January 2027](../reviews/04-projection.md): A3, A8, A9, A11, A14, A17 to A19, A23, A24 and A28; B1, B2, B4 to B7, B9 and B14; C1, C4, C7 and C10. A29, A30 and B15 are new.

## Decided: a value about a thing gets its own node

Aaron chose this on January 1, 2027.

The Graph Pattern Standard lists as settled that an ordinary value sits directly on the record (P-2a). Here, a value about a thing gets its own node (A2). That standard reopens a settled decision only for a failure, an ontological inconsistency or an unmet approved question. The ground here is loss of accepted meaning:

- The dictionary format it was written for (`sddVersion` 2) could not say which thing a value is about. Format 4 says it for every field, and says whether the value *designates*, *describes* or *prescribes* that thing.
- A literal placed on the record has nowhere to hold either fact. A cost center code on an organization record would read as a fact about the record.
- That standard names this case itself: V-2 reopens when an SDD can state an explicit target.

A value about the record itself, with no class, still sits on the record, as P-2a has it (A3).

## Part A: records to RDF

### Inputs and checks before writing

| Input | What is read from it |
| --- | --- |
| Accepted SDD, `sddVersion` 4, made from an NSC, in its full form | Things, mappings, null equivalents, and the contract it was accepted for |
| The NSC | Contract ID, field and entity names, cardinality, identity strategy |
| The Executor's result | Records, places, values, references, rejections and collisions |
| For a reference to another contract: that contract's accepted SDD and result | Whether the target's type is accepted, and that the target exists |
| Run record, from the caller | Source system, reading time, and the namespace IRI, which ends in `/` |

- **A18. Stop before writing.** The Projector MUST write nothing when any of these holds:

| Code | Condition |
| --- | --- |
| `PRJ-01` | An input is missing, unreadable or of an unsupported version |
| `PRJ-02` | The SDD or the Executor's result belongs to another contract, by ID or by computed digest |
| `PRJ-03` | The Executor's result says it may not be published |
| `PRJ-04` | A mapping names an entity or field the contract lacks, or maps it as another kind |

  They are checked in this order, and every fault of the first failing row is named. *Computed digest* is the one NSC §6.5 computes from the contract's content. The SHA-256 of a file's bytes shows only that the file is intact, and is never used to pair. Otherwise a contract that was merely reformatted would no longer fit its own mapping.

- **A19. Nothing is decided twice.** The Projector MUST take records, resolved references and accepted kinds from the Executor, and classes, things and relations from the SDD. It MUST NOT compute its own answer to any of them. The SDD service checks domains and ranges over the whole SDD (its R-S35), so that check is not repeated. That check skips a relation when one end has no accepted mapping. So the Projector MUST write a relation only when both ends have an accepted type, and for a target in another contract only when that contract's own SDD and result are supplied and match the pin. Otherwise it reports `target-not-mapped`.
- **A30. Keys are opaque.** A field or entity key is compared as a whole and never split or read for meaning. Compact terms in the SDD are expanded with the context that SDD format pins.
- **A20. Accepted mappings only.** A key that the SDD lists as open or retired MUST give no statement. It is reported.

### What is written

`R` is a record node, `S` the thing a record is about, `V` a value node, and `X` another thing a value is about.

| Rule | For each | Statements |
| --- | --- | --- |
| **A1** | Place where a record of a mapped entity appears | `R` type *record class* · `R` *is about* `S` · `S` type *referent class* |
| **A2** | Accepted value mapped as about a thing | `V` *field property* value · `V` *in record* `R` · `V` *role* `X` · `V` type *value class*, when one was accepted. `X` is `S` when the value is about the record's own thing |
| **A3** | Accepted value mapped as about the record | With no value class, in a field that holds at most one value: `R` *field property* value. With a class: `V` type *value class* · `V` *field property* value · `V` *in record* `R`. In a field that can hold several, the same without a class (A23) |
| **A4** | Accepted value about a thing other than `S` | Also `X` type *its class*, and `S` *relation* `X` when a person chose a relation |
| **A5** | Resolved reference | `S` *relation* `S′`, by the direction rule below |
| **A6** | Resolved reference whose relation is *has participant* | Also a role node `O`: `O` type *role* · `O` label *field name* · participant *bearer of* `O` · `O` *has realization* process |

- **Shared subject.** All places of one record share one `S`. Each place has its own `R`, even when two places say the same thing.
- **A21. Direction.** For an NSC reference with `containment: referenced`, the owner's thing is the subject and the target's thing is the object. With `containment: contained`, the contained target's thing is the subject and the owner's is the object, because the SDD checks and accepts it in that direction (R-S8). In A6, the process is the relation's subject and the participant is its object.
- **A22. No relation.** `sdd:NoRelation` gives no statement. It is reported.
- **Target in another contract.** `S′` is named from that contract's ID and entity. Its type and records are in the graph of that contract's own run.
- **Classes come only from the person.** When no value class was accepted, none is written. *Designates* has a CCO domain, so a reasoner will still infer that such a value is a designative information entity. The person accepted that by accepting the role.

### Terms

| Name here | IRI | Source |
| --- | --- | --- |
| *is about* | `cco:ont00001808` | CCO 2.2 |
| *designates*, *describes*, *prescribes* | `cco:ont00001916`, `cco:ont00001982`, `cco:ont00001942` | CCO 2.2 |
| *role*, *bearer of*, *has realization*, *has participant* | `bfo:BFO_0000023`, `bfo:BFO_0000196`, `bfo:BFO_0000054`, `bfo:BFO_0000057` | BFO 2020 |
| *in record* | `https://skreen5hot.github.io/SemanticDataDictionary/ns/projection#inRecord` | PROJECTION v0.2. It says only where a value was read |
| *as written* | `<namespace>vocab/asWritten` | This standard. Parent of every as-written property |
| *field property* | `<namespace>p/<uuid>` | One per field (A14). It is not an ontology term |

`cco:` is `https://www.commoncoreontologies.org/` and `bfo:` is `http://purl.obolibrary.org/obo/`. CCO 2.2 means the release tag at commit `0bc7d33`. SDD still pins 2.0, and has ruled the move but not made it. Until it does, an SDD term that 2.2 deprecates MUST be reported as `term-deprecated`, and is still written.

CCO's own value properties MUST NOT be used. In 2.2 they are deprecated, and their domain is still *Information Bearing Entity*, a material thing, which contradicts a value that is information. I read this in the 2.2 file.

### Values

- **A7. Types.** An accepted value is typed by its NSC kind:

| NSC kind | Type |
| --- | --- |
| `integer`, `decimal`, `boolean`, `date`, `time` | The XSD type of the same name |
| `datetime` | `xsd:dateTime` |
| Any other scalar | Text (`xsd:string`), with no language tag |
| `object`, `binary` | Not written. Reported as `kind-not-covered` |

- **A8. Written form.** What is written depends on whether the contract changed the value:
  - *No operation changed it.* A value already valid for its type MUST be written exactly as the source wrote it, so `12.50` survives. A JSON number that is not valid as it stands is written in full digits, with no digit dropped and no zero added beyond those the exponent needs: `1.0` in an integer field becomes `1`, and `1e3` becomes `1000`.
  - *An operation changed it.* The accepted result MUST be written. If the contract parses `+007` into `7`, the graph says `7`, although `+007` is also valid XSD. The source's text is in the lineage.
  - A number whose exponent is beyond 1,000 either way is a misfit already ([NSC revision](../source-contract/NSC-revision-draft-2.md), N6), and A9 applies.
- **A9. As written.** No value is removed. Two kinds of text are not accepted values: a *misfit* in the Executor's result, and text that the mapping lists as a null equivalent. Each gives `V` *as-written field property* text · `V` *in record* `R`. It has no class, no role and no thing, and it is also reported. Null equivalents are compared with the exact source text, before any operation.
- **A10. Conflicts.** Conflicting values MUST all be written, each on the node for the place that stated it. The contract's collision policy has already decided whether the records survive.
- **A23. Lists.** Each value in a field that can hold several gets its own node, also when it is about the record and has no class. Otherwise two equal values in one list would become one statement. This goes before A3. Its source position is kept in `trace.json`. An empty position gives nothing, and the others are not renumbered.
- **A27. Supplied by the contract.** A value that the contract put in place of an absent one (NSC revision, N20) is not the source's claim. It is not written, and is reported as `supplied-by-contract`. NSC's N32 already keeps it from identifying a record or resolving a reference.
- **A28. Units.** When the contract states a unit for a field, each of its values is also reported as `unit-not-written`, with the unit's text, or with `unknown` when the contract declares a unit and this place has none. A reader MUST NOT show such a value as a complete measurement.
- **A24. Text RDF cannot hold.** An unpaired surrogate from a JSON escape is not valid in RDF. The value is reported as `not-representable`, in the escaped form the Executor's result gives.
- **A29. Which rule applies first.** One item can meet several rules. The first that fits decides: no accepted mapping (A20), rejected match, supplied by the contract (A27), absent (A11), text RDF cannot hold (A24), kept as written (A9), accepted (A2, A3). So an as-written or supplied value never becomes a name, a relation or a designator.

### What is never written

- **A11.** Nothing in the graph for an item the Executor reports as absent, or for an unresolved, rejected or undecided one. Each is reported, with its original text if it had any, once for each place and field. That includes a reference with no value: a rejected record of another entity at the same place does not explain it. An empty text that the contract preserves is not absent. It is an accepted value, and is written as an empty text.
- **A12.** The Projector MUST NOT write a relation nobody chose, a narrower type, an act or event nobody mapped, an inverse, a subclass or other axiom, `owl:sameAs`, or any literal on `S` or `X`.

### Names

- **A13.** Every node is `<namespace>id/<uuid>`. There MUST be no blank nodes, counters or random values. The UUID is version 5:

```text
space = uuid5(NAMESPACE_URL, namespace)
uuid  = uuid5(space, the array below as RFC 8785 JSON, in UTF-8)
```

- **A14.** What each name is computed from:

| Name | Array |
| --- | --- |
| Thing a record is about, `S` | `["thing", contract ID, entity key, identifier]`. With `provisional` identity, the extract digest is added at the end |
| Record, `R` | `["record", contract ID, extract digest, entity key, collection ID, artifact ID, location]` |
| Value, `V` | `["value", IRI of R, field key, position]` |
| Other thing, `X` | `["other-thing", extract digest, IRI of S, thing key, values]`. `values` is an array of `[field key, [accepted values as the source wrote them]]`, for every accepted field about that thing in that entity, sorted by key. A field with no accepted value has an empty array |
| Role, `O` | `["role", IRI of R, field key, position]` |
| Field property | `["property", contract ID, field key]` |
| As-written property | `["property-as-written", contract ID, field key]` |
| Claims graph | `["graph", contract ID, extract digest, digest of the Executor's result, SHA-256 of the SDD file, this standard's version]` |
| Vocabulary graph | `["vocabulary", contract ID, computed contract digest]` |

   - *Digest of the Executor's result* is the SHA-256 of its bytes, which are canonical.
   - *Identifier* and *location* are the exact strings in the Executor's result.
   - *Extract digest* is the SHA-256 of the RFC 8785 array of `[artifact ID, SHA-256]` pairs, sorted by artifact ID.
   - Field properties use `<namespace>p/<uuid>`, and graphs use `<namespace>graph/<uuid>`.
   - Two places of one record share an `X` only when they state the same values about it in one extract. Nothing else ever joins two things.

- **A15.** The Projector MUST NOT write an identifier inside an IRI. The hash hides an email address from view, but does not protect it from someone who can guess it.
- **A16.** A source read more than once MUST have its own stable contract ID, because names depend on it. NSC-GEN's default ID comes from the file, so it changes with every extract. The run record's source system MUST also keep one name in every contract and extract of that system, because corroboration counts systems (PDM-01, Section 5.8).

### Outputs

| File | Contents |
| --- | --- |
| `graph.nq` | The claims graph and the vocabulary graph |
| `trace.json` | For each `R`, `V`, `O` and relation: the mapping behind it, its place, and any limitation recorded on that mapping. Every row about a value or reference states its position, and one value alone is at 0 |
| `report.json` | One row for every item withheld or kept only as written: code, key, place, and value or reason where there is one |
| `manifest.json` | `layer: claims`, which entity resolution requires (ERS-R-71). Computed digest of each contract, SHA-256 of every input file and of `graph.nq`, `trace.json` and `report.json`, the ontology release, the extract digest, both graph names, source system, reading time, version of this standard, and for each field its property, name, entity, kind, unit if declared, and whether it can hold several values. It cannot hold its own digest: whoever needs that computes it from the file |

- **A25. Graphs.** Every statement is in a named graph. The vocabulary graph depends only on the contract. For every non-reference field it declares both properties as `owl:DatatypeProperty`, each with the field's name as its label, makes the as-written one a subproperty of *as written*, and declares *in record* as `owl:ObjectProperty`. It states no domain or range.
- **A17. Same inputs, same bytes,** in a browser and in Node.js. `graph.nq` is canonical N-Quads: UTF-8, one space between terms, no type on plain text, only the escapes `\"`, `\\`, `\n`, `\r` and `\uXXXX` for other control characters, no duplicates, lines sorted by byte, and a final line end. The JSON files are RFC 8785, with list entries sorted by their own RFC 8785 text. A list that states an order, such as positions, keeps it. No output holds a build time, a duration or a file path.
- **A26. Chain of custody.** An earlier graph, trace, report or manifest MUST NOT be altered, overwritten or removed. A new extract, a corrected mapping or a new version of this standard gives a graph with a new name. Reading identical bytes again gives the same graph and one more manifest, because it is one more time the source said it. Nothing here treats a claim that is missing from a newer extract as ended.

### Report codes

| Code | Meaning |
| --- | --- |
| `missing`, `null`, `emptyString`, `emptyArray`, `no-value`, `no-observation` | The Executor's own statement that there was no value |
| `misfit`, `null-equivalent` | Kept as written (A9) |
| `not-mapped` | The SDD has no accepted mapping for the key |
| `undecided` | The mapping does not say what the value is about |
| `no-relation` | A person chose *no relation* for a contained record |
| `unresolved` | A reference found no retained record |
| `target-not-mapped` | One end of a relation has no accepted type, or the other contract's SDD or result was not supplied (A19) |
| `rejected`, `conflict` | The Executor rejected the match, or found a collision |
| `kind-not-covered`, `not-representable` | A7, A24 |
| `supplied-by-contract`, `unit-not-written` | A27, A28 |
| `term-deprecated` | See Terms |

The report says what the projection did. It is never evidence that something ended.

## Part B: RDF to a property graph

The property graph is a view for developers. It answers "what holds now?" for one date and one set of matching rules. It is plain JSON, so it needs no graph database, and it can be loaded into one.

```json
{"id": "…/8153174a…", "labels": ["Sensor"], "properties": {"sensor": "1"}}
{"id": "…/86320017…", "labels": ["Site"], "properties": {"site": "North"}}
{"type": "LOCATED_IN", "from": "…/8153174a…", "to": "…/86320017…", "evidence": ["…"]}
```

- **B1. Inputs.** Part A's graphs, manifests, traces and reports, the Relational view's output with its date and cut-off, a label list for classes and relations, and optionally an identity view. It MUST NOT read source files. The trace gives the order of a list, and the report gives units and what was withheld: RDF holds neither. The identity view MUST be the one the Relational view used, by digest. If it differs or is missing, nothing is written.
- **B2. Nodes.** One for each thing in the claims in use, labelled with its classes. Records, values and roles are not nodes. When later readings of one source repeat the same description of an `X` for the same thing, only the latest `X` is a node, and its evidence lists the earlier ones (PDM-01, Section 5.6). *Claims in use* are those read by the cut-off, or all of them when there is none. A view for January, as known in January, shows nothing first read in March. A thing with `provisional` identity is a new thing in every extract, because NSC says such identifiers are never equal (I-2). All of them are shown, each with `_provisional: true`. A source that is read again SHOULD therefore use another identity strategy.
- **B3. Edges.** Only relations that the Relational view shows as accepted and current. A recorded, contested, superseded, lapsed or ended claim gives no edge. An edge keeps its start date, and says which participants it omits when it simplifies a larger event.
- **B4. Properties.** A field's value sits on the thing it is about, under the field's name. If two fields would share a name on one node, both are prefixed with their entity's name, and if that is still not unique, with the contract ID too. Two fields are the same field only when contract and key agree, never because their names do. A name that starts with `_` is kept for this standard, so a field called `_x` is shown as `field__x`. A field that the manifest says can hold several values is always an array, in source order, even with one value.
- **B5. Properties are claims.** They mean "a source says so", because no admission rule covers plain values yet. For each source, field and thing, the values of the latest reading that stated any accepted value count. A newer reading with no value, a null, or only as-written text changes nothing. Earlier values stay in the evidence file. Latest is by the manifest's reading time, never by file order. Two readings at the same time both count. Only readings in use (B2) take part.
- **B6. Conflicts.** When places in that reading disagree, or sources disagree about a matched thing, the property is `null`. `_conflicts` then has an entry with the field, the reason and every candidate: its value, its claims graph (`scope`), its source system (`asserted_by`) and its value node (`via`). No winner is picked. This is the form SHML requires (C-18). Numbers are compared by value, so `12.5` and `12.50` agree. The spelling that comes first in code-point order is shown, and the evidence has the others. Two numbers agree only when their units also do: the same declared text, or both with no unit declared. `10 kg` and `10 lb`, or `10 kg` and 10 of an unknown unit, are a conflict with the reason *units differ*. Nothing is converted.
- **B7. Matched things.** Things appear as one node only when the entity resolution service matched them. The node uses the identifier of the first of its cluster's source nodes in code-point order, as the Relational view does, and lists all the nodes it stands for. Split nodes are left out before the first is chosen. The RDF is not changed. A pair the identity view does not mention stays separate.
- **B8. Numbers.** Integers and decimals are written as text, with the type given in the evidence, so that no JSON reader rounds them.
- **B9. Evidence.** Every edge names the assertions behind it, by the identifiers of PDM-01, Section 5.8. `assertions.json` lists each one with its graph, the digest of the manifest of that reading, its statement and its places. A graph name alone is not enough, because identical bytes read twice give one graph and two assertions. Every property has an entry in `evidence.json` naming the value node, record, graph and manifest digest, with its unit where the contract declares one. Part A's trace then gives the mapping and the place in the source.
- **B10. Rebuilt, never edited.** It is a pure function of its inputs. A correction goes in the source, the mapping or a decision, and the view is built again.
- **B11. As-written text.** The node of the record's own thing lists it in `_asWritten`, by field, so an ordinary property always has a usable value and nothing is hidden.
- **B12. One graph per extract.** When an extract was projected more than once, only the graph the caller names as current counts for this view. The others stay as history. A corrected mapping is our change, not a contradiction in the source.
- **B13. Readable names.** A class label becomes `Sensor` or `PlannedAct`, and a relation label becomes `LOCATED_IN`: words are split at anything but letters and digits, then joined. If two terms give one name, both add their local identifier, as in `Site_BFO_0000029`. The label list is an input, and its digest is recorded.
- **B14. What the view was built from.** `view.json` MUST state the envelope SHML requires (C-17). `_contract` is this standard's version and the digests of the predicate declarations and the label list. `_generated_at` is a time the caller gives, never the clock, so the same inputs still give the same bytes. `_derived_from` lists each claims graph with the digest of each manifest used, and `_assertion_index` is the digest of `assertions.json`. `_conflicts` lists every node and field in conflict, and is empty when there are none. `_scope_bounded_to` lists each source and extract used, and `_excluded_scopes` those the caller left out. `_evaluated_for` is the date asked about, `_known_by` the cut-off, and `_identity_view` the digest of the identity view. The last two are `null` when there are none.
- **B15. What was left out.** `left-out.json` counts nodes and statements separately, by category, and never one under the name of the other.

| Kept | Left out, and where to find it |
| --- | --- |
| Things, their classes and their current relations | Contested, lapsed, ended or unaccepted relations: the Relational view |
| Values on which every place agrees | Conflicting and earlier values: the evidence file and the RDF |
| Start dates and evidence links | Value classes such as *Proper Name*, and whether a value names or describes: the RDF |
| Which nodes were matched | Role nodes, record nodes, ontology hierarchy and reasoning: the RDF |

It is traceable, not lossless.

## Conformance

An implementation conforms when all of these hold on the shared fixtures. Expected files MUST be written from this text, never copied from an implementation's output.

| Check | Requires |
| --- | --- |
| **C1** | In the claims graph: no literal on a thing, no CCO value property, no axiom or `owl:sameAs`. In either graph: no blank node, and no default graph. The declarations of A25 are in the vocabulary graph only |
| **C2** | Every `R`, `S` and `X` has exactly the types the SDD gives it. Types a reasoner infers are not failures |
| **C3** | Every role and relation traces to an accepted mapping, in the direction of A21 |
| **C4** | Every value and reference in the Executor's result and every absence, appears in the graph or the report, by field and place. As-written text appears in both |
| **C5** | The graph is consistent under a reasoner with CCO 2.2, BFO 2020 and BFO's disjointness axioms. The same graph using *has text value* instead is inconsistent, which shows the check can fail. Dates and times are given to it as text, because OWL 2 reasoners need not accept those types |
| **C6** | Two runs in different environments give identical bytes |
| **C7** | Within one extract, no name depends on another record's values. Between extracts, names of `R`, `V`, `O` and `X` change, because they contain the extract's digest (A14). Compare instead by contract, entity, identifier, place, field and position: after one ordinary value changes, only that value's claim differs, and every `S` keeps its name. A new name is not a changed thing |
| **C8** | An earlier graph is byte-identical after a later extract is projected |
| **C9** | Every property and edge in Part B leads to a place in the source |
| **C10** | Each `PRJ` code has a case that stops with nothing written, and a case with two faults gives the one A18 puts first |

## Worked example

Eight invented sensor readings go through both parts. Files: [`projector-example`](projector-example/).

| Result | Count |
| --- | --- |
| Statements in the claims graph | 188 |
| Statements in the vocabulary graph | 31 |
| Property graph nodes and edges | 11 and 5 |
| Rows in the report | 10 |

Changed on 2 January 2027: the contract is now identified by its computed digest, the report has the missing sensor of R-005, trace rows state positions, and the property graph has its assertion index and correct counts. The 188 claims are the same statements under a new graph name.

What was checked on 1 January 2027, on draft 3's files:

- **Same claims as draft 2.** Draft 2's example has the same number of claims, and every predicate, class and literal occurs the same number of times. Node names changed (A14), and the vocabulary graph now lists every field. The property graph has the same labels and properties.
- **The review rebuilt the example** from the source rows without these scripts, and found the same claims and the same nodes and edges. It ran the reasoner again with the same result ([session 4](../reviews/04-projection.md), [C5](../reviews/ontology.md)).
- **Names can be reproduced from this text.** A separate Node.js check computed one of each kind of name in A14, and all of them are in the Python output.
- **Consistent claims (C5).** HermiT found no contradiction with CCO 2.2, which includes BFO, and BFO's disjointness axioms. That includes the as-written text. Two deliberately wrong versions were caught: one using *has text value*, and one giving each described thing an information class. Dates were given to the reasoner as text, because HermiT does not accept `xsd:date`.

The scripts cover only this example and are not the services. They treat every claimed relation as accepted, because there is no Relational view yet. The mapping file holds only the parts of an SDD this example needs, so it does not show that a real one can be read: the SDD service still refuses this contract, which is version 1.1. Not exercised: units, supplied values, a cut-off, contained references and A21's direction, lists, misfits, `provisional` identity, several artifacts or contracts, a second extract (B5, C8), matching (B7), name clashes (B4, B13), and the `PRJ` stops. The expected files are the scripts' own output, so the independently written ones that Conformance asks for are still missing.

## What this does not cover

- **Units.** CCO's *uses measurement unit* still has *Information Bearing Entity* as its domain in 2.2, so a value node cannot use it consistently. The [NSC revision](../source-contract/NSC-revision-draft-2.md) lets a contract state one, and until CCO has a consistent way, the value is reported as incomplete (A28).
- **Relations between two things when neither is the record's own.** The SDD has no place for them.
- **Following an `X` over time.** It gets a new name in each extract. Use a reference, or entity resolution.
- **Classes from values, acts behind references, time regions.** These need new SDD fields (Annex 1, X-1, X-3, X-4).
- **Jira Assets dictionaries.** The SDD service also accepts a Jira schema without an NSC. This standard needs an NSC, because record identity and values come through the Executor.

## Changes needed elsewhere

| Document | Change |
| --- | --- |
| SDD ADR-010 and the delivery plan | They give this step to an RML engine. Our Projector does it |
| SDD | Complete the ruled move to CCO 2.2, and retire PROJECTION v0.2 and the Graph Pattern Standard v0.3 only when this is accepted and has passed with a real SDD, a JSON source with repeats and gaps, a corrected mapping, two sources and a reversed match |
| NSC | The [revision, draft 2](../source-contract/NSC-revision-draft-2.md), which A8, A27 and A28 rely on |
| EPS | Keep every earlier graph, trace, report and manifest (A26) |
| Semantic publication profile | It reads this property graph and does not build its own |

## Annex 1: what happened to every earlier rule

**Kept** means the same effect, perhaps reworded. **Changed** and **Dropped** give the reason.

### Graph Pattern Standard v0.3: rules

| Rule | Result | Now |
| --- | --- | --- |
| T-1, T-2 Pinned terms | Changed | Terms table. CCO 2.2 replaces 2.0, as SDD has ruled. *In record* and *as written* are added |
| T-3 Named ancestry only | Dropped | No rule here chooses by ancestry |
| T-4 No label, `sameAs` or axioms | Changed | A12. One exception: role nodes carry the field's name as a label, from PROJECTION R2. Otherwise two roles of one person could not be told apart |
| T-5 No CCO value properties | Kept | Terms. Checked again in 2.2 |
| T-6 Prefixes, language tags | Kept | Terms, A7. NSC declares no language |
| G-0 Accepted mappings only | Kept | A20 |
| G-1, G-1.1 Computed names | Changed | A13, A14. A JSON array replaces the U+001F separator, so no value can imitate a boundary |
| G-1.2 Stable names | Changed | `S` stays stable. An identifier missing from a later extract is no longer gone: its graph is kept (A26) |
| G-1.3 One value node per distinct value | Changed | One per position, so repeats and order survive, as NSC I-16 requires |
| G-1.4, G-1.5 No identity, no projection | Changed | The Executor rejects such a match and keeps its values. An entity whose contract says `provisional` is projected, with names that last for one extract |
| G-1.6 One thing per source record | Kept | A1, with NSC's meaning of a record: one identifier, one or more places |
| G-1.7 A property per field | Kept | A14, A25 |
| G-1.8 An identity collision refuses the extract | Changed | NSC I-9 and I-10 let the contract decide, and came later |
| G-2 Record, thing, *is about* | Kept | A1 |
| G-3 Value is *continuant part of* the record | Changed | *In record* says only where it was read. No source makes a claim about parts |
| G-3 Fields inherited from a parent type | Dropped | NSC gives each entity its own fields |
| G-4 *Designates* only for identity or label fields | Changed | A2. The person now states the thing and the role, so neither is inferred |
| G-5 One typed literal, as written | Changed | A7 to A9. `time` is now `xsd:time`, because NSC requires a zone. A value that does not fit is kept as text, not lost |
| G-6 No guessed joins | Kept | A5, A11 |
| G-7 Canonical output | Kept | A17 |
| G-8 One named graph per extract, with a manifest | Changed | A14, A25, A26. A new mapping of one extract gives a new graph |
| G-9 Checks before projecting | Changed | A18 keeps the pairing checks. Range checks are not repeated (A19), because SDD's R-S35 now makes them on the finished SDD |
| Loss report | Kept | Report codes. `incomplete:unit` is now `unit-not-written` (A28) |

### Graph Pattern Standard v0.3: patterns and decisions

| Item | Result | Now |
| --- | --- | --- |
| P-0 Absence | Changed | A11. Declared null equivalents are now kept as written (A9), by Aaron's decision that no value is removed |
| P-1 Record and thing | Kept | A1 |
| P-2a Plain value on the record | Changed | A3 keeps it for values about the record. A2 replaces it for values about a thing. This is the decision at the top |
| P-2b Classified value gets a node | Kept | A2, A3, with G-3's and G-4's changes |
| P-3 Reference | Kept | A5 |
| P-4 Containment | Kept | A21. PROJECTION and draft 2 did not cover it |
| P-5 Source graph | Kept | A25 |
| V-1 Parthood | Changed | As G-3 |
| V-2 Which aboutness relation | Changed | As G-4. Its own reopening condition is met |
| V-3 Native literals, no bearer | Kept | A2, A7 |
| V-4 Absence only in the report | Kept | A11 |
| V-5 Record identifier gets no node | Changed | It gets one when the SDD maps it, like any other field |
| V-6 No class, no node | Changed | As P-2a. No generic class is added, as before |
| V-7 Graph status set downstream | Kept | B12 |
| P-10, P-13, P-17, P-18 | Kept as results | They follow from A1 to A5 and need no rule of their own |
| P-15 Designator moves to another thing | Kept as a result | Each extract's graph keeps its own claim (A26) |
| P-11, P-12, P-14, P-16 | Not carried | They describe graphs written by hand, or need units. They stay in v0.3, which the publication profile may still cite |

### Graph Pattern Standard v0.3: extensions and checks

| Item | Result | Now |
| --- | --- | --- |
| X-1 Meaning of a coded value | Not carried | Needs an SDD field. Nothing has asked for it yet |
| X-2 Units | Not carried | Still blocked in CCO 2.2 |
| X-3 Role or act behind a reference | Partly | A6 gives the generic role. A specific role or an act needs an SDD field. PRA-01 and RPM-01 cover what a relation rests on |
| X-4 Time regions | Not carried | Needs an SDD field |
| X-5 Absence in RDF | Dropped | Aaron's ruling: absence is not evidence |
| X-6 Explicit aboutness | Done | SDD format 4 has it. A2 uses it |
| X-7 Several spellings of one name | Not carried | Needs an SDD field |
| PC-1 to PC-6 | Kept | C1 to C4, adjusted to the changes above |
| OC-1 to OC-4 | Kept | C2, C5 |
| DC-1 to DC-5 | Kept | C1, C4, C6, and NSC for unique identifiers |
| W-G1 to W-G6 | Changed | C1 to C10. The fixtures must be NSC and SDD format 4, not Jira and format 2. W-G6 stays with the catalogue |

### PROJECTION v0.2

| Item | Result | Now |
| --- | --- | --- |
| P1, P2 | Kept | A1 |
| P3 Value node | Changed | One property per field replaces the shared `sddp:value`, which could not tell two fields apart. Dates and times are typed |
| P4 Thing node | Changed | A14. One per record node became one per distinct statement within a record and extract, so the same site is not repeated for every row |
| P5, P6 | Kept | A2, A4 |
| R1, R2 | Kept | A5, A6 |
| A reference whose target is not mapped is refused | Changed | Withheld and reported, so one open item does not stop the rest |
| `failOnUnresolvedReference` stops publication | Kept | `PRJ-03`, through the Executor |
| No relation or identity invented, no acts, no narrower type | Kept | A12, A14 |
| A publisher may add statements or choose its own names | Dropped | One standard must give one output (A17) |
| `about: "record"` and `about: null` not covered | Changed | A3 covers the first. The second is reported as `undecided` |
| A delimited source may be read without an Executor | Dropped | Every source comes through the Executor |
| CCO 2.2 terms | Kept | Terms |

## Sources

- Graph Pattern Standard v0.3: [`docs/03-specifications`](../../03-specifications/Graph%20Pattern%20Standardv0.3.md)
- PROJECTION v0.2, and SDD specification v1.0 (rules R-S7, R-S8, R-S26, R-S35 to R-S42): [SemanticDataDictionary](https://github.com/Skreen5hot/SemanticDataDictionary)
- NSC specification v0.4, sections 13.7 and 13.8: [nsc](https://github.com/Skreen5hot/nsc)
- [Executor specification, draft 4](executor-specification-draft-4.md)
- CCO 2.2 merged file, tag commit `0bc7d33`, read 1 January 2027

# Projection standard (draft 2)

> Replaced by [draft 3](projection-standard-draft-3.md) on January 1, 2027. Kept as history. The example files now follow draft 3.

Dec 31, 2026 · Aaron Damiano

This is the one standard for turning source records into graphs. **Part A** writes what a source says as RDF claims. **Part B** builds a property graph from that RDF, as the standard way for developers to use the data. RDF stays the source of truth, and nothing is ever written back from the property graph.

It merges PROJECTION v0.2 and the Graph Pattern Standard v0.3 and would replace both. It is a draft to harden and mature.

## Part A: records to RDF

The Projector follows this part. It reads the Executor’s result, the accepted SDD (`sddVersion` 4) and a run record from the caller, which gives the source, the extract and the reading time. It never decides again what the Executor decided: records, references, or whether a value fits its kind.

### What is written

`R` is a record node, `S` the thing the record is about, `V` a value node and `X` the thing a value is about.

| Rule | For each | Written |
| --- | --- | --- |
| **A1** | Place where a record appears in the extract | `R` with its record class, *is about* `S`, and `S` with its referent class. All places of one record share one `S` |
| **A2** | Value mapped as about a thing | `V` with its class if one was accepted, the value through **the field’s own property**, `V` *in record* `R`, and `V` *designates*, *describes* or *prescribes* `X` |
| **A3** | Value mapped as about the record itself, with no class | The value on `R`, through the field’s own property. With a class, it gets a `V` as in A2, without the last statement |
| **A4** | Thing other than `S` | `X` with its class, and `S` *relation* `X` when the mapping chose a relation |
| **A5** | Resolved reference | `S` *relation* the target’s `S` |
| **A6** | Resolved reference mapped as *has participant* | Also a role node: a *role*, labelled with the field’s name, borne by the target and realized in `S` |

### Values

- **A7.** Integers, decimals, booleans, dates, times and date-times are typed when the Executor accepted them as that kind. Everything else is text.
- **A8.** The value is written as the source wrote it when that is valid for its type. Otherwise the same value is written in a valid form, such as `1000` for `1e3`.
- **A9.** No value is removed. Text that does not fit its declared kind, or that the mapping lists as standing for “no value”, is written as the source wrote it. It gets a value node in its record, through a separate property for that field, named “(as written)”. It has no type, and nothing says what it is about. It is also in the report.
- **A10.** Conflicting values are all written, each on the node for the place that stated it. The contract’s collision policy decides whether the records survive at all.

### What is never written

- **A11.** Nothing for a missing, null, unresolved, rejected or undecided item. Each goes in the report, with the original text if there was any.
- **A12.** No relation nobody chose, no narrower type, no invented act, no `owl:sameAs`, and no value on `S` or `X`.

### Names

- **A13.** Every node is named `<namespace>id/<uuid>`, a version 5 UUID computed from what identifies it. There are no blank nodes, counters or random values.
- **A14.** What goes into each name:

| Node | Computed from |
| --- | --- |
| Thing a record is about | Contract, entity and the record’s identifier. It stays the same in every extract. An entity with `provisional` identity also uses the extract |
| Record | Contract, extract digest, entity and place in the source |
| Value | Its record, field and position |
| Thing behind a field | The extract, the thing the record is about, and the values stated about it. Two places in one extract that say the same share one node |
| Role | Its record, field and position |
| Field property | Contract and field. The as-written property (A9) adds the words “as written” |

- **A15.** Names never show an identifier such as an email address. The hash hides it from view, but does not protect it from someone who can guess it.
- **A16.** Stable names need a stable contract ID. NSC-GEN’s default ID comes from the file, so a source that will be read more than once must be given its own.

### Outputs

| File | Contents |
| --- | --- |
| `graph.nq` | All claims of one extract in one named graph, and the field properties with their names in a vocabulary graph. Sorted canonical N-Quads |
| `trace.json` | For each record, value, role and relation: the mapping behind it and its place in the source, with any limitation recorded on that mapping |
| `report.json` | Everything withheld, with a code, the field and the place. Fields left out on purpose are listed with the reason |
| `manifest.json` | Digest of every input, source system, extract, reading time and version of this standard. Earlier extracts and their graphs are kept, never overwritten |

- **A17.** The same inputs give the same bytes, in a browser and in Node.js.
- **A18.** The Projector stops before writing anything if the SDD was accepted for a different contract, or the Executor’s result came from one.

## Part B: RDF to a property graph

The property graph is a view for developers. It answers “what holds now?” for one date and one set of matching rules. It is made of plain JSON files, so it needs no graph database, and it can be loaded into one.

### What a developer sees

```json
{"id": "…/8153174a…", "labels": ["Sensor"], "properties": {"sensor": "1"}}
{"id": "…/86320017…", "labels": ["Site"], "properties": {"site": "North"}}
{"type": "LOCATED_IN", "from": "…/8153174a…", "to": "…/86320017…", "evidence": ["…"]}
```

There are no namespaces, record nodes or role nodes to learn. Names come from the source’s own fields and from readable names for classes and relations.

### Rules

- **B1. Inputs.** The claims from Part A, the Relational view’s output, its date, and optionally an identity view. Never the source files.
- **B2. Nodes.** One for each thing in the claims, labelled with its class. Records, values and roles are not nodes.
- **B3. Edges.** Only relations the Relational view shows as accepted and current. A claim that is recorded, contested, lapsed or ended gives no edge. An edge keeps its start date and says which participants it omits when it simplifies a larger event.
- **B4. Properties.** A field’s value sits on the thing it is about, under the field’s name. If two fields would share a name on one node, both are prefixed with their entity’s name.
- **B5. Properties are claims.** They mean “a source says so”, because no admission rule covers plain values yet. For each field, the latest value a source stated counts. A newer extract that omits the value changes nothing, and earlier values stay in the evidence file.
- **B6. Conflicts.** When sources or places disagree, the property is left out and its name is listed in `_conflicts`. No winner is picked. All the values are in the evidence file.
- **B7. Matched things.** Things appear as one node only when the entity resolution service matched them. The node lists the nodes it stands for, and the RDF is not changed. This step never matches anything itself, however alike two things look. Without that service’s result, every node stays separate.
- **B8. Numbers.** Exact integers and decimals are written as text, with the type given beside them, so that no JSON reader rounds them.
- **B9. Evidence.** Every edge names the assertions behind it. Every property has an entry in `evidence.json` naming the value node, record and named graph. Part A’s trace then gives the mapping and the place in the source.
- **B10. Rebuilt, never edited.** It is a pure function of its inputs. A correction goes in the source, the mapping or a decision, and the view is built again.
- **B11. Text that is not an accepted value.** The node of the record’s subject lists it in `_asWritten`, by field, so an ordinary property always has a usable value and nothing is hidden.

### What it keeps and leaves out

| Kept | Left out, and where to find it |
| --- | --- |
| Things, their classes and their current relations | Contested, lapsed, ended or unaccepted relations: the Relational view |
| Values on which every place agrees | Conflicting values: the evidence file and the RDF |
| Start dates and evidence links | Information classes such as *Proper Name*, and whether a value names or describes: the RDF |
| Which nodes were matched | Role nodes, record nodes, ontology hierarchy and reasoning: the RDF |

So it is traceable, not lossless. Every item leads back to the RDF, but the RDF cannot be rebuilt from it. `left-out.json` counts what each build omitted.

## Where an original value is kept

Take a cell that says “TBD” in a column declared as a date.

| Place | What it holds |
| --- | --- |
| Executor’s result | The record, with “TBD” in that field, marked as not a valid date, and its row |
| RDF | A value node in the record with the text “TBD”, through the as-written property. No date is claimed |
| Property graph | No date property. “TBD” appears under `_asWritten` |
| Report | The field, the place, the text and the reason |

Two cases differ. A rejected record has no thing to describe, so its values are in the Executor’s result only. An unresolved reference keeps its key in the Executor’s result and in the report.

## Worked example

Eight invented sensor readings went through both parts. The files are in [`projector-example`](projector-example/).

| Result | Count |
| --- | --- |
| RDF statements | 204 |
| Property graph nodes | 11 |
| Property graph edges | 5 |
| Entries in the withheld report | 9 |

- **Fields stay distinct.** A reading’s date and its value have the same class, role and thing, and a query still tells them apart.
- **Exact numbers survive.** `9007199254740993` and `9007199254740992` stay different, so the reading that states both is marked as a conflict.
- **The claims are consistent.** The HermiT reasoner found no contradiction with CCO 2.2 and BFO’s disjointness axioms. A deliberately wrong type was caught. That check came before the as-written text (A9) was added.
- **Output is repeatable** across reruns in Python. Node.js and browsers are not tested.

The scripts cover only this example. They treat every claimed relation as accepted, because the Relational view is not built. B4’s prefix, B5, B7, B8’s types and an edge’s start date and omissions are not exercised.

## Decided by Aaron, 31 December

| Question | Decision |
| --- | --- |
| Which product owns the RDF to property graph step? | **This pipeline.** The semantic-publication profile gives it to that product, and still needs an update. It would read this property graph, and keep the explorer, releases and publishing |
| Do matched things appear as one node? | **Yes, but only through an entity resolution service** (B7) |
| What happens to a value that does not fit its declared kind? | **No value is removed.** It is kept as written, apart from the typed values (A9, B11). The as-written property is this draft’s way of doing that |

## Choices made in the merge

- **A property per field** (A2) comes from the Graph Pattern Standard. PROJECTION used one property for all values, so its graph could not tell some fields apart.
- **A node for each value about a thing** comes from PROJECTION. It reopens a decision the Graph Pattern Standard lists as settled, which put unclassified values on the record. That standard predates SDDs that say what a value is about.
- **One record node per place** comes from PROJECTION. NSC already requires every place to stay traceable.
- ***In record*, not *continuant part of*.** The first says only where a value was read. The second makes a claim about parts that no source made.
- **Shared thing nodes** (A14) are new. PROJECTION made one per place, which would show developers the same site once for every row. Sharing stops at one record in one extract.
- **Names, canonical output, the report and the checks** come from the Graph Pattern Standard.
- **CCO 2.2** replaces 2.0, as already ruled for SDD.

## Limits and open work

- A thing behind a field gets a new name in each extract. Following it over time needs a reference or entity resolution.
- Relations between two things neither of which is the record’s subject cannot be stated, because the SDD has no place for them.
- Units are not covered. The Graph Pattern Standard found no consistent way to state them in CCO 2.0, and 2.2 has not been checked.
- Its catalogue patterns and extensions are not carried over. They wait until something needs them.
- Still needed: an independently written expected graph, more examples, and one with nested JSON.

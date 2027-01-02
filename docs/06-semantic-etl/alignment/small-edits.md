# Small edits to the other specifications

Jan 1, 2027, revised Jan 2, 2027 after [the review](../reviews/01-scope-and-small-edits.md) · Draft for Aaron's review

This is step 4 of the [alignment map](specification-alignment-map.md): what BIBSS, NSC-GEN, SDD, EPS and the delivery plan need so that they agree with the drafts here. Nothing in their repositories has changed. Each edit goes in through that project's own process.

**One of these is a real fault, not wording.** A standard spreadsheet export writes `TRUE` and `FALSE`. Our tools would mark every one of those values as unreadable. See NSC-GEN, edit 1.

## NSC-GEN v0.5.1

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | FR-29 | For a CSV column of kind `boolean`, write the attribute operations `trim`, then `lowercase`. Only for CSV and only for `boolean`. FR-29 forbids attribute operations today, so its text changes too | BIBSS §7.1.3 accepts `TRUE` and `True` as boolean, because Excel and Google Sheets export them. NSC's form accepts only `true` and `false`, and NSC's own answer of 29 December says to lowercase them. NSC-GEN adds only `trim`. I ran it on a small file with `TRUE` and `FALSE`: kind `boolean`, no operation |
| 2 | §4, `contractId` | Keep the default, and add a notice when it is used: "This ID is made from a digest and may change between extracts. Give a stable ID for repeat imports" | NSC §13.9 asks for one ID for every extract. Record names, mapping decisions and history depend on it. Today only the page explains this |
| 3 | `system` | Say that one system keeps one name in all its contracts, and who looks after that name | Two names would look like two sources that agree (PDM-01 §5.8) |

## BIBSS v1.7

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | §7.1.3, Number | Refuse extra leading zeros, as the Integer rule does: `/^-?(?:0\|[1-9][0-9]*)\.[0-9]+$/` | `007.5` is called a number today, and NSC's form refuses it. As a string it is kept and usable, as `007` already is |
| 2 | §2.5, §7.1.2 (note), §20.2 | Add, and limit the note in §7.1.2 that asks the caller to clean first: "In the Semantic ETL pipeline the original file is passed in. Cleaning is declared in the contract (NSC §13.3)" | Cleaning before BIBSS would change the source with no record of it |

A negative zero (`-0`, `-0.0`) also fits BIBSS's rules and not NSC's. It is kept as written and reported. No edit is proposed for it.

## SDD Service v1.0

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | R-S25 | Accept `contractVersion` `1.1`, and `1.2` once the NSC revision is accepted | NSC-GEN writes `1.1` for a reference to another contract. SDD stops with a usage error today. This is the same work as the validator repair in CS-001. It is needed for every 1.1 contract, also one with no outside reference: SDD refuses both of our example contracts today. Saved work has to keep replaying byte for byte on the v3.0.0 engine first. A reference to another contract has to carry the pinned contract and entity, not a key alone |
| 2 | R-S28 | `date`, `datetime` and `time` become `xsd:date`, `xsd:dateTime` and `xsd:time` | SDD was waiting for NSC to state their forms, and NSC §13.8 now does. Test 29 February, offsets of +14:00 and +14:01, and a time with no offset. Also settle `uri`: SDD makes it `xsd:anyURI`, while NSC accepts any text and the projection writes text |
| 3 | ADR-010, ownership | "RML owns the projection into RDF" becomes "the Projector owns the projection into RDF, under the projection standard" | Your decision of 31 December |
| 4 | Ontology pin | Move to the CCO 2.2 release, commit `0bc7d33` | Already ruled in ARCH-003. Not yet done. The review confirmed the tag, the commit and the file's digest. Pin the file's SHA-256 as well as the version |
| 5 | PROJECTION v0.2 | Mark as replaced, once the projection standard is accepted and has passed the cases it names | One standard, as you agreed |

Commits in that repository stay with you as registrar.

## Edge Project contract (EPS) v0.2

EPS already keeps history: committed files are never changed or replaced. Three things are missing, and they need a new contract version because the list of stages is fixed.

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | §3, stages | Add `records` (Executor), `identity` (entity resolution), `decisions` (a person) and `relations` (Relational view). `graph` holds the property graph. `rml` stays for projects that use it | The pipeline's outputs have no folder. Each new stage needs its permitted producers named, as §3 does for the others |
| 2 | §3, R-E6 | Keep two lists. Each graph depends on its own extract, which never changes. A separate list names the graph and manifest pairs in use. Adding extract B leaves A in use. Taking A out of the list is a person's choice and deletes nothing | With one shared list as an input, adding an extract changes that list, and EPS would mark every earlier product as out of date (`INPUT-SUPERSEDED`). Your rule is that earlier evidence still counts |
| 3 | R-P5 | The list in use is what the Relational view reads (PDM-01 §5.8). The time a graph was added is given by the caller and kept apart from the reading time. `createdAt` serves only if a replay keeps it | A file that is kept is not the same as a relationship that is current |

## NSC-VAL v0.4, two sentences

Two consequences in §13.7 say that whether two records, or two names, are one thing "is for the Semantic Data Dictionary". SDD accepts meaning, and only entity resolution decides that two nodes are one thing. Proposed for both: "is for the entity resolution service". The other NSC changes are in the [NSC revision, draft 2](../source-contract/NSC-revision-draft-2.md).

## Semantic publication profile (SPW-PUB) v0.1

§§2 to 4 take RDF and build a second property graph. For this pipeline, they take the finished property graph with its evidence, its left-out counts, its view file and the trace. The checks, the explorer and the release process stay with SPW-PUB. Bare RDF MUST NOT be labelled as made by this pipeline.

## ariadne's index

`docs/00-foundation/spec-index.md` still lists BIBSS 1.3 and SHML 3.2 as current. They are 1.7 and 3.3. The entries change, and the older files stay.

## Delivery plan, 30 October

Only you can amend it (R10), and only between slices. Slice 1 was delivered, and its text, dates and outcome stay as they were. So the earlier proposal to change Slice 1's wording is withdrawn. Proposed text, from the review, to add with its date:

> Effective [ratification date], R8 permits drafting and revising specifications under `docs/06-semantic-etl` solely to reconcile the interfaces identified in the alignment map. Section 6's semantic data line is active only for this specification work. This amendment authorizes no implementation, external repository changes or change to Slice 1's historical commitments. All other rules remain in force.
>
> **Reason.** The specifications disagree on how services exchange and interpret data. Resolving those differences requires coordinated specification work.

## After this

With these, every conflict in the alignment map has a written answer. What remains is your review. The drafts then go into one Change Set, CS-003, with the Validator run, each service's own tests and a separate review.

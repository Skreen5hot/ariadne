# Small edits to the other specifications

Jan 1, 2027 · Draft for Aaron's review

This is step 4 of the [alignment map](specification-alignment-map.md): what BIBSS, NSC-GEN, SDD, EPS and the delivery plan need so that they agree with the drafts here. Nothing in their repositories has changed. Each edit goes in through that project's own process.

**One of these is a real fault, not wording.** A standard spreadsheet export writes `TRUE` and `FALSE`. Our tools would mark every one of those values as unreadable. See NSC-GEN, edit 1.

## NSC-GEN v0.5.1

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | FR-29 | For a CSV column of kind `boolean`, write the attribute operation `lowercase` | BIBSS §7.1.3 accepts `TRUE` and `True` as boolean, because Excel and Google Sheets export them. NSC's form accepts only `true` and `false`, and NSC's own answer of 29 December says to lowercase them. NSC-GEN adds only `trim`. I ran it on a small file with `TRUE` and `FALSE`: kind `boolean`, no operation |
| 2 | §4, `contractId` | Keep the default, and add a notice when it is used: "This ID changes with every file. Give a stable one for a source that is read again" | NSC §13.9 asks for one ID for every extract. Record names, mapping decisions and history depend on it. Today only the page explains this |
| 3 | `system` | Say that one system keeps one name in all its contracts | Two names would look like two sources that agree (PDM-01 §5.8) |

## BIBSS v1.7

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | §7.1.3, Number | Refuse extra leading zeros, as the Integer rule does: `/^-?(?:0\|[1-9][0-9]*)\.[0-9]+$/` | `007.5` is called a number today, and NSC's form refuses it. As a string it is kept and usable, as `007` already is |
| 2 | §2.5, §20.2 | Add: "In the Semantic ETL pipeline the original file is passed in. Cleaning is declared in the contract (NSC §13.3)" | Cleaning before BIBSS would change the source with no record of it |

A negative zero (`-0`, `-0.0`) also fits BIBSS's rules and not NSC's. It is kept as written and reported. No edit is proposed for it.

## SDD Service v1.0

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | R-S25 | Accept `contractVersion` `1.1`, and `1.2` once the NSC revision is accepted | NSC-GEN writes `1.1` for a reference to another contract. SDD stops with a usage error today. This is the same work as the validator repair in CS-001 |
| 2 | R-S28 | `date`, `datetime` and `time` become `xsd:date`, `xsd:dateTime` and `xsd:time` | SDD was waiting for NSC to state their forms, and NSC §13.8 now does |
| 3 | ADR-010, ownership | "RML owns the projection into RDF" becomes "the Projector owns the projection into RDF, under the projection standard" | Your decision of 31 December |
| 4 | Ontology pin | Move to the CCO 2.2 release, commit `0bc7d33` | Already ruled in ARCH-003. Not yet done |
| 5 | PROJECTION v0.2 | Mark as replaced, once the projection standard is accepted | One standard, as you agreed |

Commits in that repository stay with you as registrar.

## Edge Project contract (EPS) v0.2

EPS already keeps history: committed files are never changed or replaced. Three things are missing, and they need a new contract version because the list of stages is fixed.

| # | Where | Edit | Why |
| --- | --- | --- | --- |
| 1 | §3, stages | Add `records` (Executor), `identity` (entity resolution), `decisions` (a person) and `relations` (Relational view). `graph` holds the property graph. `rml` stays for projects that use it | The pipeline's outputs have no folder |
| 2 | §3 or R-P5 | Say that a stage may have several current artifacts, and that **an earlier extract stays current** until a person takes it out | If a new extract simply replaced the old one, EPS would mark every graph made from the old one as out of date (`INPUT-SUPERSEDED`). Your rule is that earlier evidence still counts |
| 3 | R-P5 | Say that the `rdf` stage's current list names the graphs in use | The Relational view needs that list (PDM-01 §5.8). The record's creation time serves as `recordedAt` |

## Delivery plan, 30 October

Only you can amend it (R10). Proposed text, to add with its date:

> **Amendment, January 2027.** (1) R8 does not apply to the Semantic ETL alignment project, whose output is refined specifications under `docs/06-semantic-etl`. Everything else in R8 stands. (2) In Slice 1, "exported as RML, and executed by an existing RML engine" becomes "run through the Executor and the Projector". (3) The semantic data line named in section 6 is active for specification work only.
>
> **Reason.** The specifications disagreed at their joins. Aligning them is now a project of its own.

Slice 1's window ended on 26 November. I did not find a record of its result, so point 2 may need a new date as well.

## After this

With these, every conflict in the alignment map has a written answer. What remains is your review. The drafts then go into one Change Set, CS-003, with the Validator run, each service's own tests and a separate review.

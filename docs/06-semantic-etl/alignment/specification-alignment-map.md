# Semantic ETL specification alignment map

Dec 31, 2026, drafts updated Jan 2, 2027 · Aaron Damiano

The specifications agree on the principles that matter most. Their conflicts are settled by a precedence rule or by a decision Aaron has made. Aaron agreed on 1 January 2027 which specifications are in and out of this pipeline, and settled what absence means.

## Which specification governs each step

Five of the nine steps have an accepted or final specification, or a draft with one clear owner. The other four rest on competing texts, on our own drafts, or on a dictionary format that has since changed.

| Step | Governing specification | Its state | Other texts that speak to it |
| --- | --- | --- | --- |
| 1. Read a file and infer its structure | BIBSS v1.7 | Draft, built | SNP, SAS |
| 2. Write the contract | NSC-GEN v0.5.1 | Final | None |
| 3. Contract meaning, record identity, cleaning | NSC-VAL v0.4 | Ratified | SNP, BIBSS §20 |
| 4. Map to BFO and CCO | SDD Service v1.0 | Accepted | FSR, Binder, R2RML Workbench, SAS |
| 5. Run the contract on data | None. Our [Executor draft 4](../architecture/executor-specification-draft-4.md) is a proposal | Not accepted | Delivery plan (an existing RML engine) |
| 6. Write RDF | Graph Pattern Standard v0.3 | Awaits ratification, written for an older dictionary format | PROJECTION v0.2, our [merged draft 4](../architecture/projection-standard-draft-4.md) |
| 7. Match the same real thing across sources | ERS-RS-CORE v0.2.0 plus Appendix A | Proposed | OERS v2.1.0, Semantic Data Platform v1.1 |
| 8. Decide which relationships show as current | PRA-01, with PDM-01 and RPM-01 below it | PRA-01 frozen, the other two draft | SHML v3.3 |
| 9. Build the property graph from the RDF | None. Part B of our merged draft 4 is a proposal | Not accepted | SPW-PUB v0.1, SHML Compiler v0.3.0 |

The project folder that holds all of this is governed by the Edge Project contract (EPS) v0.2. No document currently governs the pipeline as a whole. SPW-ARCH v0.4.1 is cited as doing so, but neither Aaron nor I could find it.

## Settled: claims, absence and history

Aaron, 1 January 2027: “Keep the claim it is part of the history , even the contradiction only updates resolved claim the history should remain in tack. Think chain of custody”

**How we read it.** This is our wording, and Aaron can correct it:

1. No claim is ever removed or altered.
2. Absence from a newer extract changes nothing, whether the claim is about identity or a relationship.
3. A contradiction changes only the resolved claim. Every claim that led to it stays on record.

This replaces the earlier rule that a relationship missing from a newer complete extract loses its support. One effect follows: a link that a source silently drops stays current until something ends or contradicts it, or its review period lapses.

| Document | Where the ruling applies | State |
| --- | --- | --- |
| Entity resolution draft 0.3.0 | §4.5, §5.7, R-27, R-74, D-21 | Updated |
| PDM-01 draft 3 | §5.2, PDM-R12, PDM-A15 | Updated |
| RPM-01 draft 3 | §3.6, RPM-A14, the Unsupported state | Updated |
| PRA-01 | §4.1 already keeps the assertion history | No change |
| Merged projection standard, draft 4 | Every claim keeps its source, extract and time | Updated. B5 had dropped values that a newer extract omits |
| NSC-VAL | I-4 and I-13 already keep every observation | No change |
| Graph Pattern Standard v0.3 | G-1.2 leaves changed individuals out of a new release. Earlier releases must stay available | To carry into the merged standard |
| EPS v0.2 | Earlier extracts and their claims must be kept | To add |
| SHML v3.3 | C-11 and C-12 already forbid changing or deleting an assertion | No change |
| OERS v2.1.0 | Counts one-sided absence as a contradiction | Replaced by ERS |

What the original specifications say about absence:

- **ERS-RS-CORE v0.2.0, C-11:** “Missing records do not establish absence of an entity, relation or event.” Section 10 allows one exception: “Only a justified explicit scoped completeness declaration can support absence reasoning”.
- **SDD ADR-003:** absence asserts nothing about the world.
- **PRA-01 §4.1:** an edge “does not mean ‘was once true’”. When it is withdrawn, “assertion history and grounding entities are kept”.
- **PDM-01 §5.2:** a continuing relationship is current “until an ending event is recorded, or the reconfirmation period lapses”. A closed world must be declared for each source. It has no rule for a claim that a newer extract omits.
- **RPM-01 §6.1:** an edge can be withdrawn for “loss of operational warrant”, which includes “missing supporting data”, and then no end date is set.

## Conflicts that are already settled

These need edits to the specifications, not answers from Aaron. The last column is what I would put in the Change Sets.

| Point | What the texts say | What settles it | Edit needed |
| --- | --- | --- | --- |
| Where cleaning happens | SNP §4: rules are “unconditional”, and whitespace changes leave “No manifest entry”. BIBSS §2.5: cleaning “is the responsibility of the caller”. NSC §13.3: cleaning is declared in the contract, and I-4 keeps every observation recoverable | NSC governs the contract (SCMP §11.2). Aaron: “No removing values” | BIBSS §2.5 and §20 point to the contract. SNP stays with the visualization tools it was written for |
| One bad value | NSC §13.4 with D38: absence action `error` rejects the whole record. Graph Pattern Standard: “the value is a loss, the record is still projected” | Aaron: one bad value does not reject its record, and values are never removed | NSC’s next version limits `error`. The graph standard keeps the original text of the value |
| Two records with one identifier | Graph Pattern Standard G-1.8: “the extract is refused”. NSC I-9 and I-10: only under `error`, and only those matches | SDD ADR-012: NSC owns source-record identity | Graph standard drops G-1.8’s refusal |
| Who writes RDF | SDD ADR-010: “RML owns the projection into RDF”. Delivery plan: “an existing RML engine”. SDD ADR-012: “the executor/publisher applies them to observations” | ADR-012 is later. Aaron: Executor and Projector are our own general tools | Amend ADR-010, the delivery plan and the graph standard’s RML wording |
| Shape of a value in RDF | Graph Pattern Standard P-2a: a plain value sits on the record under its own property. PROJECTION P3: every value gets a node with one shared property | Aaron: “I agree with the one standard projection”. The graph standard also requires a new version when the dictionary format changes, and it has gone from 2 to 4 | One merged standard replaces both. The node for a value about a thing is our reading, so it needs Aaron’s approval in that Change Set |
| Which entity resolution specification | ERS: “No default production threshold or empirical reliability is asserted”, and a whole group must be checked before it is joined. OERS §4.5: promotes a match at confidence 0.98 or higher, and §4.3 lets the “Highest trust level” win | Aaron: v0.2 with Appendix A | Mark OERS as superseded for this pipeline |
| Picking a winner among sources | OERS §4.3 picks one. NSC I-13: “A consumer MUST NOT select a winner”. SHML §8.6: “MUST NOT choose a value” | NSC and SHML agree, and OERS is replaced | None beyond the row above |
| Who builds the property graph | SPW-PUB: semantic-publication “projects it into a property graph” | Aaron: this pipeline builds it from the RDF | SPW-PUB takes the property graph as input |
| Query engine | SHML Compiler §2.1: SPARQL “fails the Spec Test”. RPM-01 prints SPARQL rules | Aaron: a SPARQL engine is allowed in the relational view. It must still run in a browser or Node.js | None. The two apply to different tools |
| `TRUE` and `FALSE` from a spreadsheet | BIBSS §7.1.3 calls them boolean in any letter case. NSC’s form takes only lower case, and NSC-GEN adds no operation for it | NSC’s answer of 29 December: the contract lowercases them | NSC-GEN writes `lowercase` for a boolean CSV column |
| Machine acceptance of mappings | Semantic Data Platform: “≥ 0.95, Auto-commit”. SDD ADR-004: the LLM proposes and a person accepts | SDD’s own specification governs SDD | Mark the platform document as superseded for this pipeline |
| Shared servers and databases | Semantic Data Platform assumes event services and a triple store | The SCMP Constitution protects edge canonical and standalone services | Same as the row above |
| Contract version | NSC-GEN writes 1.1 when a reference is declared. SDD R-S25 accepts only `1.0` | NSC governs the contract format | SDD accepts 1.1 |
| Dates and times | SDD R-S28 leaves them untyped “until NSC states their lexical forms” | NSC §13.8 now states them | SDD types them |
| Source identity across extracts | NSC-GEN’s default `contractId` comes from the file hash. NSC §13.9: one source “keeps it the same for every extract” | NSC §13.9 | NSC-GEN requires the caller’s identifier for a repeated source |
| Text on an information entity | SHML C-05 uses `is tokenized by`. Graph Pattern Standard V-3 forbids it | The graph standard owns RDF patterns here, once ratified | Merged standard states the exception to SHML |
| CCO release | SDD’s current pin, the Graph Pattern Standard and SHML use 2.0. PDM-01’s evidence uses 2.2, but from commit 662f3a6 and not the tagged release | SDD’s decision ARCH-003 of 29 December 2026: move to the tagged release 2.2 (commit 0bc7d33). The move is ruled but not made | Move SDD first, then the graph standard and SHML. Recheck PDM-01’s examples against the tagged release |

The relationship specifications are compared rule by rule in [a separate alignment](relationship-layer-alignment.md): SHML, PRA-01, PDM-01, RPM-01, ERS and the projection standard. Its ten conflicts are settled, and Aaron has decided the one open question.

## Where the specifications agree

These commitments appear independently in several documents. They are the core to lock in first.

| Commitment | Where it is stated |
| --- | --- |
| A record is not the thing it is about | SDD ADR-001, Graph Pattern Standard P-1, PROJECTION, ERS C-1, OERS §1.1, PRA-01 §3 |
| Equal identifiers do not by themselves make two things one | NSC I-19, SDD ADR-012, Graph Pattern Standard T-4, PROJECTION (“No identity is inferred”), ERS R-02 |
| A match is stated separately and never written as `owl:sameAs` | ERS §1.2, Graph Pattern Standard T-4, SPW-PUB §4.2 on never merging by label |
| Absence asserts nothing | SDD ADR-003, Graph Pattern Standard P-0, ERS C-11 and R-07, PDM-01 §5.2 |
| Disagreeing sources are kept, and no tool picks a winner | NSC I-4 and I-13, SHML §8.6, ERS |
| A withdrawal adds a record and never deletes one | SHML C-11 and C-12, PRA-01 §4.1, ERS P-5, Aaron’s “No removing values” |
| A person accepts what a field means | SDD ADR-004, FSR |
| Same input, same output, in a browser or Node.js, with no server | BIBSS, NSC-GEN, SDD, ERS, SNP, SAS, EPS, SHML Compiler §2 |
| An ending date comes only from evidence of an ending | RPM-01 §6.1, and Aaron’s ruling of no end date |

## Overlaps

Here more than one document covers the same ground without a direct contradiction. Aaron has agreed what is in and out of this pipeline. The finer boundaries in the right column are still proposals.

| Ground covered twice | Documents | Proposed boundary |
| --- | --- | --- |
| Working out what a column means | SDD, SAS, FSR, Binder (Percept Formation Pipeline), R2RML Workbench | SDD is the only route into this pipeline. The others may suggest mappings to it |
| Keeping claims apart from current edges | SHML v3.3, PRA-01 with PDM-01 and RPM-01 | SHML sets the pattern. PRA, PDM and RPM govern when an edge shows. Each should cite the other |
| Turning RDF into something developers use | Part B of our merged draft, SPW-PUB, SHML Compiler v0.3.0 | Part B covers the property graph. The compiler covers compact JSON-LD views and stays outside for now |
| The word “projection” | Graph Pattern Standard and PROJECTION (records to RDF), RPM-01 (RDF to derived relationships), SPW-PUB (RDF to property graph), SHML | Each document qualifies the word. The [relationship layer alignment](relationship-layer-alignment.md) has the glossary |
| Recording what was lost or changed | NSC run report, Graph Pattern Standard loss report, SHML loss model, EPS records | Each step reports its own losses. EPS holds the files and does not redefine them |

## Gaps

No specification answers these. Most can be filled by the owner named here without a question to Aaron.

| Gap | Evidence | Who should fill it |
| --- | --- | --- |
| A document that governs the whole pipeline | SPW-ARCH v0.4.1 is cited but missing | Our architecture draft |
| What NSC’s operations do when a contract runs | NSC-VAL checks contracts, and §13 says its definitions are “held here until it exists” (the NSC specification) | NSC’s next version, as Aaron agreed |
| What to do with a date that cannot be read | NSC §13.8: “is not settled here” | NSC, applying Aaron’s rule that the value is kept |
| Whether an extract needs to be declared complete | Closed by Aaron’s ruling on absence. The PDM and RPM drafts no longer use the declaration | Nobody |
| Earlier extracts must stay available to entity resolution | Aaron’s ruling needs them. PDM-01 draft 3 says so, and EPS does not | EPS |
| Units | NSC states none. Graph Pattern Standard X-2 is “blocked on an upstream defect” | NSC carries the unit, and SDD maps it |
| From an accepted mapping to an exposed relationship | PDM-01 needs a declaration for every predicate, and SDD does not produce one | Closed in PDM-01 draft 3, §5.8: a person still writes the declaration, and without one the claim is kept and no edge shows |
| `is affiliated with` | SDD and the graph standard allow it. PDM-01 §4.3 lists it as defective because it has no negative case | PDM-01 decides whether it can become an edge |
| Folder stages for new outputs | EPS §3 has no stage for contract results, matches or current relationships | EPS |
| Rules in SNP’s code that its text lacks | The code cites an “SNP v1.4 addendum” that I could not find | SNP, outside this pipeline |

## Registering the specifications

Change Set CS-002 registers 13 more specifications and adds the ariadne and edge-project-store repositories. It is **in force: Aaron approved it on January 1, 2027**. It changes no specification and ratifies none.

- **Registered:** BIBSS v1.7, NSC-GEN v0.5.1, NSC’s identity decision, SDD’s decisions, PROJECTION v0.2 (a proposal that governs nothing), Graph Pattern Standard v0.3, ERS-RS-CORE v0.2.0, SHML v3.3, PRA-01, PDM-01, RPM-01, the EPS contract and the document that holds Appendix A.
- **Appendix A cannot be applied as it stands.** It reuses requirement numbers that v0.2.0 gives other meanings. Our entity resolution draft 0.3.0 already renumbers it.
- **Check result:** 71 checks pass, none fails, and 13 are unknown under listed exceptions. Five exceptions are new and record dependencies that are out of date or not reviewed.
- **Separate review:** the first pass failed on seven findings. They were corrected, and the second pass passed.
- **Correction included:** the accepted Manifest holds a wrong inventory digest for SemanticDataDictionary, because it was computed with a build folder present. The commit and all registered files are right, and SDD’s own 14 test commands pass.

## Corrections to what Aaron was told earlier

- Cleaning has three homes, not two: SNP performs it, BIBSS leaves it to the caller and NSC declares it. SDD also lists values that count as empty.
- Entity resolution has three lines of work, not two: ERS v0.2.0, the uploaded draft with Appendix A, and OERS v2.1.0. The Semantic Data Platform adds its own thresholds.
- Our entity resolution draft was wrong on claims dropped from a newer extract. Aaron has now ruled the other way.

## Order of work

1. Merged projection standard. **Draft 3 is written.**
2. NSC revision: operations at run time, unreadable values and units. **Draft 1 is written.**
3. PRA, PDM, RPM, SHML and the entity resolution draft. **Aligned, in drafts.**
4. Smaller edits to BIBSS, NSC-GEN, SDD, EPS and the delivery plan. **Written out in [small edits](small-edits.md)**, for each project to take in.

The absence rule is already corrected in the entity resolution, PDM, RPM, projection, Executor and architecture drafts.

The delivery plan of 30 October needs an amendment, because it freezes new specifications (R8) and only Aaron can amend it (R10). The six decisions on the relational drafts are settled. The drafts enter a Change Set once Aaron has reviewed them.

## Inventory

Status is what each document says about itself. Aaron agreed on 1 January 2027 what is in and out.

### Takes part in the pipeline

| Specification | Governs | Status | Depends on | Standing |
| --- | --- | --- | --- | --- |
| [BIBSS v1.7](https://github.com/Skreen5hot/BIBS/blob/main/BIBSS-V1.7-SPEC.md) | Inferring structure from CSV and JSON | Draft, 2 Dec 2026 | None | Current. Replaces v1.3, which ariadne still lists |
| [NSC-GEN v0.5.1](https://github.com/Skreen5hot/cism2nsc/blob/main/docs/NSC-GEN-V0.5.1-SPEC.md) | Writing a contract from structure | Final, 29 Dec 2026 | BIBSS v1.7, NSC-VAL v0.4 | Current |
| [NSC-VAL v0.4](https://github.com/Skreen5hot/nsc/blob/main/docs/NSC-VAL-V0.4-SPEC.md) | The contract, its meaning, record identity | Ratified, 24 Dec 2026 | None recorded | Current, already registered |
| [NSC identity decision D21](https://github.com/Skreen5hot/nsc/blob/main/docs/NSC-D21-IDENTITY.md) | Reasons for the identity rules | Accepted, 8 Dec 2026 | NSC-VAL | Current |
| [SDD Service v1.0 and Operator v1.0](https://github.com/Skreen5hot/SemanticDataDictionary/tree/main/spec) | Mapping fields to BFO and CCO, accepted by a person | Accepted, 21 Dec 2026 | NSC-VAL (an older copy) | Current, already registered |
| [SDD decisions](https://github.com/Skreen5hot/SemanticDataDictionary/blob/main/project/DECISIONS.md) | Boundaries between NSC, SDD and what runs them | Accepted | NSC | Current. ADR-012 is later than ADR-010 |
| [Graph Pattern Standard v0.3](https://github.com/Skreen5hot/ariadne/blob/main/docs/03-specifications/Graph%20Pattern%20Standardv0.3.md) | RDF patterns | Architectural approval, ratification pending | SDD Service v0.6, PUB-ARCH | Due for a new version under its own rule |
| PROJECTION v0.2, in SemanticDataDictionary | RDF for dictionary format 4 | Proposed, not agreed | SDD v1.0, contract results | To be merged with the row above |
| [ERS-RS-CORE v0.2.0](https://github.com/Skreen5hot/ariadne/blob/main/docs/03-specifications/ERS-RS-CORE_v0.2.0.md) | Whether two nodes are the same thing | Proposed, 6 Dec 2026 | BFO, CCO (release open) | Current, with Appendix A (Aaron) |
| PRA-01 | What a direct relationship means | Frozen, 24 Nov 2026 | None | Current. Governs PDM-01 and RPM-01 |
| PDM-01 | Declaring each relationship | Draft | PRA-01 | Current |
| RPM-01 | Deriving relationships | Draft | PRA-01, PDM-01 | Current |
| [SHML v3.3](https://github.com/Skreen5hot/ariadne/blob/main/docs/03-specifications/SHML-v3_3.md) | Assertion records kept apart from edges | Normative Draft | BFO, CCO 2.0 | Current. Replaces v3.2, which the index still lists |
| [EPS contract v0.2](https://github.com/Skreen5hot/edge-project-store/blob/main/spec/edge-project-contract.md) | The project folder | v0.2, 4 Nov 2026 | None | Current |

### Touches the pipeline but belongs to other work

| Specification | What it is for | Status |
| --- | --- | --- |
| SNP v1.3 | Cleaning data for visualization | Final |
| SAS v2.0 and v2.1 | Column types for visualization | v2.0 Final Review Draft, v2.1 Normative |
| ECVE v4.0 | Visualization | Consumer of SNP and SAS |
| FSR v0.2 | A registry of schema alignments | Draft |
| SHML Compiler v0.3.0 | Compact JSON-LD views of a graph | Revised Draft |
| SPW-PUB v0.1 | Publishing a graph to an explorer | Proposed, not ratified |
| Percept Formation Pipeline and R2RML Workbench | Other ways to map a schema | Paused or separate |

### Superseded for this pipeline

| Specification | Replaced by |
| --- | --- |
| OERS v2.1.0 | ERS-RS-CORE v0.2.0 with Appendix A (Aaron) |
| Semantic Data Platform v1.1 | The SCMP Constitution, SDD and ERS |
| BIBSS v1.3 to v1.6 | BIBSS v1.7 |
| SHML v3.2 | SHML v3.3 |
| SDD v2.0 (January 2026) | SDD Service v1.0 |

### Cited but not found

- SPW-ARCH v0.4.1, the architecture of the semantic pipeline.
- SDD-PUB-ARCH v0.4.4, the publication architecture.

Aaron looked on 1 January 2027 and could not find them either. The citations stay unresolved, and nothing here guesses what the documents said. The Graph Pattern Standard says PUB-ARCH’s Annex A stands until the standard is ratified, so ratifying the merged standard ends that dependence. The method paper behind the graph standard, version 6.0, was not found either.

The other specifications in ariadne, such as the orchestrator, HIRI and the ethics services, belong to the wider FNSR project. I judged them by scope and did not read them in full.

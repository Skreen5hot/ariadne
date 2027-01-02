# Completeness pass: what no specification decides

Jan 2, 2027 · Revised the same day after the [independent review](../reviews/08-completeness.md)

I walked one source through the pipeline, then a second extract of it, then a second source. At each step I asked what goes in, what comes out, and what happens when something is wrong, and looked for the sentence that decides it. This lists every place where I found no such sentence, or two that disagree.

**Result.** There are 28 entries: 17 found here, and 11 that were already on record in some form (13, 15 to 18, 21, and 24 to 28). Some are missing rules. Others are unfinished interfaces, things that wait for another project, or tests. They fall into six pieces of work. The largest is the **Relational view**: its rules are complete, but nothing says what its files look like. One is a contradiction between texts in force (4). One is a duty the architecture states and no text carries out (9). One is a rule that two texts state without saying how far it reaches (14).

**What the review changed.** It kept all 28 entries and the six pieces, and corrected my count: I had claimed 19 new. It added seven findings (C1 to C7) and asked for the worked case first. That case [now exists](../worked-example/). Every point is answered in the [response](../reviews-response/COMPLETENESS.md).

**State.** This is a working document. It governs nothing and changes no specification. It was read against the [Manifest in force](../scmp/config/manifest.jsonld), `b8bbaf5c36ea`, with each service repository at the commit pinned there.

| Mark | Meaning |
| --- | --- |
| **First run** | One source cannot be taken from file to property graph on paper until this is decided |
| **Repeat** | Needed once the same source is read again |
| **Second source** | Needed once two sources are combined |
| **Later** | Needed for particular data, real use or publication |

## The six pieces of work

| Order | Work | Gaps | Form |
| --- | --- | --- | --- |
| 1 | Relational view specification | 1 to 8 | New text beside PDM-01 and RPM-01. The service itself is already in the architecture |
| 2 | Plain values and types | 9 to 11 | Amendments to PDM-01 and the projection standard. Best written with 1, because both read the same decisions |
| 3 | Intake and repeat extracts | 12 to 16 | One short new text, and the Executor's result layout |
| 4 | Dictionary revision | 17 to 21 | A proposal to the SDD project, as the NSC revision is to nsc |
| 5 | Entity resolution, finished | 22 to 25 | The next draft of ERS-RS-CORE |
| 6 | Boundary matters | 26, 27 | The rules for erasure, one waiting edit |
| First, and alongside all others | [Worked example](../worked-example/) | 28 | Source files and expected answers, which each piece has to meet |

Drafts exist for pieces [1](../relational-view/relational-view-specification-draft-1.md), [2](../values-and-types/plain-values-and-types-draft-1.md), [3](../intake/intake-and-repeat-extracts-draft-1.md) and [4](../dictionary/SDD-revision-draft-1.md).

## 1. Relational view

PRA-01, PDM-01 and RPM-01 say what is true of a relationship. The Executor and the Projector each have a text that also says what a program reads, writes and refuses. The Relational view has none.

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 1 | The names, layout and exact bytes of its input and output files, and its refusal and report codes | The architecture lists the contents in prose. The projection standard (B1) takes "the Relational view's output", which no text defines | Two correct programs could not exchange files, and the property graph has no fixed input | First run |
| 2 | The form of a declaration file, how a person's acceptance of it is recorded, and where it names source fields | PDM-01 calls its own vocabulary illustrative. Its table of fields has no place for the start, end and observation fields of PDM-A25 and PDM-A30, or for the participant positions of RPM-R5 | No declaration can be written that every program reads alike. Without a declaration there is no edge | First run |
| 3 | What a rule's query runs over | The projection puts every statement in a named graph and leaves the default graph empty (A25, C1). The rules in RPM-01 name no graph. The reference evaluator merges the sources and applies matches in code, which no text describes | Run as printed on the projected file, under SPARQL's usual reading, a rule finds nothing | First run |
| 4 | **Contradiction.** How a rule tells two positions apart, such as buyer and seller | The architecture: "Rules use the SDD mapping named in the trace, never the label". RPM-A21: the role is "found by its field name", using `rdfs:label` | The trace is not RDF, so the rules cannot read it. The architecture ranks higher, which leaves RPM-A21 without a permitted way | First run |
| 5 | The identifier of a derived assertion, and which namespace is used when two graphs have different ones | PDM-01 §5.8 gives a formula for asserted relations only. The property graph must name every assertion behind an edge (B9) | An edge that rests on a rule has no identifier to cite | First run |
| 6 | The file for decisions and for what a person states directly: its form, what the source is called, and who may write it | PDM-01 §5.9 lists a decision's fields. "Authorized person" is never defined. The architecture accepts "claims a person enters directly" and no text describes them. RPM-01 treats local data as accepted | Anyone able to edit the file could retract a claim or create an accepted one | First run |
| 7 | Where entailed things and hypotheses are written, how they are named, and whether developers see them | RPM-01 §4.1 requires them. They are in no output list, and the naming rules (A13, A14) do not cover them | They would be dropped, or named differently by each program | Later |
| 8 | What counts as evidence that a thing still exists | PDM-01 §5.2 has a policy that depends on it. The evaluator reads a property, `existenceEvidencedAt`, that no specification mentions | A relation declared with that policy can never be current | Later |

## 2. Plain values and types

Only relationships have rules for being believed, being current and being corrected. PDM-01 §5.7 and §5.8 say so openly for types and values. These are the consequences.

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 9 | **A duty nobody carries out.** What happens to a value or type that someone withdraws | The architecture says the property graph uses the decisions. Its input list and B1 do not include them. ERS §4.5 lets a retraction name one value | A wrong email stops counting for matching, and developers still see it as the current one | First run |
| 10 | Which values a past date shows, and whether a value ever grows old | B5 shows the latest reading, whatever date was asked about. Only the cut-off limits it | Asked about 1 February with no cut-off, the relations are February's and the values can be June's. A value nobody has repeated for ten years looks current | Repeat |
| 11 | What to do when a record itself says that a relation no longer holds, such as `status: left` with no date | The projection writes a relation for every resolved reference (A5), and a mapping has no place for a condition. PDM-01 §5.2: an undated ending has no effect | The department of someone marked as having left is written as a claim and shown as current | First run, for a source with such a field |

## 3. Intake and repeat extracts

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 12 | The form of the run record, what "read" means, and which source name wins | No text says whether the reading time is when the export was taken or when the file was opened. The system's name is in the contract and again in the run record, and nothing compares them. NSC-GEN writes `unknown` when nobody gives one | A March export opened in June looks three months fresher than it is. That time sets the cut-off, the lapse of claims and which value is latest | First run |
| 13 | How a contract is made for a new extract, and what must stop it | Partly on record (AR-01). The architecture gives the steps and says the tool is missing. SDD's item hash leaves out the evidence and the file's digest (R-S31), so a contract with only its digest changed carries every acceptance | A column that was renamed gives no values and no error, only a warning about a column nobody reads. The old values stay on show as the latest ones | Repeat |
| 14 | **How far a rule reaches.** Whether results made years apart may be combined | Results from different Unicode versions, or from different versions of NSC, are "never mixed" (Executor E23, architecture rule 1, NSC revision N10). Every earlier claim is kept and used with the new ones. The projection's manifest does not state either version | After a browser update, strict reading bars all earlier extracts from the view. Loose reading ignores the rule without anyone knowing | Repeat |
| 15 | The layout of the Executor's result | On record: "still to be written" | The Projector has no fixed input | First run |
| 16 | The Executor's test cases for unreadable values, missing-value actions, policies, units and supplied values | On record. The 23 cases are written in words and have no files | An Executor could not be accepted | First run |

## 4. Dictionary revision

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 17 | How SDD reads the 1.1 members of a contract | On record as "accept 1.1". Not worked out: what slot a reference to another contract gives, and which new members count as a change | SDD refuses both of our example contracts today | First run |
| 18 | How to save a dictionary for a new extract when nothing changed | On record as SDD OS-11. Accepting requires at least one checked reply from a model (SDD C-S6), and there is nothing to ask about | The commonest case, the same source next month, can be saved only by asking again about something already settled | Repeat |
| 19 | Where a person records that a mapping is only approximate, or why a field was left out | Architecture rule 9 says the note travels with every claim, and the trace has a place for it. The dictionary format has no such field | The rule cannot be met, and approximate claims look exact | First run |
| 20 | What to do when the key itself is text that means "no value" | The Executor identifies the record before the dictionary is read. A29 says such text never becomes a name, but the thing is named from that identifier (A14). I ran the projection example with sensor code `1` declared as "no value": both rows still gave one shared sensor | Everyone with badge "N/A" becomes one person, or all of them are rejected if the contract refuses collisions | First run |
| 21 | Units | On record. NSC's revision can carry the text. SDD has nowhere to map it, and CCO 2.2 has no consistent way to write it on a value | Every measurement is reported as incomplete | Later |

The projection standard also names four things the dictionary cannot express: relations between two things when neither is the record's own, classes taken from values, acts behind references, and time regions. Those are stated limits, so I do not count them as gaps. "This person held this job from May to July" needs the last two.

## 5. Entity resolution

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 22 | The form of a policy, and of the declaration that a source field holds a given kind of identifier, and who accepts them | ERS §6.4 and Appendix A list what a declaration says. Nothing ties a contract's field to one | ERS cannot know that two columns both hold badge numbers, so nothing matches on a key | Second source |
| 23 | Which matches count when a cut-off is given | PDM-A28 limits readings and decisions. ERS's view states no cut-off, and the evaluator applies the same matches whatever the cut-off | "What could I have known on 1 February" can use a match first made in March | Second source |
| 24 | Exact bytes, schema and permanent namespace | On record (OI-6, D-8) | The view's digest cannot be reproduced, and other services pair by it | Second source |
| 25 | The rest of its 14 open items and its proposed requirements | On record. By my reading, only OI-1, 6, 11, 12, 13 and 14 affect matching on keys with today's claims. OI-4 is needed for real data. The others concern evidence no source gives yet | They can be split into "settle now" and "leave open, and switched off" | Second source |

## 6. Boundary matters

| # | Not decided | Evidence | What follows | Needed |
| --- | --- | --- | --- | --- |
| 26 | What happens when a person's data must be erased, and who may see what | ERS leaves it open (OI-4), and no other text here mentions it. ariadne's tension log has the same conflict open as T-016, for the moral history of a synthetic person | See the decision below | Later, before real personal data |
| 27 | How the finished property graph reaches publication | On record. The edit is written and waits. Two documents it depends on are missing | The publication profile still builds its own graph | Later |
| 28 | One case carried through every step | On record as untested. Now [written](../worked-example/), with stand-ins where a service is missing. Before:  No files exist for the relational, matching or repeat-extract steps starting from a source | Gaps between two texts show up only when one's output is given to the next. It would test the first five pieces | First, before the formats are fixed |

### Decided by Aaron: erasure

**A person's data may be erased where that is required.** Aaron chose this on 2 January 2027, as an exception to the ruling that no value is removed. The content goes, only the least the law allows stays as a trace, and the gap is marked. Everywhere else the ruling stands. The rules for it are still to be written, and no real personal data enters before they are. These were the options.

You ruled that no value is removed and that history stays whole. A law or a promise may require that a person's data be erased. Nothing says which gives way.

| | What you get | What it costs |
| --- | --- | --- |
| **Erase the content, keep as little as is allowed (chosen)** | The values and keys go. Who removed them, when, why, and what kind of thing was there stay, as far as that identifies nobody. Everything built from them is made again | It is an exception to your ruling. An earlier answer can no longer be fully reproduced, and the gap shows. A plain digest of a short value can be guessed, so digests and names made from it have to go too |
| **Never erase** | The chain of custody is complete, and every past answer can be reproduced | The pipeline cannot be used where erasure can be required. Each deployment would have to keep such data out from the start |

Nothing above waits for this. It matters beyond the pipeline: the same answer shapes what a synthetic moral person may forget, and whether it knows that it did.

## Looked at and already decided

These looked like gaps, and a text in force answers them.

| Question | Answered by |
| --- | --- |
| Files that are not JSON or delimited text, other encodings, broken quoting, repeated JSON members | NSC §12 and the Executor's refusals |
| A record with no key | NSC I-21, I-24 |
| The same bytes read twice, or one extract mapped twice | Architecture, "Each new extract"; projection B12 |
| A claim missing from a newer extract | PDM-A15, ERS-R-74 |
| A stated start or end date, and places that disagree about it | PDM-A25, PDM-A30 |
| Two sources that share an origin | PDM-A29 |
| A pair nobody compared | ERS §4.6 |
| Two fields with the same name in the property graph | Projection B4. *Wrong: B4 leaves two cases open (the review's C3). See [Plain values](../values-and-types/plain-values-and-types-draft-1.md)* |
| Several faults at once | Executor E28, projection A18. The Executor's own example for EX23 is wrong (C7) |
| A reference to a contract that has since changed | NSC I-22 for the Executor. The Projector's part was open (C1, C2), and is now in [Intake](../intake/intake-and-repeat-extracts-draft-1.md) |

Four more subjects have an answer that waits for the nsc repository: unreadable values, the cleaning operations, missing-value actions and supplied values. They are not gaps, but until nsc adopts the revision an Executor must stop on them.

## Worth knowing

SDD's planned move to CCO 2.2 changes its term list, and its own rule then reopens **every** accepted mapping (R-S17). That is decided, not missing. It is cheaper to move before many dictionaries are accepted.

## How this was checked

- Read in full or nearly so: the architecture, the Executor specification, the NSC revision, the projection standard, PRA-01, PDM-01, RPM-01 and the SHML adaptations.
- Read in the parts that meet the pipeline: ERS, NSC-VAL, NSC-GEN, SDD, EPS and the publication profile. BIBSS was only searched. A gap inside one service would not show here.
- Each candidate was searched for in the other texts before it was listed. The wording of gaps 4, 9 and 14 was compared side by side.
- Gap 20 was run on a copy of the projection example. Gaps 18 and 23 were confirmed in the code of SDD and of the reference evaluator. The others rest on reading.
- I also worked on this project's specifications, so this is not an independent check. The review of the same day is one.

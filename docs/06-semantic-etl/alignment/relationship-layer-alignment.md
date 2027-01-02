# Relationship layer: how the specifications fit

Jan 1, 2027 · Draft for Aaron's review

*This comparison was written on 1 January 2027 against the drafts it names. Later drafts keep its results, except where the [dispositions of the review](../reviews-response/DISPOSITIONS.md) say otherwise.*

This compares five sets of rules: SHML v3.3, PRA-01 with PDM-01 and RPM-01 (draft 2), the entity resolution draft (ERS 0.3.0-draft.1), and the projection standard (draft 3). Together they cover what happens after the RDF claims are written: which things are the same, which relationships hold now, and what a developer sees.

**Result.** They fit. The principles agree. Ten detailed points did not, and all ten are settled from your specifications or rulings. The changes are made in our drafts. SHML is yours, so its changes are [a proposal](../relational/SHML-proposed-changes.md). The one question they left open is decided, at the end.

## One chain of records

| SHML layer | In this pipeline | Governed by |
| --- | --- | --- |
| Middle Layer: who said what, when | The claims graphs with their traces and manifests, the assertions made from them, and the decisions | Projection standard Part A; PDM-01 §5.8 and §5.9 |
| Explicit comparison across scopes | The identity view, and the evaluation for one date | ERS §4.6; PDM-01 §5.4 to §5.6 |
| Logic Layer: what is relied on | The current edges | PRA-01, PDM-01, RPM-01 |
| Developer view | The property graph | Projection standard Part B |

SHML identifies a belief scope by agent, framework and time window. One claims graph has the same three: the source system, the accepted mapping, and the reading. So SHML's rule that nothing crosses scopes silently (C-14) holds here: two graphs meet only in entity resolution or in the evaluation, and both are named steps with their own output. This is a correspondence. SHML has not yet fixed what a belief scope is.

**Order of work.** Entity resolution reads claims and retractions, never edges. The relational evaluation reads claims, decisions and the identity view. The property graph reads all of these. Nothing flows back, so no conclusion can become its own evidence.

## Where they already agreed

| Commitment | Stated in |
| --- | --- |
| A claim is never changed or removed. A correction is a new record | SHML C-11, C-12; PDM-R9, PDM-R12; ERS R-27; projection A26 |
| No tool picks a winner | SHML C-18; PDM-01 §5.1 (Contested); ERS §5.7 (CONTESTED); projection B6 |
| An edge is a result, and is made again when its grounds change | SHML C-01; RPM-R8; projection B10 |
| A derived item names its rule and its sources | SHML C-15; RPM-R1; projection B9 |
| A match is a separate statement, never `owl:sameAs` | ERS R-02; PDM-R13; projection A12 |
| A pair nobody compared is not a pair that differs | ERS §4.6; PDM-R13; projection B7 |
| No CCO value property on an information entity | SHML C-04; projection C1 |

## What conflicted, and how it is settled

| # | Point | What the texts said | Settled by | Change |
| --- | --- | --- | --- | --- |
| 1 | How a claim becomes an assertion | PDM needs a source, extract and reading time. The projection writes RDF. Neither said how one becomes the other | Each already has the data | PDM-A23, PDM-R15. No declaration, no edge |
| 2 | Status on a claim | PDM wrote status on the assertion and changed it. SHML: an assertion is never changed | SHML C-11, and your chain of custody | Claims, decisions and results are three records (PDM-A26) |
| 3 | The same description, read again | The projection names a described thing anew in each extract, and absence ends nothing. So each new extract added another "site named North" and another edge | Your ruling keeps every claim. It does not ask for the same claim to show twice | The latest reading supplies the edge. All claims stay, and nothing is matched (PDM-A24, B2) |
| 4 | Start and end dates | The relational rules need them. The projection writes a date as a value and connects it to no relation | RPM-01 already lets a declaration bind a source's fields | The declaration names the field (PDM-A25). Otherwise the start is unknown |
| 5 | Finding the buyer in an act | RPM looked for a buyer's role class and for *realizes*. The projection writes a plain role with the field's name, and no inverse | Projection A12: nothing nobody mapped | The rule reads the field name (RPM-A21) |
| 6 | Conflicting values in the property graph | SHML: `null`, with the candidates listed. Our draft left the property out and listed only its name | SHML C-18 | B6 follows SHML |
| 7 | What a view was built from | SHML requires an envelope. Our property graph had none | SHML C-17 | `view.json` (B14) |
| 8 | Text not accepted as a value, such as "TBD" | The projection keeps it in the RDF. ERS did not say to ignore it, so two people could match on "TBD" | You: "TBD" is never an accepted type | ERS-R-76 |
| 9 | Literals on information entities | SHML C-05 requires `is tokenized by`. The Graph Pattern Standard forbids it, and ERS needs the field | Graph Pattern Standard V-3 | SHML proposal 1 |
| 10 | Roles | SHML shares one role among all its bearers. The projection writes one for each reference | SHML §6.4 itself: sharing is wrong where each bearing matters, and RPM-01 reasons about each | SHML proposal 8 |

Smaller repairs: the property graph and the relational view now choose the same identifier for joined things. A retraction is recorded once and read by both services. A source system keeps one name, because two names would look like two sources agreeing. The projection example's trace lacked the relations to described things, and now has them.

## Words used in more than one sense

| Word | Meanings | How to write it |
| --- | --- | --- |
| Projection | Records to RDF claims; a rule that derives a relation (RPM-01); a flat view (SHML); negative grounds carried between clusters (ERS) | *Claims projection*, *projection rule*, *developer view*, *carried ground*. Alone, it means the first |
| Accepted | A mapping a person accepted (SDD); a value valid for its type (NSC); a claim that meets a policy (PDM-01, written *Accepted*); a cluster that passed its checks (ERS) | Name the thing: accepted mapping, accepted value, Accepted claim, accepted cluster |
| Claim and assertion | The statement in the RDF; the record made from it | *Claim* for the first, *assertion* for the second |
| Contested | A relationship with conflicting evidence (PDM-01); an identity pair with conflicting grounds (ERS, `CONTESTED`) | Say which |
| Rejected and retracted | The claim fails one policy; the claim was wrong | Never one for the other (PDM-01 §5.9) |
| Source | The system that speaks, never the file or the extract | *Source* and *extract* |

## What was checked

| Check | Result |
| --- | --- |
| The claims of the projection example, handed to the relational evaluator | 9 of 9 pass. Five relations give five assertions and the same five edges as the property graph example. A second extract with the same rows gives ten assertions and still five edges. Without PDM-A24 it gives eight |
| Relational fixtures, three of them new | 90 of 90 pass. Your original 45 also pass, with your file unmodified |
| Printed rules against executed rules | They agree |
| CCO terms used by SHML or the relational drafts, in releases 2.0 and 2.2 | All 15 exist in both with the same label and kind |

All data are invented, and Claude wrote both the rules and the checks. Matched things, retraction records, `view.json` for several sources and ERS-R-76 are specified but not exercised by a fixture.

## Consequences to know about

- **Most relations will have no start date at first.** Until someone names the field that holds it, a relation counts from the day it was read.
- **A thing with no usable identifier appears once for every extract** in the property graph, marked `_provisional`. NSC says such identifiers are never equal, so nothing may join them. A source read regularly should have a real identifier.
- **A relation nobody declared shows no edge.** The claim is kept and reported.

## Decided: an old claim can confirm a new one

Aaron, January 1, 2027, asked whether an old claim that no longer counts can still confirm a new one: "Yes, unless something contradicts it".

A 2019 meeting note says Alice is on the Atlas team, and a 2026 chat export says the same. Neither source is trusted alone. She is shown as a member now. The old note stops confirming when it is rejected, when she is recorded as leaving, or when its own source later gives another answer where only one is possible. Two old claims that agree still show nothing, because a relationship shown as current needs one claim that is current (PDM-01 §5.4).

One clarifying paragraph in PRA-01, which you froze, still needs your approval. It will come with the next Change Set.

# Semantic ETL: pipeline architecture (draft 2)

Jan 2, 2027 · Aaron Damiano

The pipeline needs three new services: an **Executor**, a **Projector** and a **Relational view**. Your existing projects cover everything before them, and entity resolution is already drafted. The Executor has a draft specification, informed by trial code that is not a deliverable. Developers use the results as a property graph, which is built from the RDF.

This file is in force once the accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest. Until then it is a draft. It describes services that are not built yet, and it gives no permission to build them. It replaces the [first draft](pipeline-architecture-draft.md) and answers the [review of January 2027](../reviews/06-architecture.md).

## The pipeline at a glance

```mermaid
flowchart TB
  X["Source extract<br/>original bytes, and when they were read"] --> B["BIBSS<br/>observes the shape of CSV or JSON"]
  B --> N["NSC-GEN, Validator<br/>write and check the source contract"]
  N --> S["SDD<br/>a person accepts what each field means"]
  X --> E["Executor (new)<br/>applies the contract: records, references, rejections"]
  N --> E
  X --> N
  E --> P["Projector (new)<br/>applies the mapping: what the source says, as RDF with a trace"]
  S --> P
  P --> R["Relational view (new)<br/>admits or refuses claims; gives the edges that hold now"]
  D["Declarations (drafted)<br/>when a relation holds, who is believed (a file)"] --> R
  DEC["Decisions (a file)<br/>what was retracted, rejected or adjudicated, by whom and when"] --> R
  DEC --> I
  P --> I["Entity resolution (drafted)<br/>which nodes are the same thing, under a stated policy"]
  I --> R
  P --> G
  I --> G
  R --> G["Property graph (drafted)<br/>plain nodes and edges for developers, built from the RDF"]
```

The meaning of a source is settled once: the top row, BIBSS to SDD, and the declarations. Each new extract then needs a contract that names its bytes, and the rest of the pipeline runs on it ([below](#each-new-extract)). Services marked neither new nor drafted exist.

Each arrow is a file. Any service can be run alone by giving it the files it needs, whoever made them. Entity resolution is optional: with one source, the Relational view runs without it. It is the only service that may say two things are the same, so without it every thing stays separate, in the property graph too.

## Each new extract

"Once per source" does not mean once per file. A contract names the SHA-256 of the files it reads, and an accepted dictionary (SDD) names the contract it was accepted for. Both checks are right: without them, one file's mapping could be applied to another. So a new file always means a new contract.

1. **What stays the same.** The contract ID and the name of the source system. Record names, field names and the count of independent sources depend on them.
2. **What is new each time.** The contract with the new file's digest, and so its computed digest (NSC §6.5). Files are never edited in place.
3. **What a person accepted carries over only where nothing it rests on changed.** SDD already has the rule for this (R-S17 and its rerun): it compares the new contract with the old, carries the mappings whose field is unchanged, and opens the others again. Until those are answered, they give no claims.
4. **The accepted dictionary is then saved for the new contract,** with a pointer to the one it came from.
5. **References to another contract are pinned again** by the same steps.
6. **Reading identical bytes again** needs no new contract. It gives the same graph and one more manifest, with a later reading time.
7. **A corrected mapping** gives a new graph for the same extract. It is our change, so it never counts as another source or as the source changing its mind.

No server or registry is needed: each step is a file made from files. What is missing is a tool that does step 2 from an accepted contract, and SDD's support for contract version 1.1. Today, SDD refuses both of our example contracts.

## Four layers that stay apart

The same triple can mean “a source said this” or “this holds now”. Your drafts and the projection design use both meanings, so the architecture keeps each in its own file and never loads them together as one graph.

| Layer | What a statement in it means | Made by |
| --- | --- | --- |
| Records | The source contains this value, at this place | Executor |
| Claims | The source, read through the accepted mapping, says this about the world | Projector |
| Identity | Under this policy, these two nodes are the same thing | Entity resolution |
| Operational edges | At least one accepted claim supports this relation, and it is current | Relational view |

This is what “realist” commits the pipeline to: a record is not the thing it is about, a source’s claim is not a fact, and a missing value says nothing. It also serves the synthetic moral person: an agent using the graph can tell what it knows, on whose word, and what remains unknown.

## The new services

All three are general, open source tools. Each runs alone, and they may also be bundled together for convenience. The services before them keep their current specifications.

### Executor

- **Takes in:** the original file, its NSC, and for a reference to another contract, that contract and its result.
- **Puts out:** records with every observation, resolved and unresolved references, rejections with reasons, the counts NSC requires, and which fields had refused records or unresolved references. Every value keeps its location in the source.
- **Rules:** NSC specification, section 13, and the [Executor specification, draft 4](executor-specification-draft-4.md). It has no code specific to a source.
- **Leaves to others:** meaning. It never reads the SDD.

### Projector

- **Takes in:** the Executor’s result, the NSC, the accepted SDD, a run record from the caller giving the source system and the time it was read, and for a reference to another contract, that contract's SDD and result.
- **Puts out:** an RDF graph, a report of what was withheld, a manifest with its layer, the source system, the reading time and the digest of every input, and a trace. The trace links each relation to the SDD mapping and source location it came from.
- **Rules:** Part A of the projection standard. It re-derives nothing the Executor decided.
- **Leaves to others:** whether a claim is believed, and whether two nodes are one thing.

**History is never removed.** Every extract, record and claim is kept, as in a chain of custody. A newer extract that leaves out a claim changes nothing. A contradiction changes only the resolved claim, and the history stays intact. So no service needs to be told whether an extract is complete, and claims from earlier extracts stay available to the Relational view and entity resolution.

### Relational view

- **Takes in:** claims, traces and manifests from one or more sources, predicate declarations with their rules, the decisions on record, the list of graphs in use, and the date to evaluate. Optionally, a cut-off for what was known, an identity view for one policy, and claims a person enters directly. It never needs its previous output.
- **Puts out:** an assertion record for every claim with its status, the operational edges, and a report of what was refused, contested or lapsed and why.
- **Rules:** PRA-01, PDM-01 and RPM-01.
- **Leaves to others:** writing declarations. They are files a person accepts, as with an SDD.

### Property graph

This is the standard way for developers to use the data: plain nodes, edges and properties, with no RDF to learn. It is a small writer that ships with the Relational view and can also be run alone, because it makes no decisions of its own and would add little as a separate service.

- **Takes in:** the claims with their traces, reports and manifests, the Relational view’s output, a list of labels, the time to record, and the identity view if the Relational view used one. It must be the same one.
- **Puts out:** JSON files of nodes and edges, the evidence behind each, and a count of what was left out. No graph database is needed.
- **Rules:** Part B of the projection standard. An edge means one thing only: an accepted relation that holds on the stated date.
- **Leaves to others:** changes. Nothing is written back, and the RDF stays the source of truth.

### Entity resolution

It reads claims, a policy and the decisions on record, and never the Relational view, so its evidence cannot come from its own conclusions. It writes no `owl:sameAs` and merges no nodes. The Relational view applies its result.

### Not added

There is no orchestrator, database or declaration registry. A caller passes files from one service to the next.

### One set of inputs for one answer

The Relational view and the property graph are two readings of one situation, so they use the same five things: the date asked about, the cut-off if any, the graphs in use, the decisions and the identity view. Each output names them by digest. An output made from another set is out of date and is not combined with the rest. Three times are kept apart everywhere: when the source was read, when a claim was added, and when the relation itself began or ended.

## One value through every service

The data is invented. A Jira export read on 15 December 2026 says issue PROJ-7 is assigned to account a-91.

| Step | Result |
| --- | --- |
| Contract | `assignee` refers to the user record whose `accountId` matches |
| SDD, accepted by a person | The issue record is about a planned act. The user record is about an agent. `assignee` means the act *has participant* the agent |
| Executor | Records PROJ-7 and a-91, and one resolved reference, with its location in the file |
| Projector | Claim: *work 7 has participant agent 91*, plus a role node for the assignee. The trace names the `assignee` mapping |
| Relational view | A declaration says *is assigned to* is derived from the `assignee` mapping, that Jira is accepted for it, and that a claim lapses after 90 days. Edge on 31 December: *agent 91 is assigned to work 7* |
| Entity resolution, when an HR file is added | Under a named policy, agent 91 and HR’s agent 104233 are the same. Both nodes stay, and claims from either source can now support one edge |

If nobody reads Jira again, the edge is withdrawn after 90 days. The claim stays on record with no end date, because nothing shows that the assignment ended.

## Rules every service meets

1. **Edge Canonical core,** as the project's Constitution defines it. This architecture adds one requirement: the same inputs give the same bytes in a browser and in Node.js. The one exception is letter case for characters that only the newer of two Unicode versions knows. A result names its Unicode version, and results from different versions are never mixed.
2. **Pure function of its files.** The caller supplies the time. Results never depend on the order of the input.
3. **Original bytes.** Cleaning is declared in the contract, never done beforehand.
4. **Exact numbers.** Large integers and decimals are kept as written, so the Executor cannot rely on `JSON.parse`.
5. **Pinned inputs.** Every output lists the SHA-256 of each input.
6. **Refuse with a reason.** Anything outside a service’s supported scope is reported with a stable code, never guessed.
7. **No language model in a core.** A model may propose; a person accepts.
8. Never coerce. A value outside its declared form is kept as written, marked and reported. A looser reading must be declared in the contract.
9. Carry known limits. When a person accepts a mapping as only approximate, that note travels with every claim made from it. Fields left out on purpose are listed with the reason.
10. Add versions, never replace. A new version is released beside the old one, so earlier results can always be reproduced. An acceptance does not carry over to a mapping that has changed.
11. Independent expected results. A service is not closed on expected results written only by whoever built it.

RPM-01 writes its rules in SPARQL, which browsers do not run natively. I ran its ownership rule and that rule’s two checks on the Oxigraph engine in Node.js and in Chrome, with the same answers. The engine adds about 1.5 MB compressed, to the Relational view only. That avoids inventing a rule language.

## What the review of the drafts found

PRA-01, PDM-01 and RPM-01 fit the pipeline and can govern the Relational view. The table shows what the review found in the first drafts, where all 45 fixtures passed but cases beyond them failed. Draft 2 of the three documents answered all five findings. Draft 3 answers seven more cases from the review of January 2027, and its 99 fixtures pass.

### Gaps in the relational drafts

| Finding | What I saw | Fix |
| --- | --- | --- |
| **Two sources cannot agree until their nodes are matched.** PDM-01 does not say so | One membership reported by two sources under different IDs stayed Recorded, with no edge. One manager with two IDs was marked Contested | PDM-01: corroboration and cardinality are judged through a named identity view |
| **A new extract does not replace the old one** | Alice, in March’s HR file but not in September’s, is still a current member, because HR is closed-world and its claims never lapse | None, by Aaron’s decision of 1 January. Absence from a later extract is not evidence, so the claim stays as it was. PDM-01 now says so |
| **Buying something back can lose ownership** | Buy, sell, buy again: ownership disappeared in 4 of 6 runs on the same data, depending on processing order | Evaluator: one derived assertion per supporting act, not per pair. Add a fixture |
| **Derived relations hold too early** | A purchase in August gives ownership when asked about January | Evaluator: apply PDM-A13 to derived assertions too. Add a fixture |
| **Types are not covered** | The drafts govern relations. “This node is an agent” has no admission rule | Treat types as claims backed by the accepted SDD, and state that limit |

### Conflicts between documents

| Conflict | Recommendation |
| --- | --- |
| **Entity resolution has two diverging drafts.** Your upload is 0.1.0-draft.2 (15 December). ariadne holds v0.2.0 (6 December), which does not include that draft’s Appendix A. Both use ERS-R-30 to R-40 for different requirements | Merged from v0.2.0 with Appendix A under new numbers. Now [0.3.0-draft.2](../entity-resolution/ERS-RS-CORE-v0.3.0-draft.2.md) |
| **Entity resolution draft.2 implements Person only,** while the SDD ruling types every Jira user as Agent and asserts no Person | Another reason for v0.2.0, whose core is not tied to one category |
| **Two projection standards.** PROJECTION v0.2 (29 December) gives each value its own node. The Graph Pattern Standard v0.3 (November) puts values straight on the record, and refuses an extract with an identity collision that NSC would report and keep | Merged into one standard, now draft 4 |
| **The role is only in a label.** PROJECTION tells reporter from creator by the role node’s label | Rules use the SDD mapping named in the trace, never the label |
| **The property graph.** Aaron wants it built from the RDF for standard use. The semantic-publication profile assigns that step to a separate product | Settled: this pipeline builds it. semantic-publication reads it, and keeps the explorer, releases and publishing. Its profile needs an update |
| **Who decides that two things are one.** Two sentences in NSC §13.7 leave it to SDD | SDD accepts what fields mean. Only entity resolution says that two nodes are one thing. NSC's sentences need a correction, which is in the [small edits](../alignment/small-edits.md) |

## The projection standard

PROJECTION v0.2 and the Graph Pattern Standard v0.3 are merged into one [Projection standard, draft 4](projection-standard-draft-4.md). Part A covers records to RDF, and Part B covers RDF to the property graph. It has a worked example. The table shows what each standard said and what the merge takes.

| Point | PROJECTION v0.2 | Graph Pattern Standard v0.3 | Recommendation |
| --- | --- | --- | --- |
| **1. Which field a value came from** | One property for every value. Only the trace names the field | One property per field | **One per field.** In SDD’s own test data, a purchase date and a purchase cost have the same class, role and thing, so PROJECTION’s graph cannot tell them apart |
| **2. Where a value sits** | Always on its own node | On the record, unless the value has a class | **Its own node when the mapping says what the value is about,** otherwise on the record. This reopens a decision the Graph Pattern Standard lists as settled |
| **3. One identifier, conflicting values** | One record node per place the record appears | Refuse the whole extract | **Follow the contract,** as NSC already says, with one record node per place, so each value stays where it was stated |
| **4. Roles** | A generic role node, labelled from the field | None | **Keep the role node,** as ruled on 29 December |
| **5. Dates and times** | Plain text | Typed | **Typed,** when the Executor accepted the value as that kind |
| **6. Node names, named graph, loss report, exact output, tests** | Left to the builder | Specified | **Graph Pattern Standard** |
| **7. Ontology version** | CCO 2.2 | CCO 2.0 | **CCO 2.2,** with the Graph Pattern Standard’s checks run again |

Aaron agreed to one standard on 31 December. The details of the merge are not reviewed yet.

Two requirements for the merged standard come from the entity resolution draft. It needs the field each identifying value came from, which supports point 1. Node names must also not show an identifier such as an email address, because names appear in every later file. The Graph Pattern Standard names nodes by a hash, which hides the value from view, but someone who guesses the email can still confirm it.

## Build order

Each step is useful alone and has a test that closes it.

1. **Executor.** Closed when it gives the expected results for our own fixtures, with identical bytes in Node.js and a browser. The fixtures use invented data, with results derived from the NSC specification, and still need an independent review.
2. **Projector.** Closed when a CSV and a Jira-style JSON export, each with an accepted SDD, give the graph Part A of the projection standard describes, and every claim traces back to its source value.
3. **Relational view, one source.** Closed when the 99 fixtures of the relational drafts pass in Node.js and a browser.
4. Property graph. Closed when every node, property and edge in the examples leads back to its RDF, everything omitted is counted, and a developer can answer set questions from the JSON alone.
5. **Entity resolution, second source.** Closed when a claim from each of two sources supports one edge, and withdrawing the match withdraws that support.

The SDD repair is needed before step 2 can use a contract of version 1.1. That is every contract that declares references as ours do, not only one that refers to another contract. The first draft said otherwise. Contracts of version 1.0 work today.

## Decisions

| # | Question | Aaron’s answer, 31 December 2026 |
| --- | --- | --- |
| 1 | What are the Executor and Projector? | Our own general, open source tools |
| 2 | Is the Relational view a service of its own? | Yes, and it may be integrated with others for convenience |
| 3 | Which entity resolution draft continues? | v0.2, adding Appendix A |
| 4 | Which projection standard governs? | One merged standard |
| 5 | What happens to a claim missing from a newer complete extract? | Nothing changes. The claim stays on record, and only a contradiction changes the resolved claim. Decided 1 January 2027; it replaces the answer of 31 December that the claim loses support |
| 6 | May the Relational view carry a SPARQL engine? | Yes |
| 7 | How do developers use the data? | Through a property graph that this pipeline builds from the RDF |
| 8 | Do sources that share an origin through a third source count as one? | Yes, one witness. Decided 2 January 2027 |
| 9 | How long does a recorded departure stand? | Until it is corrected. Decided 2 January 2027 |

**No claim of fit with two missing documents.** SPW-ARCH v0.4.1 and SDD-PUB-ARCH v0.4.4 are cited by other specifications, and neither Aaron nor the review could find them. SPW-PUB itself cites SPW-ARCH v0.3, another version. So this architecture does not claim to match the release bundle they define. If they turn up, they are compared then.

**For publication.** SPW-PUB takes RDF and builds its own property graph today. For this pipeline it takes the finished one, with its evidence, its report of what was left out and the trace back to the source. Wrapping a bare RDF file does not make it a product of this pipeline.

This set of specifications goes through SCMP as one Change Set, CS-003. This project produces specifications, and nothing is being built.

## Sources and limits

- **Your uploads:** PRA-01, PDM-01, RPM-01, the verification report, both investigations, the evaluator and its fixtures, and ERS-RS-CORE 0.1.0-draft.2.
- **Repositories:** [NSC specification v0.4](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md), PROJECTION v0.2 in SemanticDataDictionary, and [ariadne’s specifications](https://github.com/Skreen5hot/ariadne/tree/main/docs/03-specifications), including the Graph Pattern Standard.
- **Earlier work:** review of the existing projects (not in this directory).
- **Read in part only:** ERS v0.2.0.
- **Not tested:** any new service, one run through every step, large files, browsers other than Chrome, and the CCO and BFO claims in the drafts.

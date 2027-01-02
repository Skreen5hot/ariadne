# Executor specification (draft 4)

Jan 2, 2027 · Aaron Damiano

The Executor applies a source contract (NSC) to an extract and reports exactly what the source says and where. It is general and open source, and it has no code for any particular source. NSC decides what a contract means. This document adds only what a program needs to run one.

**State.** This file is in force once the accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest. Until then it is a draft. Rules that rest on the NSC revision wait until the nsc repository takes that revision in ([below](#what-changed-from-draft-3)). It replaces [draft 3](executor-specification-draft-3.md) and follows the [NSC revision, draft 2](../source-contract/NSC-revision-draft-2.md). Rules E1 to E23 keep their numbers. E24 to E28 are new, and answer the [review of January 2027](../reviews/03-source-contract-and-executor.md). Rules named N are in the NSC revision.

Trial code was written to test draft 2, and results marked “Done” below come from that trial. It does not implement drafts 3 or 4. It is not a deliverable and has not been independently reviewed.

## What it does

|  |  |
| --- | --- |
| **Takes in** | The contract, the source files it names, and for references to another contract, that contract and its result. Both are matched exactly (E26) |
| **Gives back** | One result file, or a refusal with a stable code |
| **Never does** | Assign meaning, read the SDD, pick between conflicting values, repair a value, or use a network, clock, database or language model |

It runs as one library with the same code in a browser and in Node.js. A deployment may add file access or storage around it, and the core works without them.

## Steps

1. **Check the contract** with the NSC validator. Stop unless it is valid and ready for its profile.
2. **Check the files.** Each file must match the SHA-256 in the contract. A contract with no digest for a file it reads is refused. So each new extract needs a contract that names its bytes: see [one contract for each extract](pipeline-architecture-draft-2.md#each-new-extract).
3. **Read the files** by the reading rules below.
4. **Find the matches** of every collection, set aside the transport artifacts (N27), then find the parts inside values.
5. **Read each attribute** in the order of N8: locate it, apply the absence action, run the contract defaults, run its own operations, apply the absence action for empty text to the elements of a list, then check form, number of values and constraints.
6. **Identify** each match, and reject those with no identifier.
7. **Group** observations into records. Find repeats and collisions, and apply the collision policy.
8. **Resolve references** against the records that remain.
9. **Count.** Every match must be an observation, a transport artifact or a rejection. If the counts do not add up, the run fails.
10. **Decide whether the result may be published,** by the contract’s policies and flags (E21).

Steps 4 to 8 follow NSC section 13 as revised.

## Reading rules

**All files**

- **E1.** Text is UTF-8, with an optional byte order mark. Invalid bytes, or another declared encoding, are refused.
- **E2.** Nothing is trimmed, re-cased or converted unless the contract says so.

**JSON**

- **E3.** Numbers are kept as written, so large integers and decimals are exact. `JSON.parse` cannot be used for source files.
- **E4.** An object that repeats a member name is refused, because either value could be meant.

**CSV**

- **E5.** The header row is found and named as BIBSS does it: the first non-blank row, each name trimmed, and repeated names given a suffix (`a`, `a_1`). A suffix that is already a column name is passed over, as in BIBSS §7.1.2, so `a, a_1, a` becomes `a, a_1, a_1_1`. The header cells are also kept as written. Otherwise the contract’s column names would not match.
- **E6.** The separator comes from the contract. When it states none, it is a tab for a tab-separated file and a comma otherwise. It is never guessed. The separator and the quote are one character each. A quote inside a quoted cell is written twice, a quoted cell may hold line breaks, and a row is counted once however many lines it covers. Quotes that do not close, or text after a closing quote, make the file unreadable (`EXE-03`). Any other dialect is refused (`EXE-04`).
- **E7.** Blank rows are skipped, as in BIBSS, and counted in the result.
- **E8.** Values are kept as written. BIBSS trims them to study the file’s shape, but the Executor does not.
- **E9.** In a row that is too short, the absent cells are *missing*. A row that is too long is read up to the header’s width, and the extra cells are reported.

## No value is removed

Aaron decided this on 31 December: a bad value never costs the record, and no value is removed. What the source wrote is always in the result.

- **E10. Check.** After its operations, every value is checked against the form of its declared kind (N5, N6). Numbers are compared exactly (N7). Text such as `007`, `1e3` or `TRUE` does not fit a number or boolean field unless the contract has an operation that converts it. Draft 2 accepted all three.
- **E11. Misfit.** A value that does not fit is a misfit (N1). It is kept with its original text and place, and reported. Where an operation failed, the value it was given is reported too (N33). It is never converted, and it is not an accepted value.
- **E12. Identity.** A misfit in an identity field leaves the match without an identifier, so the match is rejected. Everything that stood there is kept with the rejection (N3). Elsewhere, the record is kept (N2).
- **E13. Agreement.** A misfit counts as a statement (N4). If two places give one record a date and a misfit, they disagree, and the record is in collision. Where the contract says `error` for collisions, all its matches are then rejected, with everything in them kept. This is the one way a misfit outside the key can cost a record, and the contract's author chose it.
- **E14. Constraints.** A value that breaks a contract constraint is kept as an accepted value and reported (N22). So are too few or too many values (N21).
- **E15. Failed operation.** When an operation cannot run on a value, the value stays as it was before that operation and becomes a misfit (N9).
- **E16. Unread content.** Source content inside a match that no part of the contract reads is named in the findings, with how often it occurs (N26).

### Text such as “TBD” in a date column

“TBD” is never a type, and BIBSS never returns it as one. I ran BIBSS and NSC-GEN on a column holding dates and one “TBD”:

- BIBSS does not detect dates. It calls the column text, with or without the “TBD”, and NSC-GEN’s contract says text. The “TBD” is then an ordinary text value.
- In a column of whole numbers, one “TBD” makes the whole column text.
- So a misfit arises only when a person declares the column a date, or when a new extract is run on a contract made from an earlier one.
- For a text column, the person who accepts the mapping in SDD can list “TBD” as standing for “no value”.

## Running the contract

- **E17. Operations.** All 17 run exactly as N9 to N20 say. The Executor MUST NOT add an option, a format or a special case.
- **E18. Absence.** The six actions are those of N24. `error` rejects a match only on an identity field. Statements of no value keep the kind of absence that occurred, so the result can still tell a missing member from a `null`.
- **E19. Supplied by the contract.** A value that `coalesce` put in place is marked `supplied`. No later service may show it as the source’s claim (N20). It cannot identify a record, resolve a reference or state a unit (N32).
- **E20. Units.** When the contract states a unit, each value of that field carries it: the contract’s text, or the accepted value of the named attribute in the same observation. If that attribute has no single accepted value there, the unit is `unknown`. Where the contract says nothing, it is `not declared` (N31). The two are never shown as one. The Executor does not convert or interpret units.
- **E21. May it be published?** No, when `failurePolicy` is `fail` and a finding it names exists (N23), when `partialRecordPolicy` is `error` and a partial record exists (N25), or when a `failOn…` flag is `true` and its case occurs. All the reasons are listed.
- **E22. Identifiers.** Numbers in identifiers are written in full digits and never rounded (N28). When a part comes from a list in the source, its place starts with the position in that list (N29).
- **E23. Which text was followed.** The result names the NSC version and the revision it was run under, the Unicode version used for letter case (N10), and the Executor and validator versions. Results from different texts, or from different Unicode versions, are never mixed.
- **E24. Three outcomes.** A run ends in exactly one: a *refusal*, with a code and no result file; a *result that may not be published*, complete and with every reason; or a *publishable result*, with its warnings. A caller can tell them apart without reading the findings.
- **E25. Lists.** Every element keeps its source position. An empty or failed element leaves a gap at its position and is reported. The order after `sort` is stated separately (N9, N24). A gap in a list of references gives no reference, and it is not an unresolved one.
- **E26. Another contract.** A target counts only when its contract and source match the pin exactly and its result may be published (N34). Otherwise the references to it are unresolved, and the run goes on.
- **E27. Two digests.** The result states the contract's computed digest (NSC §6.5) as its identity, and the SHA-256 of each file's bytes to show that the file is intact (N36). Later services pair by the first.
- **E28. Order of refusals.** Checks run in the order of the codes in the steps below. The first step that fails stops the run, and every fault found in that step is named, so the same faults always give the same refusal.

## The result

One JSON file in canonical form (RFC 8785), so the same inputs give the same bytes. Lists that stand for source order keep that order, and every other list is sorted by its own RFC 8785 text. An unpaired surrogate from a JSON escape cannot be written in this form: its value is given as the escape text, with `"encoding": "json-escape"`. The layout is fixed in a published JSON Schema with its own version, which is still to be written.

| Part | Contents |
| --- | --- |
| `inputs` | The contract's computed digest, the SHA-256 of every file's bytes, the exact target results used, and everything E23 names |
| `publishable` | Yes or no, with the reasons |
| `records` | Per entity: each identifier, with every observation, its place, and what it states for each attribute. Values keep their original text, and the lineage says which operations changed them. `supplied` and the unit are marked where they apply |
| `references` | Each value: its key, position and place, and whether it resolved |
| `rejected` | Each rejected match, with every reason and every value located there. A list of row numbers and reasons is not enough |
| `transportArtifacts` | Each match set aside by a transport rule, with its place and everything in it |
| `collisions` | The `NSC-E01` entries: each field in disagreement, with every outcome, how often it occurs and where |
| `findings` | The `NSC-E02` to `NSC-E10` entries with their severity, and extra cells in a CSV row |
| `partialRecords` | The partial records, listed or counted as the policy says |
| `counts` | Per collection and entity, as NSC requires. An identifier rejected under `error` counts as a record in collision, and a reference with no observation is counted by itself (N30) |
| `fieldLosses` | For each field, how many rejected records, misfits and unresolved references it had. It shows a reader what this extract could not state. No later service treats a gap as evidence that something ended |

Numbers from the source are written as text with their kind. When the result may not be published, the file is still written, so the reasons can be read. No later service may use it.

## Refusals

| Code | When |
| --- | --- |
| `EXE-01` | The contract is invalid or not ready |
| `EXE-02` | A file is missing, has no digest in the contract, or does not match it |
| `EXE-03` | A file cannot be read by the rules above |
| `EXE-04` | The contract uses an operation, option or member that the NSC text named in E23 does not define, or a value needs a rule that this text does not have |
| `EXE-05` | A file is larger than the limit: 16 MB, unless the caller sets another. Or the result would be: the caller sets that limit too |

The Executor refuses before writing any result. The checks run in this order (E28):

1. The size of every file, before reading it: `EXE-05`.
2. The contract as a file, and its validity: `EXE-01`. A member or operation that NSC itself forbids is found here.
3. What the contract asks for that is valid, but that this Executor or the NSC text it follows does not define: `EXE-04`.
4. Each file's presence and digest: `EXE-02`.
5. Each file's content: `EXE-03`.
6. A value that needs a rule this text does not have: `EXE-04`.
7. The size of the result, while it is being made: `EXE-05`.

The digest is checked before the content, so a wrong file is called wrong and not unreadable.

## What changed from draft 3

| Draft 3 | Now |
| --- | --- |
| A default could fill a key, a reference or a unit | It cannot (E19) |
| A target contract was named, not matched exactly | It is matched by digest, and a target that may not be published counts as absent (E26) |
| One digest for the contract, of its bytes | Two, and services pair by the computed one (E27) |
| Said nothing of several faults at once | One fixed order of checks (E28) |
| Collisions and rejections could be reported by name alone | They carry every outcome and value |
| CSV quoting was assumed | It is stated (E6) |

**It depends on a proposal.** NSC v0.4 is in force, and the nsc repository has not taken the revision in. Until it does, every rule here that rests on an N rule is inactive. When a contract or a value needs such a rule, the run MUST stop with `EXE-04`. It MUST NOT guess, and it MUST NOT follow the N rule early. [Draft 2](executor-specification-draft-2.md) answered some of these cases differently. It is history and has no standing.

## When it is done

1. Our fixtures give the expected results, with identical bytes in Node.js and in a browser. Done for draft 2, in Node.js 22 and Chrome 159. The two [fixtures](executor-fixtures/) contain none of the cases whose answer changed, so their expected records stand. Their layout does not: it lacks the values of rejected matches, the outcomes of each collision, and the count of records in collision (N30).
2. Tests cover every NSC rule the Executor claims, and every refusal code. Not done for E17 to E28. [The acceptance cases](#acceptance-cases) say what those tests must show. They still need files.
3. Someone other than the builder has written or checked the expected results. Not done.
4. Shuffling the order in which matches are processed changes nothing. Done, with 20 shuffles of each fixture.
5. A size limit is measured and stated, not assumed. Done in Node.js: an 18 MB CSV file with 300,000 rows took about 17 seconds and 4 GB of memory, and gave a 282 MB result. The limit in a browser is not measured.

## Acceptance cases

The review wrote 23 cases, [EX01 to EX23](../reviews/03-source-contract-and-executor.md#draft-3-acceptance-vectors), from this text and not from a program. They are adopted as the acceptance list. Where a case left a choice open, this is the answer:

| Case | Answer |
| --- | --- |
| EX03 | `NSC-E05` once. The record is partial |
| EX06 | As written there. Preserved empty text is a misfit in every kind that has a form |
| EX07 | `NSC-E07` is a warning |
| EX09 | A stays at 0 and B at 2. `NSC-E07` is reported at 1 |
| EX10 | `NSC-E04` in both runs. Only the first record is partial. A misfit counts as a value |
| EX16 | `coalesce` gives a supplied 7. After any absence action but `preserve`, it does not run |
| EX17 | `kg`, then `unknown` with `NSC-E10`. The bad locator fails validation |
| EX19 | As written there. Under `error` both matches are rejected and both outcomes are kept |
| EX22 | Only the exact target counts. Without it, the references are unresolved |
| EX23 | `EXE-01`, `02`, `03`, `04`, `05`, in the order of E28 when several occur. `EXE-04` is reached by a contract that is valid and asks for something outside E23's text, such as `value.unit` in an Executor that follows NSC v0.4 |

Three more are needed: a default on one part of a composite key (rejected), two references from one default (both absent), and the same contract reformatted (same pairing, different file digest).

## Decided by Aaron, 31 December

| Question | Decision |
| --- | --- |
| Does one bad value reject the whole record? | **No.** The record stays (E12) |
| Does a broken limit remove the value? | **No.** No value is removed (E11, E14) |
| Who defines the open operations? | **NSC, in its next version.** The revision drafts them |

## Sources

[NSC specification v0.4](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md), sections 12 and 13, and its contract schema draft 4. The [NSC revision, draft 2](../source-contract/NSC-revision-draft-2.md). BIBSS v1.7 for reading CSV headers and blank rows. The trial code and its tests are not in this repository.

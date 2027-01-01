# Executor specification (draft 3)

Jan 1, 2027 · Aaron Damiano

The Executor applies a source contract (NSC) to an extract and reports exactly what the source says and where. It is general and open source, and it has no code for any particular source. NSC decides what a contract means. This document adds only what a program needs to run one.

**State.** A draft for review. It replaces [draft 2](executor-specification-draft-2.md) and follows the [NSC revision, draft 1](../source-contract/NSC-revision-draft-1.md), which defines what draft 2 had to refuse. Rules E1 to E16 keep their numbers. E17 to E23 are new. Rules named N are in the NSC revision.

Trial code was written to test draft 2, and results marked “Done” below come from that trial. It does not implement draft 3. It is not a deliverable and has not been independently reviewed.

## What it does

|  |  |
| --- | --- |
| **Takes in** | The contract, the source files it names, and for references to another contract, that contract and its result |
| **Gives back** | One result file, or a refusal with a stable code |
| **Never does** | Assign meaning, read the SDD, pick between conflicting values, repair a value, or use a network, clock, database or language model |

It runs as one library with the same code in a browser and in Node.js. A deployment may add file access or storage around it, and the core works without them.

## Steps

1. **Check the contract** with the NSC validator. Stop unless it is valid and ready for its profile.
2. **Check the files.** Each file must match the SHA-256 in the contract. A contract with no digest for a file it reads is refused.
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

- **E5.** The header row is found and named as BIBSS does it: the first non-blank row, each name trimmed, and repeated names given a suffix (`a`, `a_1`). Otherwise the contract’s column names would not match.
- **E6.** The separator comes from the contract. When it states none, it is a tab for a tab-separated file and a comma otherwise. It is never guessed.
- **E7.** Blank rows are skipped, as in BIBSS, and counted in the result.
- **E8.** Values are kept as written. BIBSS trims them to study the file’s shape, but the Executor does not.
- **E9.** In a row that is too short, the absent cells are *missing*. A row that is too long is read up to the header’s width, and the extra cells are reported.

## No value is removed

Aaron decided this on 31 December: a bad value never costs the record, and no value is removed. What the source wrote is always in the result.

- **E10. Check.** After its operations, every value is checked against the form of its declared kind (N5, N6). Numbers are compared exactly (N7). Text such as `007`, `1e3` or `TRUE` does not fit a number or boolean field unless the contract has an operation that converts it. Draft 2 accepted all three.
- **E11. Misfit.** A value that does not fit is a misfit (N1). It is kept with its original text and place, and reported. It is never converted, and it is not an accepted value.
- **E12. Identity.** A misfit in an identity field leaves the match without an identifier, so the match is rejected. Everything that stood there is kept with the rejection (N3). Elsewhere, the record is kept (N2).
- **E13. Agreement.** A misfit counts as a statement (N4). If two places give one record a date and a misfit, they disagree, and the record is in collision.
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
- **E19. Supplied by the contract.** A value that `coalesce` put in place is marked `supplied`. No later service may show it as the source’s claim (N20).
- **E20. Units.** When the contract states a unit, each value of that field carries it: the contract’s text, or the accepted value of the named attribute in the same observation. If that attribute has none, the unit is `unknown` (N31). The Executor does not convert or interpret units.
- **E21. May it be published?** No, when `failurePolicy` is `fail` and a finding it names exists (N23), when `partialRecordPolicy` is `error` and a partial record exists (N25), or when a `failOn…` flag is `true` and its case occurs. All the reasons are listed.
- **E22. Identifiers.** Numbers in identifiers are written in full digits and never rounded (N28). When a part comes from a list in the source, its place starts with the position in that list (N29).
- **E23. Which text was followed.** The result names the NSC version and the revision it was run under, the Unicode version used for letter case (N10), and the Executor and validator versions. Results from different texts are never mixed.

## The result

One JSON file in canonical form (RFC 8785), so the same inputs give the same bytes.

| Part | Contents |
| --- | --- |
| `inputs` | SHA-256 of the contract and every file, and everything E23 names |
| `publishable` | Yes or no, with the reasons |
| `records` | Per entity: each identifier, with every observation, its place, and what it states for each attribute. Values keep their original text, and the lineage says which operations changed them. `supplied` and the unit are marked where they apply |
| `references` | Each value: its key, position and place, and whether it resolved |
| `rejected` | Each rejected match, with every reason and every value located there |
| `transportArtifacts` | Each match set aside by a transport rule, with its place and everything in it |
| `collisions` | The `NSC-E01` entries |
| `findings` | The `NSC-E02` to `NSC-E08` entries, and extra cells in a CSV row |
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
| `EXE-04` | The contract uses an operation, option or member that the NSC text named in E23 does not define |
| `EXE-05` | A file is larger than the limit: 16 MB, unless the caller sets another |

The Executor refuses before writing any result. `EXE-04` names every undefined use at once.

## What changed from draft 2

| Draft 2 | Now |
| --- | --- |
| Refused ten operations, two absence actions, both policies and the transport rules | All are defined and run |
| Accepted `007`, `1e3` and `TRUE` as written | Misfits in text, unless an operation converts them. A JSON number `1e3` still fits |
| Applied the absence rules after the operations | Applies them to the located value first, and again to empty list elements |
| Left a collision under `error` out of the count of records in collision | Counts it |
| Had no place for units or supplied values | Marks both |

**It depends on a draft.** NSC v0.4 is in force and the revision is not accepted. An Executor that follows only v0.4 must still refuse what v0.4 leaves open, which is what draft 2 describes.

## When it is done

1. Our fixtures give the expected results, with identical bytes in Node.js and in a browser. Done for draft 2, in Node.js 22 and Chrome 159. The two [fixtures](executor-fixtures/) contain none of the cases whose answer changed, so their expected records stand.
2. Tests cover every NSC rule the Executor claims, and every refusal code. Not done for E17 to E21. Those cases need new fixtures with hand-written results: misfits, each absence action, both policies, transport artifacts, units and supplied values.
3. Someone other than the builder has written or checked the expected results. Not done.
4. Shuffling the order in which matches are processed changes nothing. Done, with 20 shuffles of each fixture.
5. A size limit is measured and stated, not assumed. Done in Node.js: an 18 MB CSV file with 300,000 rows took about 17 seconds and 4 GB of memory, and gave a 282 MB result. The limit in a browser is not measured.

## Decided by Aaron, 31 December

| Question | Decision |
| --- | --- |
| Does one bad value reject the whole record? | **No.** The record stays (E12) |
| Does a broken limit remove the value? | **No.** No value is removed (E11, E14) |
| Who defines the open operations? | **NSC, in its next version.** The revision drafts them |

## Sources

[NSC specification v0.4](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md), sections 12 and 13, and its contract schema draft 4. The [NSC revision, draft 1](../source-contract/NSC-revision-draft-1.md). BIBSS v1.7 for reading CSV headers and blank rows. The trial code and its tests are not in this repository.

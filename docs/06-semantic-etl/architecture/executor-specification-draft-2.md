# Executor specification (draft 2)

> Replaced by [draft 3](executor-specification-draft-3.md) on January 1, 2027. Kept as history.

Dec 31, 2026 · Aaron Damiano

The Executor applies a source contract (NSC) to an extract and reports exactly what the source says and where. It is general and open source, and it has no code for any particular source. NSC decides what a contract means. This document adds only what a program needs to run one.

It is a draft to harden and mature. Trial code was written to test it, and results marked “Done” below come from that trial. The code is not a deliverable and has not been independently reviewed.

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
4. **Find the matches** of every collection, then the parts inside values.
5. **Read each attribute:** locate it, apply contract defaults, then its own operations, then the absence rules.
6. **Identify** each match, and reject those with no identifier.
7. **Group** observations into records. Find repeats and collisions, and apply the collision policy.
8. **Resolve references** against the records that remain.
9. **Count.** Every match must be an observation, a transport artifact or a rejection. If the counts do not add up, the run fails.
10. **Decide whether the result may be published,** by the contract’s two failure flags.

Steps 4 to 8 follow NSC section 13.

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

- **E10.** After its operations, every value is checked against its declared kind. Dates and times follow NSC section 13.8. Numbers are compared exactly. A text field also accepts a number or a boolean, because BIBSS calls a field text when it holds a mix.
- **E11.** A value that does not fit is a **misfit**. It is kept with its original text and place, and reported. It is never converted, and it is not an accepted value.
- **E12.** A misfit in an identity field leaves the match without an identifier, so the match is rejected. Everything that stood there is kept with the rejection. Elsewhere, the record is kept.
- **E13.** A misfit counts as a statement. If two places give one record a date and a misfit, they disagree, and the record is in collision.
- **E14.** A value that breaks a contract constraint, such as a maximum or a pattern, is kept and reported. A constraint is a check, not a filter.
- **E15.** When an operation is given something it cannot take, such as `trim` on a number, the value is left as it was and becomes a misfit.
- **E16.** Source content that no part of the contract reads is named in the findings, with how often it occurs.

### Text such as “TBD” in a date column

“TBD” is never a type, and BIBSS never returns it as one. I ran BIBSS and NSC-GEN on a column holding dates and one “TBD”:

- BIBSS does not detect dates. It calls the column text, with or without the “TBD”, and NSC-GEN’s contract says text. The “TBD” is then an ordinary text value.
- In a column of whole numbers, one “TBD” makes the whole column text.
- So a misfit arises only when a person declares the column a date, or when a new extract is run on a contract made from an earlier one.
- For a text column, the person who accepts the mapping in SDD can list “TBD” as standing for “no value”.

## The result

One JSON file in canonical form (RFC 8785), so the same inputs give the same bytes.

| Part | Contents |
| --- | --- |
| `inputs` | SHA-256 of the contract and every file, and the Executor and validator versions |
| `publishable` | Yes or no, with the reasons |
| `records` | Per entity: each identifier, with every observation, its place, and what it states for each attribute. Values keep their original text and lineage |
| `references` | Each value: its key, position and place, and whether it resolved |
| `rejected` | Each rejected match, with every reason and every value located there |
| `collisions` | The NSC-E01 entries |
| `findings` | Misfits, broken constraints, holes, extra cells and fields the contract does not know |
| `counts` | Per collection and entity, as NSC requires |
| `fieldLosses` | For each field, how many rejected records, misfits and unresolved references it had. It shows a reader what this extract could not state. No later service treats a gap as evidence that something ended |

Numbers from the source are written as text with their kind. When the result may not be published, the file is still written, so the reasons can be read. No later service may use it.

## Refusals

| Code | When |
| --- | --- |
| `EXE-01` | The contract is invalid or not ready |
| `EXE-02` | A file is missing, has no digest in the contract, or does not match it |
| `EXE-03` | A file cannot be read by the rules above |
| `EXE-04` | The contract uses an operation or option whose behavior NSC does not define yet |
| `EXE-05` | A file is larger than the limit: 16 MB, unless the caller sets another |

The Executor refuses before writing any result. `EXE-04` names every undefined use at once.

## What NSC must settle

> The [NSC revision, draft 1](../source-contract/NSC-revision-draft-1.md) (January 1, 2027) proposes an answer to every row below. The next Executor draft follows it. Until it is accepted, this table stands.

The specification says profiles support all 17 operations, but it defines what an operation accepts and yields, not always how it runs. Two implementations could follow it and differ.

| Gap | Until NSC settles it |
| --- | --- |
| How `replace`, `lookup`, `coalesce`, `adf-to-text`, `sort`, `unique` and the four `parse-` operations run: literal text or pattern, a missing key, sort order, accepted formats | Refused, `EXE-04` |
| What `normalize-to-null` and `not-applicable` mean, as distinct from `no-value` | Refused where the case occurs, `EXE-04` |
| `partialRecordPolicy` and `failurePolicy` | Refused when stated, `EXE-04` |
| Whether `failOnUnknownEntity` and `failOnUnknownAttribute` stop publication, and what counts as unknown | Unknown fields are reported. A `true` flag stops publication |
| What too many or too few values do outside identity fields | Kept and reported |
| Whether a collision under `error` counts as a record in collision | Listed under `collisions`, and not counted |
| Whether a reference with no observation is absent | Kept as `no-observation` |
| How the transport artifact rules are evaluated | Refused, `EXE-04` |
| Large numbers in identifiers. I-21 writes them as RFC 8785 does, which rounds them, but I-7 compares exact values | Every digit is kept where RFC 8785 would round, so two keys never merge |
| The place of a part whose value came from a list in the source. The part chain does not count that list | The position in the source list comes first in the chain, so two parts never share a place |
| Which written forms of a number or boolean count, such as `007`, `1e3` or `TRUE` | All three are accepted, and kept as written |

`trim`, `uppercase`, `lowercase`, `split`, `join`, `flatten` and `regex-extract` can be built now. For the first three, this draft uses the JavaScript string operations of the same meaning, without locale. NSC should confirm that too.

## When it is done

1. Our fixtures give the expected results, with identical bytes in Node.js and in a browser. Done, in Node.js 22 and Chrome 159.
2. Tests cover every NSC rule the Executor claims, and every refusal code. Drafted, and waiting for the review in point 3 to confirm.
3. Someone other than the builder has written or checked the expected results. Not done.
4. Shuffling the order in which matches are processed changes nothing. Done, with 20 shuffles of each fixture.
5. A size limit is measured and stated, not assumed. Done in Node.js: an 18 MB CSV file with 300,000 rows took about 17 seconds and 4 GB of memory, and gave a 282 MB result. The limit in a browser is not measured.

## Decided by Aaron, 31 December

| Question | Decision |
| --- | --- |
| Does one bad value reject the whole record? | **No.** The record stays (E12) |
| Does a broken limit remove the value? | **No.** No value is removed (E11, E14) |
| Who defines the open operations? | **NSC, in its next version.** The Executor refuses them until then |

## Sources

[NSC specification v0.4](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md), sections 12 and 13, and its contract schema draft 4. BIBSS v1.7 for reading CSV headers and blank rows. The trial code and its tests are not in this repository.

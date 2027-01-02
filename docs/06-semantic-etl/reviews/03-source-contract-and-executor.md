# Session 3 · Source contract and Executor

**Items 1 and 10 · Retain bad values and their context. Revise the execution rules before using the examples as conformance fixtures.** A value can be present, unusable for its declared purpose, and part of a retained record. Conversely, losing a required key prevents identification. The rejected match must still be available for inspection. Passing validation alone does not prove that a source can be processed or published.

[NSC v0.4 §§6.5 and 13](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md) · [December 29 answer](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/communications/sdd/outgoing/2026-12-29-eg-q8-answer.md) · [NSC revision 1](../source-contract/NSC-revision-draft-1.md) · [Executor draft 3](../architecture/executor-specification-draft-3.md) · [Fixtures](../architecture/executor-fixtures/README.md)

## Reproduced evidence

With Node 24.22.3, `node source-contract/check.mjs` completed 111 checks. From architecture/executor-fixtures, `python3 -I check.py` matched counts, records, rejections, collisions and references on both samples. These are models. The published Executor trial is unavailable and the files omit draft 3 fields. The spreadsheet failure below is a prediction under N5, not a report from an Executor service.

Run [contract-probes.py](contract-probes.py) with the parent of the six checkouts as its argument. It uses real generator, validator and SDD CLIs. It checks temporary contracts, writes no repository data and expects the observed behavior, including present incompatibilities. Header counts 0 and 2 were valid but blocked by X05. The single quote as quote character and two-character separator were ready. So were contracts with a default supplied on an identity field and different absence actions before coalescing. E5–E9 should specify quote/escape processing, variable-width separators, malformed quoting and exact row positions, or explicitly decline unsupported dialects. Mirror BIBSS §7.1.2 for header collisions such as a,a_1,a → a,a_1,a_1_1. Keep raw cells even when the header has been normalized.

### Independent ledger from the inputs

| Entity | Matches | Observations | Rejected | Retained IDs | Repeats | IDs in collision |
|---|---:|---:|---:|---:|---:|---:|
| CSV reading | 8 | 7 | 1 | 5 | 2 | 1 |
| CSV sensor | 8 | 5 | 3 | 3 | 2 | 1 |
| JSON visit | 4 | 4 | 0 | 4 | 0 | 0 |
| JSON plot | 4 | 3 | 1 | 2 | 1 | 0 |
| JSON observer | 3 | 3 | 0 | 1 | 2 | 1 |
| JSON species | 4 | 4 | 0 | 3 | 1 | 0 |

No transport artifacts. Check I-11 per collection before summing entities. The last column is required by N30 and is absent from the expected counts. I-12 calls for distinct outcomes with counts and locations. The simplified collision rows give field names alone. Rejected rows give reasons without the values required by E12. An equality check against those files cannot certify a complete result.

- CSV row 6 has no reading ID but still contributes sensor 3. Row 8 has a valid reading but no sensor. Sensor 2 has East and West under error, so rows 3 and 5 lose their sensor target. The six reference rows resolve four times. One further reading explicitly has no sensor value. R-001 differs by one above the safe-integer boundary. R-002's decimal spellings agree. A quoted newline occupies one logical row.
- JSON A/12 and A1/2 are distinct component arrays. Plot 4 lacks a component. Observer k7 has two different names and one missing statement, which is neutral. The oak/ash references in visit 1 occupy positions 0 and 2. The hole at 1 is neither a target nor an unresolved key. There are nine value-reference rows, eight resolved and one unresolved (B/9). The partial composite key in visit 4 is absent. Depth distinguishes 1.50, 1e3, missing and explicit null.

## Decisions and proposed rule boundaries

1. **Change the earlier answer explicitly.** Its §5 rejects malformed values. N2–N3 and E11–E12 keep the observation except when identity is unusable. Update the earlier answer, I-24/D42 and D38 including D25's list case. N4 makes two different outcomes a collision under I-8. Under I-9 error, that collision can still reject *all* matches. Limit the unconditional retention promise to a direct form failure. If retention must also override collision policy, change I-9 explicitly. Never turn a misfit into a usable value.
2. **Do not invent identifiers or assertions.** N8 applies absence before defaults. Define no-observation and no-value as terminal, including preserve on null. Let a preserved empty string, or an intermediate empty value, reach coalesce. Mark supplied provenance through later operations and derived keys. Choose a safe default for supplied identifiers, reference keys and units. Recommend that a supplied value never establish a source identity, join or unit claim. Two blank IDs mapped to the same fallback would otherwise fold two records without evidence. E19 and A27 alone suppressing a literal is insufficient.
3. **Expose raw, intermediate and normalized values separately.** N9 keeps the value before failure, E11 keeps source text, N4 compares “same text”. Use original tokens for misfit comparison, record the failing operation and intermediate separately. A failed operation emits E05 only. An ordinary form failure emits E02 only. Specify whether independent E04 still fires on an unmet minimum. Record a stable key even for E08 paths with no attribute.
4. **Resolve list and reference cases.** D25/D41 holes keep source position. Distinguish absent elements, misfits, unresolved references, and missing observation. A failed element must not be silently accepted by join, sort or unique. Preserve original positions and specify the output order after transformation. I-20 same-location and I-23 component resolution are distinct. For I-22, a missing target pin gives unresolved references, never a fallback to another digest with the same contract ID. Missing bytes of the *primary source* instead cause EXE-02. An unpublished target result cannot be used.
5. **Bound all representations.** N6 admits JSON numbers outside N17's text exponent range. N28 expands identity numbers without a bound. A small file containing a very large exponent can exceed the output budget before A8 handles it. Define a deterministic size refusal before allocation. Keep exact tokens in nested object values too. I-7's canonical object comparison can collapse distinct large nested numbers. Reject unsupported values explicitly or specify a token-preserving comparison. E23 records Unicode versions but cannot force equality across runtimes. Pin the effective tables or disallow mixed profiles.
6. **Bind units at observation level.** N31 says record, E20 says observation. Never borrow a unit from another row in a collision. For a declared unit attribute with no single accepted, source-backed string, use unknown plus a diagnostic. Require an exclusive choice of literal or attribute, same-entity lookup, string max 1 and NSC 1.2. Distinguish an undeclared unit from a declared unknown unit. Preserve each unit in the report downstream.
7. **Make results replayable.** Separate a refusal (no file), a complete but nonpublishable report, and a publishable result with warnings. Specify a schema, canonical array ordering, stable diagnostic locations, exact byte limits and error precedence. Include the validated logical contract digest, byte digests of all consumed files and target results, profile, version and policies. A JSON string with an unpaired surrogate cannot be emitted directly in RFC 8785. Preserve the original escape as valid text with an encoding marker or refuse before serialization. A24 alone is too late.

## Draft 3 acceptance vectors

These hand-derived cases are proposals for a future harness. They do not claim execution. Unless stated otherwise use a retained single string ID A, optional single field, all fail flags false, failurePolicy report and partialRecordPolicy report. Start each row from that baseline. The raw token and place must remain recoverable on every completed run.

| Case | Input and variation | Expected decision |
|---|---|---|
| EX01 | Optional date TBD, other field ok | One observation. E02. Partial. Publish with other field. A9 retains text only. |
| EX02 | TBD instead is the only identity component of kind date | One rejection with values, no observation or relation. Record identity failure. |
| EX03 | Date 31/02/2026 parsed as DD/MM/YYYY | E05 once with operation position. Skip subsequent operations for it. Partial. |
| EX04 | Optional no-observation on missing, then same ID has blue | Agreement. Only blue was stated. |
| EX05 | No-value on missing or normalize-to-null on null, then blue | No-value contradicts blue. Report collision under report. Preserve absence kinds. |
| EX06 | Preserve on missing, null, empty string and empty list | No observation, no value, empty text and empty sequence respectively. Preserved empty integer text is a misfit. |
| EX07 | Not-applicable on an empty list in a scalar field | No-value and E07. N23 needs severity explicit. Recommend warning. |
| EX08 | Error on missing nonkey, minimum 0. Repeat on key | Nonkey retained with E07 error. On key reject and retain source evidence. |
| EX09 | A then B separated by an empty element, error action on nonkey | Proposed D25 repair keeps A and B at 0 and 2, E07 at 1. Preserve under preserve instead. |
| EX10 | No number for min 1, then two for max 1, independent runs | E04 in both. First partial. Second keeps both and is not partial from excess alone. |
| EX11 | 7 above configured maximum 5 | E03, accepted 7. Under fail withhold result, retain report. |
| EX12 | EX01 with partial policy accept, report, error | Count only, list, list and block respectively. Under fail, E02 also blocks regardless of accept. List every reason. |
| EX13 | all-empty evaluated over null and empty text. Repeat with one space | First transport only. Space prevents all-empty before trim. Exists includes null. Test any-empty separately. |
| EX14 | equals 1 versus string 1. matches anchored text pattern against numeric 1 | Neither rule should match by coercion. Keep the observation. |
| EX15 | New unselected list and scalar inside a match, both flags set | E08 per path with counts. Unknown entity and attribute both block. Content outside every match is out of this rule. |
| EX16 | Preserved empty text → coalesce 7, followed by trim | Mark supplied through lineage, no sourced property. No coalescing after a terminal absence action under recommended precedence. |
| EX17 | kg present once, missing next time, then an invalid unit locator | Use kg, then unknown. Invalid same-entity binding fails validation before execution. |
| EX18 | CSV 007, typed text 1e3 and native JSON 1e3 with integer target | First two misfits absent parsing. Last is exact 1000. Preserve original forms. |
| EX19 | Equal key with valid date and TBD. Change collision policy from report to error | Report keeps both outcomes. Error counts one collision and two rejected matches. Only error with failOnIdentityCollision blocks via that flag. |
| EX20 | Unresolved target, enabled failure flag. Repeat with a hole | Unresolved blocks publication. Hole produces no reference row or block. |
| EX21 | Parent list with two source positions each yielding two parts | Four distinct chains starting with the parent position. Derive parts from a rejected parent, never a transport artifact. |
| EX22 | Ready primary with two target versions in either order | Match the exact I-22 pair only. Omit the pinned one and retain unresolved evidence. |
| EX23 | Invalid contract, source digest mismatch, invalid UTF-8 or repeated JSON key, unsupported operation, oversized file in isolation | EXE-01, 02, 03, 04, 05. Specify how EXE-04 is reached when validation already fails, and the precedence for simultaneous faults. |

### Operations still requiring a shared oracle

N9–20 cover the 17 operations. Recheck trim, uppercase and lowercase across Unicode versions, split and regex-extract with unmatched groups, replace with captured groups, join with empty strings, single-level flatten, stable unique and exact stable sort. Test parse-integer and parse-decimal at signed zero and the exponent boundary. Reject or uniquely define ambiguous adjacent variable-width date tokens (MDYYYY and 1112026 could mean January 11 or November 1). Check parse-datetime with no offset and with a supplied offset. The latter is a contract assumption. For lookup on native JSON 1e3, key by source spelling, then test a translated null. Check coalesce separately as above. For adf-to-text keep unknown node reports and test malformed child structures. Publish expected bytes only after the open choices have fixed answers.

# Executor fixtures (draft)

Two small sources with invented data, their contracts, and the results the Executor should give. The expected
results come from the NSC specification v0.4, section 13. They are free to publish with the Executor.

| Source | What it tests |
|---|---|
| `readings.csv` | Quoted commas and line breaks; leading zeros; decimals beyond floating-point precision; `12.50` equal to `12.5`; collisions under `report` and `error`; a reference whose target was rejected; a missing key |
| `survey.json` | Composite keys that would clash if joined (`A`+`12`, `A1`+`2`); a value split into parts with an empty one; references by several fields; `null`, missing, empty text and empty list kept apart; numbers kept as written |

- `*.expected.json` was written by hand. `check.py` derives the same results separately: `python3 -I check.py`.
  Both have one author, so they still need an independent review.
- `build.mjs` writes the contracts and pins each source by SHA-256. Both contracts pass nsc-validator 1.2.0, `ready`.
- The layout of the expected files is provisional. The Executor specification will set the real one.

**Not covered yet:** `provisional` identity, same-location references, references to another contract, transport
artifacts, contract defaults, the other normalization operations, the absence actions `error`, `normalize-to-null` and
`not-applicable`, publication failure flags, and values that do not fit their declared kind.

**The layout is not a complete result.** Rejected rows lack their values, collisions lack their outcomes, and the count of
records in collision is missing. The review counted one each for the CSV reading and sensor and the JSON observer.
The 23 acceptance cases in the [Executor specification, draft 4](../executor-specification-draft-4.md#acceptance-cases) have no files yet.

**Two questions NSC leaves open,** found while writing these, and answered by N30 of the
[NSC revision](../../source-contract/NSC-revision-draft-2.md) (it counts; and it is counted by itself):
1. When a collision under `error` rejects every match, does it count as a "record in collision" (I-11)? No record
   remains. The fixtures list the collision and leave out that count.
2. Is a reference with *no observation* reported as absent? I-23 says so only for references by several fields. The
   fixtures keep `no-observation` and `no-value` apart.

# The Executor's result (draft 1)

Jan 2, 2027 · For Aaron's review · Corrected after the [completeness review](../reviews/08-completeness.md)

[Executor specification, draft 4](../architecture/executor-specification-draft-4.md) says what the result contains and leaves its layout "still to be written". This is the layout, as a [JSON Schema](executor-result.schema.json), and the files for its [acceptance cases](acceptance-cases.json). It closes gaps 15 and 16 of the [completeness pass](../alignment/completeness-pass.md).

**State.** A draft. It governs nothing until an accepted Manifest names it, and it gives no permission to build. It adds no rule about what a contract means. Rules named E are the Executor's, and rules named N are in the [NSC revision](../source-contract/NSC-revision-draft-2.md). Those wait until the nsc repository takes the revision in.

## What one field says at one place

Everything else in the file is built from this. There are two forms.

```json
{"absence": "null", "means": "no-value"}
```

Nothing stood there. `absence` says what was found: `missing`, `null`, `emptyString` or `emptyArray`. `means` says what the contract makes of it: `no-observation` or `no-value`.

```json
{"source": {"type": "string", "text": " 31/02/2026"},
 "values": [{"position": 0, "status": "misfit", "text": " 31/02/2026", "failed": {"operation": 1, "given": "31/02/2026"}}]}
```

Something stood there: here with a space in front, which a first operation removed. `source` is what the source wrote, before any operation. `values` is what came of it, one entry for each position:

| `status` | Meaning | Also has |
| --- | --- | --- |
| `accepted` | Fits the declared kind | `value`, and where they apply `supplied` and `unit` |
| `misfit` | Kept, and not accepted (N1) | `text`, and after a failed operation `failed`, with the operation's place and what it was given (N33) |
| `gap` | An empty element of a list (E25) | `absence` and `means` |

- **R1. Text, with its type.** Every value from the source is text. A number keeps its spelling, `1e3` included. `source.type` says what it was: `string`, `number`, `boolean`, `list` or `object`. A list or object is its JSON as written.
- **R2. No guessing from silence.** `supplied` is there only when `true`. A `unit` is `{"text": "kg"}` or `{"unknown": true}`, and is left out when the contract declares none (N31).
- **R3. Order.** Positions are those of the source. After `sort`, `order` lists the positions in their new order.
- **R4. A preserved empty list** has `source` and no entries in `values`.
- **R5. A reference** has its key as its value. Whether it was found is in `references`.

## The file

| Part | Form |
| --- | --- |
| `inputs` | `contract` with `id`, `sha256` (computed) and `fileSha256`; `artifacts`; `targets`; `nsc`; `unicode`; `unicodeDependent`; `executor`; `validator` |
| `publishable`, `reasons` | `true` and an empty list, or `false` and every reason: the policy or flag, and the codes that set it off |
| `records` | A list, each with `entity`, `identifier` and `observations`. An observation has `artifact`, `collection`, `at` and `states` |
| `references` | `entity`, `at`, `attribute`, `position`, `key`, `resolved` |
| `rejected` | `entity`, `artifact`, `collection`, `at`, `reasons` and the whole `states` |
| `transportArtifacts` | `collection`, `artifact`, `at`, the `rule` that held, and `content` as written |
| `collisions` | `entity`, `identifier`, `policy`, and for each field its `outcomes`, each with every place |
| `findings` | `code`, `severity`, and what it concerns |
| `partialRecords` | `count`, and `list` unless the policy is `accept` |
| `counts` | For each collection, and for each entity. Matches equal observations, transport artifacts and rejections together |
| `fieldLosses` | For each field: `rejected`, `misfits`, `unresolved` |

- **R6. Records are a list, not an object keyed by identifier.** An identifier is text from the source, and one such as `__proto__` breaks a JavaScript object.
- **R7. `at` is NSC's location string,** unchanged. Names in the RDF are computed from it (projection A14).
- **R8. What is not from NSC has its own codes.** `EXE-W1`: extra cells in a CSV row (E9). `EXE-W2`: blank rows, with their number (E7). `EXE-W3`: a target that followed another version (IN15). All are warnings.
- **R9. Agreement is judged on values, not spelling** (I-7). Where `12.5` and `12.50` agree, both places keep their own spelling.
- **R10. A rejected match under `error`** lists the collision as its reason. The collision lists the same places, so either can be read alone.

## The acceptance cases

The Executor specification adopts 23 cases and asks for three more. [`acceptance-cases.json`](acceptance-cases.json) has them as files: for each run, what changes in a small base contract, the source text, and the part of the result that is expected. What the file leaves unsaid is not tested by that case.

- Cases have one or more runs. `EX24` to `EX26` are the three that were added.
- [`check_result.py`](check_result.py) is a second, small derivation. It gives a complete result for each run it covers, checks it against the schema, and compares it with what was expected. It is not the Executor.
- **EX23 is corrected.** The Executor specification gives `value.unit` under NSC v0.4 as its example for `EXE-04`. NSC v0.4 refuses that member as invalid (`NSC-S01`), so it is `EXE-01` by the order of E28. The [review](../reviews/08-completeness.md) found this (C7). The case for `EXE-04` is now a contract with the separator `||`: valid for NSC, and outside E6.
- It does not run `EX21` and `EX22`. They state their input and expectation, and need parts of lists and a second contract.
- The contracts of all the runs pass the NSC validator, except four. Two use a unit, which waits for the NSC revision. Two are broken on purpose, to test a refusal.
- Both files have one author. That is no independent check.

## Amendments

| Text | Where | New wording |
| --- | --- | --- |
| Executor | The result | "The layout is the schema `executor-result/draft-1`" in place of "which is still to be written" |
| Executor | When it is done, 2 | The cases have files. Running them on an Executor is still to do |
| Executor | Acceptance cases, EX23 | "`EXE-04` is reached by a contract that is valid and asks for something E6 or the named NSC text has no rule for, such as a separator of two characters. `value.unit` under NSC v0.4 is `EXE-01`" |
| Executor fixtures | Layout | The two expected files are to be rewritten in this layout before they are used for acceptance |
| Projection standard | Inputs | The Executor's result is of this version. Any other is `PRJ-01` |

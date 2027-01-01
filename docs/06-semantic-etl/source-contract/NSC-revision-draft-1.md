# NSC revision (draft 1)

Jan 1, 2027 · Aaron Damiano

NSC-VAL v0.4 says what a source contract means, but leaves parts of running one open. Two programs could follow it and give different results. This draft closes those gaps. It is written as changes to v0.4, section by section, so that they can go into NSC's next version.

**State.** A draft for review. NSC v0.4 stays in force, and nothing in the NSC repository has changed. MUST, MUST NOT, SHOULD and MAY have their BCP 14 meanings. N1 to N31 are this draft's own numbers. NSC assigns its own when it takes a rule in.

## What changes in effect

1. **A bad value never costs its record.** A date that is not a date is kept as the source wrote it, marked and reported. NSC's published answer of 29 December proposed the opposite, rejecting the whole match. Aaron's decisions of 31 December came later and govern: one bad value does not reject its record, and no value is removed.
2. **All 17 cleaning operations have one exact behavior.**
3. **A number in an identifier is never rounded.**
4. **A contract can state a unit.**

## 1. A value that does not fit (§13.3, §13.4, §13.8, I-24)

- **N1. Misfit.** After absence handling and all operations, each remaining value is read through the declared kind. One that is not in the kind's form is a *misfit*. The processor MUST keep its text and place, MUST report it as `NSC-E02`, MUST NOT convert it, and MUST NOT present it as an accepted value.
- **N2. The record stays.** A misfit, a failed operation (N9), a broken constraint (N22) or a wrong number of values (N21) MUST NOT reject the match.
- **N3. Identity is the exception.** An identity component must yield exactly one accepted value, as I-21 already says. A misfit is not one, so the match has no identifier and is rejected. Everything located there MUST be kept with the rejection. This replaces the permission in I-24 and D42 ("MAY keep the located source values").
- **N4. Agreement.** A misfit is a stated outcome. It equals another misfit with the same text, and disagrees with everything else. So a date in one place and "TBD" in another put the record in collision (I-8).
- **N5. Forms.** A string is in the form of its kind when it matches:

| Kind | Form |
| --- | --- |
| `integer` | `^(0\|-?[1-9][0-9]*)$` |
| `decimal` | `^(0(\.[0-9]+)?\|-?[1-9][0-9]*(\.[0-9]+)?\|-?0\.[0-9]*[1-9][0-9]*)$` |
| `boolean` | `^(true\|false)$` |
| `date`, `time`, `datetime` | As §13.8 states |
| `string`, `uri`, `binary` | Any string. NSC checks no URI or encoding |
| `object` | A JSON object or array, never a string |

  These are the forms NSC already sent to SDD on 29 December. `007`, `+5`, `1e3` as text, and `TRUE` are out. A contract that wants them declares an operation.

- **N6. JSON values.** A JSON number fits `decimal`, and fits `integer` when its exact value is whole, so `1e3` and `1.0` fit. A JSON boolean fits `boolean`. A JSON number or boolean also fits `string`, and keeps the text the source used, because BIBSS calls a field text when it holds a mix. Any other pairing is a misfit.
- **N7. Exact numbers.** Numbers MUST be kept as written and compared exactly, never through binary floating point. I-2 compares identity components by the same rule as I-7.

**Example.** The column `due`, kind `date`:

| Source | Result |
| --- | --- |
| `2026-03-01` | Accepted |
| `TBD` | Misfit. The record stays, with "TBD" kept and `NSC-E02` reported |
| `01/03/2026`, no operation | Misfit |
| `01/03/2026`, `parse-date` with format `DD/MM/YYYY` | Accepted as `2026-03-01`, with the source text still recoverable |

## 2. Order of steps (§13.3)

- **N8.** For each attribute: locate the value, apply the absence action, run the contract defaults, run the attribute's own operations, apply `emptyString` to empty elements (D25), then check the form (N1), the number of values (N21) and the constraints (N22). Under `preserve`, an empty string reaches the form check, and is a misfit for every kind with a form.

## 3. Operations at run time (§13.3)

- **N9. When an operation cannot run.** An operation given a value it does not accept, or that fails as described below, leaves the value as it stood. The remaining operations are skipped for that value, and it becomes a misfit reported as `NSC-E05` with the operation's position in the sequence. For a list, this is element by element.
- **N10. No locale.** No operation may depend on language, region, clock or network. Letter case follows the Unicode version of the platform, which a processor MUST name in its report. That is the one place where two platforms may differ, and only for letters newer than one of them.

"As in ECMAScript" means the standard method with that name.

| Operation | Behavior |
| --- | --- |
| `trim`, `uppercase`, `lowercase` | `trim`, `toUpperCase`, `toLowerCase`, as in ECMAScript |
| `split`, `regex-extract` | Unchanged (D24) |
| `replace` | **N11.** `String.prototype.replace` with `new RegExp(pattern, "gu")`: every match, with `$1` and the other ECMAScript forms in `replacement`. To replace literal text, escape it in the pattern |
| `join` | **N12.** The elements in order with `separator` between them. Empty elements take part |
| `flatten` | **N13.** Removes one level of nesting. An element that is not a list stays as it is |
| `unique` | **N14.** Keeps the first of equal elements. Elements are equal when they have the same JSON type and I-7 calls them equal |
| `sort` | **N15.** Strings by Unicode code point, numbers by exact value, equal elements in their original order. A list that mixes types, or holds anything else, fails |
| `parse-integer` | **N16.** Accepts `^[+-]?[0-9]+$` and yields the form of N5: `+007` gives `7`. Any `format` fails |
| `parse-decimal` | **N17.** Accepts `^[+-]?([0-9]+(\.[0-9]*)?\|\.[0-9]+)([eE][+-]?[0-9]+)?$` and yields the same value in the form of N5. Zeros after the point are kept, so `1.50` stays `1.50`, and `1.50e1` gives `15.0`. An exponent beyond 1,000 either way fails, and so does any `format` |
| `parse-date`, `parse-datetime` | **N18.** See below |
| `lookup` | **N19.** The key is the string itself, or a number or boolean as the source wrote it. A key that is not in `values` fails, so an untranslated code is never shown as translated. To let a value through, list it. A `null` result is a statement of no value, and the source value stays in the lineage |
| `coalesce` | **N20.** When the value is `null` or the empty string at that step, the first of `arguments` that is neither takes its place. That value is **supplied by the contract, not stated by the source**. Its lineage MUST say so, and no later service may present it as the source's claim |
| `adf-to-text` | See below |

**N18, dates.** Without `format`, the text must already be in the form of §13.8. With one, `format` is read left to right. These parts stand for digits, and any other character must match exactly:

| Part | Stands for |
| --- | --- |
| `YYYY` | Four digits |
| `MM`, `DD`, `hh`, `mm`, `ss` | Two digits |
| `M`, `D`, `h` | One or two digits |
| `f` | One or more digits of a fraction |
| `Z` | `Z`, `+hh:mm`, `-hh:mm`, `+hhmm` or `-hhmm` |
| `T` | The letter `T` itself, as between a date and a time |

- A letter that is not one of these parts makes the format unusable, so the operation fails. There are no month names and no two-digit years, because both need a guess.
- `parse-date` needs year, month and day, and allows no time parts. `parse-datetime` also needs hour, minute and offset. Missing seconds are `00`.
- The result must pass §13.8, so `31/02/2026` fails.
- **A time with no offset fails.** The source has not said which instant it means. A contract that knows the offset states it with an earlier `replace`, such as pattern `$` and replacement `Z`, and the lineage shows that the contract added it.

**`adf-to-text`.** The input is an Atlassian document: an object whose `type` is `doc`. Anything else fails. Text is taken in document order:

| Node | Gives |
| --- | --- |
| `text` | Its `text` |
| `hardBreak` | A line feed |
| `mention`, `status`, `emoji` | `attrs.text`, or for an emoji without one, `attrs.shortName` |
| `inlineCard`, `blockCard`, `embedCard` | `attrs.url` |
| `paragraph`, `heading`, `codeBlock`, `caption` | Its children, joined with nothing between |
| Any other node with `content` | Its children that gave something, joined with a line feed |
| Any other node | Nothing. Its type and place are reported as `NSC-E06` |

## 4. Absence actions (§13.4)

- **N24.** The six actions mean:

| Action | Result |
| --- | --- |
| `no-observation` | This place says nothing about the attribute. It agrees with everything (I-6) |
| `no-value` | A statement of no value |
| `normalize-to-null` | The same statement as `no-value`. A JSON output may write it as `null` |
| `preserve` | The value is kept as it is. It applies to an empty string or an empty list. For `missing` there is nothing to keep, so it acts as `no-observation`. For `null` it acts as `no-value` |
| `not-applicable` | The contract does not expect this kind of absence here. If it occurs, it is a statement of no value, reported as `NSC-E07`. NSC-GEN already uses it this way, for an empty list in a field that holds one value |
| `error` | On an identity component, the match is rejected, as in D38. On any other attribute, it is a statement of no value, reported as `NSC-E07` at error severity. This limits D38 |

- Statements of no value are equal to each other, whichever action gave them. The report keeps which absence occurred.
- Absence says nothing about later extracts. A value missing from a newer file does not withdraw the older one.

## 5. Number of values and constraints (§13.4)

- **N21.** Too few or too many values outside an identity component are all kept, and reported as `NSC-E04`.
- **N22.** A constraint is a check, never a filter. A value that breaks one is kept as an accepted value and reported as `NSC-E03`. `pattern` is tested with `new RegExp(pattern, "u")` and may match any part of the value unless it is anchored. Lengths count code points. `enum` compares as I-7. `unique`, `unique-tuple` and `reference-integrity` are checked over the retained records.

## 6. Policies and flags

- **N23. `failurePolicy`.** `report`, or no value: the findings are reported and the run may be published. `fail`: any `NSC-E02`, `NSC-E03`, `NSC-E04`, `NSC-E05` or error-severity `NSC-E07` stops publication. The run report is still completed.
- **N25. `partialRecordPolicy`.** A record is *partial* when it has a misfit, or fewer values than `min` for some attribute. `report`, or no value: partial records are listed. `accept`: they are only counted. `error`: any partial record stops publication. None of the three rejects a record.
- **N26. Unread content.** In a match, a source member or column that no locator of the contract reads, and that is not inside a value one reads, is *unread*. Predicate locators count as reading. It is an **unknown entity** when its path passes through a list that no collection or attribute selects, and otherwise an **unknown attribute**. Each distinct path is reported once as `NSC-E08`, with how often it occurs. `failOnUnknownEntity` and `failOnUnknownAttribute` stop publication when `true`. This covers objects and rows inside matches only, so content outside every match is not reported.
- **N27. Transport artifacts.** The rules are evaluated on each match before anything else, on located values, with no operations. A match is a transport artifact when any rule holds. Its content MUST be kept with its place.

| Operator | Holds when |
| --- | --- |
| `all-empty`, `any-empty` | All, or any, of its locators find nothing, `null`, `""` or `[]`. White space is not empty |
| `exists` | Every locator finds a member, `null` included |
| `equals` | Every locator finds a value of the same JSON type as `value` and equal to it |
| `matches` | Every locator finds a string that `new RegExp(pattern, "u")` matches |

## 7. Identity and counting (§13.7)

- **N28. Numbers in identifiers (I-21).** The string of an `integer` or `decimal` component is its exact value in full digits: no exponent, no zeros at the end of a fraction, no point when nothing follows it, and `0` for any zero. I-21 uses RFC 8785, which rounds: it writes `9007199254740993` as `9007199254740992`, so two keys become one. Identifiers change only for numbers that RFC 8785 rounds or writes with an exponent.
- **N29. Part chain (I-17).** When the value a part comes from was a list in the source, the chain starts with the position in that list. Otherwise two parts could share one place.
- **N30. Counts.** An identifier whose matches were rejected under `error` counts as a record in collision, and not as a record. A reference with no observation is counted by itself, apart from resolved, unresolved and absent.

## 8. Units (§13.2, schema)

- **N31.** A new optional member, `value.unit`, for kinds `integer` and `decimal` only. It takes one of two forms:

```json
"unit": { "text": "kg" }
"unit": { "attribute": "att:weight.unit" }
```

- The first is for a unit the source documents for the whole field. The second names another attribute of the same entity that holds the unit, record by record. It must be of kind `string` with `max` 1, and a violation is a new validity rule.
- `text` is the unit as the source writes it. NSC does not check, convert or interpret it. Which ontology unit it means is for the SDD, and a person accepts it.
- No unit is ever assumed. A contract without the member says nothing about units, and a generator MUST NOT fill it from a guess.
- When the named attribute has no accepted value in a record, the number is kept and its unit is unknown.
- A contract that uses the member MUST state `contractVersion` `1.2`, so an older reader refuses it instead of ignoring the unit.

Units still cannot be written consistently in CCO 2.2, so the projection standard reports them for now.

## 9. Report codes

| Code | Meaning |
| --- | --- |
| `NSC-E01` | Collision (unchanged) |
| `NSC-E02` | A value not in its kind's form |
| `NSC-E03` | A broken constraint |
| `NSC-E04` | Too few or too many values |
| `NSC-E05` | An operation that could not run |
| `NSC-E06` | Document content that has no text |
| `NSC-E07` | An absence the contract calls unexpected or an error |
| `NSC-E08` | Content the contract does not read |

Each row names the attribute, kind and place, and the position for a list. A misfit from a failed operation has `NSC-E05` only, so nothing is counted twice.

## 10. Effect on contracts that exist

- **No contract becomes invalid.** Rules about running fill behavior that v0.4 left open, except N24's limit on `error`, N28, and N2, which replaces the 29 December proposal.
- **A processor says which text it follows.** Its report names this revision, so results from before and after are never mixed up.
- The validator needs changes only for `value.unit`. It MAY also warn of a `format` that N16 to N18 cannot use.

## Checks

[`check.mjs`](check.mjs) holds a small model of the forms and operations with examples for each. Run `node check.mjs`. It is a check on this text, not a processor. Not modelled: policies, flags, transport rules, unread content, part chains and units. The examples should become NSC's conformance vectors, after someone else has checked them.

## What follows in other documents

| Document | Change |
| --- | --- |
| NSC's answer of 29 December | NSC tells SDD that section 5 of it changed: `NSC-E02` keeps the match |
| [Executor specification](../architecture/executor-specification-draft-3.md) | Draft 3 follows this revision. It no longer refuses these cases, and it accepts only the written forms of N5 and N6 |
| [Projection standard](../architecture/projection-standard-draft-3.md) | Reports a value supplied by the contract (N20), and the unit of a value, and writes neither as the source's claim |
| SDD | A place to map a unit, when CCO has a consistent way to state one |
| NSC-GEN | Writes `lowercase` for a boolean CSV column. Otherwise `TRUE`, as spreadsheets export it, is a misfit under N5. See [the small edits](../alignment/small-edits.md) |

## Sources

- [NSC-VAL v0.4](https://github.com/Skreen5hot/nsc/blob/5ed68f0e79631dc7aa0938e33d6c3a03aebed749/docs/NSC-VAL-V0.4-SPEC.md) and its schema draft 4
- NSC's answer on forms and order, 29 December 2026, in the `communications/sdd/outgoing` folder of that repository. N5, N7 and N8 come from it
- [Alignment map](../alignment/specification-alignment-map.md), for Aaron's decisions

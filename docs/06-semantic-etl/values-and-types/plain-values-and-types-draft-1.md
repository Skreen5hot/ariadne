# Plain values and types (draft 1)

Jan 2, 2027 · For Aaron's review · Corrected after the [completeness review](../reviews/08-completeness.md)

Relations have rules for being believed, being current and being corrected. Plain values, such as a job title, and types, such as *Person*, have almost none. This draft says which value a date shows, when a value is old, what a field like `status: left` does, and when a type counts.

**State.** A draft. It governs nothing until an accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest, and it gives no permission to build. It closes gaps 10 and 11 of the [completeness pass](../alignment/completeness-pass.md). Gap 9, withdrawal, is settled in the [Relational view specification](../relational-view/relational-view-specification-draft-1.md) (RV14 to RV17), and this draft relies on that. The changes to texts in force are in [Amendments](#amendments), and those texts are untouched. MUST, SHOULD and MAY have their BCP 14 meanings.

## In short

| Question | Answer | It follows from |
| --- | --- | --- |
| Asked about 1 February, do I see a value first read in June? | No, unless the source says it applied by then, or the field never changes. *Decided by Aaron, 2 January 2027, see [below](#decided-by-aaron)* | A relation is not carried back before it was known (PDM-A13) |
| Does a value nobody repeats grow old? | Not by itself. It is always shown with its date. A person may set a period for a field | Aaron, 1 January: absence alone changes nothing |
| Lee's record says `status: left`, with no date. Is the department still current? | No, from the day the source said so | The source's own words, read on a known day |
| Does a type expire? | No. Only a corrected mapping or a retraction changes it | A type comes from an accepted mapping, not from the row |

With no new file at all, the first and last answers hold, and values show their date. The rest needs a person to say what a field means.

## Values

**What a property means does not change.** It says "this source says so", not "this is so" (projection B5). So there is no rule for believing values. None is needed for choosing between systems either: fields of two contracts are never the same field (B4), so both are shown, each under its own name. Two unrelated fields called `status` are therefore never a conflict, and two fields that do mean the same are not compared unless a person says so. No text offers a way to say it yet, and this draft does not add one.

**Names stay unique.** NSC allows two fields of one entity with the same name, and a field called `_x` beside one called `field__x`. Both break B4's steps (the review's C3). So uniqueness is checked last, after every other step. Names that still collide get the field's key behind them, as in `value (att:reading.value)`. `view.json` lists for every property name its contract and key, so a name can always be traced back.

### What a person may declare about a field

One optional file for each contract, in the [schema](field-declaration.schema.json). It is accepted in the way of RV5, and a file that is not accepted is ignored and reported.

| Member | Says | Without it |
| --- | --- | --- |
| `changes` | `over-time`, like a job title, or `never`, like a birth date | `over-time` |
| `reconfirmDays` | How many days the value is shown without being repeated | No limit |
| `observed` | The field with the source's own observation date | The day of the reading |
| `start`, `end` | The fields that say when the value began or ended to apply | Unknown |

The dates are read from the same record as the value, and only accepted values count. Places that disagree about a date make it unknown (PDM-A30).

### Which value is shown

- **PV1. The day it speaks for.** A value speaks for its `observed` date, when that is stated and not later than the reading. Otherwise it speaks for the day of the reading.
- **PV2. From when it counts.** A value counts for a date when it had begun by then: by its `start`, or without one by the day it speaks for. A value of a field that never changes counts for every date. The cut-off is a separate test and always uses the day of the reading.
- **PV3. The later answer replaces the earlier one.** This holds within one source, field and thing, among the values that count for the date. Later is by the day it speaks for, then by reading time. There is one exception: when both state a start and the later answer began earlier, neither replaces the other. In one reading, of two values with a stated start, the later start replaces the earlier, unless the field is a list. These are the terms of PDM-01 §5.6.
- **PV4. Ended.** If the remaining value has an `end` on or before the date, it is not shown as a property. The one before it does not return (PDM-A27).
- **PV5. Old.** If the field has `reconfirmDays` and the value speaks for an earlier day than that period allows, it is not shown as a property.
- **PV6. What is left.** If all remaining values agree, that is the property. If not, it is a conflict (B6).
- **PV7. Nothing disappears.** Each node gives `_asOf`, the day each property speaks for. Ended and old values are on the node under `_ended` and `_lapsed`, with their dates. Values that do not count for the date yet, and replaced ones, are in the evidence file with the reason. They are also counted in `left-out.json`.

**A correction looks like a change.** In January HR says Mia is an analyst, and in March a manager. Nobody can tell from this whether the title changed or was wrong before. So February shows *analyst*. If January was a mistake, someone retracts it. February then shows no title, because nothing else spoke for February.

**A rule reads fields in another way,** and that is right. RV10 gives a rule the latest answer whatever the date. The date of a purchase does not change with time, so a new one corrects the old. A rule that reads a state, such as a status, needs the answer for its date. Its binding then says `"asOf": true`, and PV1 to PV5 apply.

## Decided by Aaron

**A past date shows what the source had said by then.** Aaron chose this on 2 January 2027. These were the options.

HR is read in January and says *analyst*. It is read in June and says *manager*. Someone asks about 1 February, with everything known today.

| | What you get | What it costs |
| --- | --- | --- |
| **Show what the source had said by then: *analyst* (chosen, PV2)** | Values and relations of one answer follow one rule. Nothing from June looks like a fact about February | A thing first read in June has no values in February unless the source gives a start or the field is declared as never changing |
| **Show the newest statement, with its date: *manager, read in June* (the [review](../reviews/08-completeness.md), D1)** | Nothing has to be declared, and the text in force stays (B5) | Edges are February's and values are June's. A reader who misses the date takes *manager* for February's title |

Neither claims to know what was true in February. With a cut-off on 1 February, both show *analyst*.

## A record that says a relation is over

The projection writes the department of every record, also when the record says `left`. That stays: the source did say both. What the two mean together is for the relation's declaration to say. It MAY have `flags`:

```json
"flags": [{"contract": "nsc:example:staff", "mapping": "att:person.department", "field": "att:person.status",
           "holding": ["active", "on leave"], "ended": ["left"], "notBegun": ["starting"]}]
```

- **PV8. Read from the same record.** The flag speaks for the relations which that mapping states in that record. When the record names none, because the department was emptied, it speaks for every relation which that source has stated of that thing through that mapping.
- **PV9. The answer for the date.** For each source and relation, the latest flag that speaks for a day on or before the date counts. A later record that is silent changes nothing. If records for the same day disagree, none counts, and the report says `flag-disagrees`.
- **PV10. `ended`.** The relation is over by the day the flag speaks for. It is treated as an ending event dated that day (PDM-A17), which ends the earlier claims too. Since the real date is unknown, `end` stays `null`, and the evaluation has `endedBy` with that day. As with other endings, only a source accepted on record ends what other sources say. Any source ends its own claims.
- **PV11. `notBegun`.** The claim is *Not yet*. Nothing else ends.
- **PV12. A flagged claim supports nothing.** A claim whose own record says `ended` or `notBegun` gives no edge and confirms no other claim, on any date. It stays on record.
- **PV13. Back again.** When the same field later says `holding`, that is the source's newer answer, and the relation is current again. The time between stays ended. This differs from a *dated* departure, which a new report only contests (PDM-A31). There are two records there, and here there is one field with a new answer.
- **PV14. An unknown word.** A value in none of the three lists has no effect, and the report says `flag-unknown`. So a new status at the source cannot silently end or hide a relation.

If the source states a date, `times` is used and not a flag. When both are there, the date decides.

**Why not suppress the claim?** The review suggests a condition in the dictionary, so that no relation is written for a record marked `left`. I keep the claim and read the flag later. The source did state the department, and a claim that was never written cannot end January's. So one step would be needed here in any case. The review's three tests (active, left, unknown) pass, and no end date is invented.

**Values are not touched by a flag.** Lee's phone number is still what HR says it is. The status is a property of its own and stands beside it.

## Types

- **PT1. A type has no date.** It says what the thing is, as an accepted mapping has it. It is not current or lapsed.
- **PT2. The latest mapping counts.** For one source, contract and thing, the types of the latest reading count. When two readings give different types, our mapping was corrected, not the thing. The earlier types stay in the evidence, and the difference is reported as `types-replaced`.
- **PT3. Types from several sources all count.** *Agent* from one and *Person* from another are both labels on a matched node. Whether two types can belong to one thing is checked where things are matched, in entity resolution.
- **PT4. In a rule,** a type is admitted with the data it came with (PDM-01 §5.7). That is unchanged.
- **PT5. A state is not a type.** *Employee*, *active* and *left* can stop being true while the thing goes on. A mapping SHOULD give them as a relation, a role or a value. A type would never end.
- **PT6. The last type.** When the only type of a thing is retracted, the thing stays as a node without a label, with its values and relations. A rule that needs the type no longer matches.

## Amendments

These take effect only through a Change Set.

| Text | Where | New wording |
| --- | --- | --- |
| PDM-01 | §5.2, table of ending events, last row | "Not dated, and no declared flag". Add a row: "Stated by a declared flag: as if dated on the day the flag speaks for. `effectiveTo` stays unknown, and the evaluation says by when it had ended." New amendment PDM-A33 |
| PDM-01 | §5.7 | Add PT1, PT2 and PT5 by reference |
| PDM-01 | §5.8, last paragraph | "Values have no admission rule. Which one a date shows is in *Plain values and types*" |
| Projection standard | B1 | Add to the inputs: field declarations, optional |
| Projection standard | B2 | Labels follow PT2 |
| Projection standard | B5 | PV1 to PV6 replace "the values of the latest reading that stated any accepted value count". The rest stays |
| Projection standard | B4 | The last check for unique names, as above |
| Projection standard | B6 | "Sources disagree" applies to one contract ID and field key. Different fields are never in conflict |
| Projection standard | B4, B14, B15 | Add the names `_asOf`, `_ended` and `_lapsed`. `_contract` has the digests of the field declarations. Add the categories *not yet* and *replaced* |
| Relational view, draft 1 | RV4, RV7, evaluation, report | Add `flags`, `asOf` on a field binding, `endedBy`, and the codes `flag-disagrees`, `flag-unknown` and `types-replaced`. RV9 takes types by PT2. To be written into its next draft |

## When it is done

Each rule PV1 to PV14 and PT1 to PT3 has a case that fails without it. The property graph and the Relational view give the same answer for a flag. Someone other than the builder checks the expected results.

None of this is done. [`check_values.py`](check_values.py) is a small model of the rules, on invented data, by the author of this text. It takes the statuses of relations from the reference evaluator. It does not run through the projection's files, and it does not cover disputed dates, lists, `asOf` or PT3 to PT5.

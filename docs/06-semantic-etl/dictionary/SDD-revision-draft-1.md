# Dictionary revision (draft 1)

Jan 2, 2027 · For Aaron's review · A proposal to the SemanticDataDictionary (SDD) project

The dictionary is where a person says what a source means. Today it refuses every contract of version 1.1, which our examples and the newer contracts use. This draft says what the dictionary service would have to change so that a first run, a monthly repeat and an honest record of doubts are possible.

**State.** A proposal. It governs nothing, asks nobody to build, and changes nothing in the SDD or nsc repositories. SDD's registrar decides what is taken in, and SDD assigns its own rule numbers. It answers gaps 17 to 21 of the [completeness pass](../alignment/completeness-pass.md), as the [review](../reviews/08-completeness.md) revised them. It rests on SDD service v1.0 at commit `aa7b6f9`. R-S numbers are SDD's, N numbers come from our [NSC revision](../source-contract/NSC-revision-draft-2.md), and A and B numbers from the [projection standard](../architecture/projection-standard-draft-4.md). MUST, SHOULD and MAY have their BCP 14 meanings.

## In short

| Question | Answer |
| --- | --- |
| What does a field that points into another contract become? | A reference that names the other contract and the entity. Its exact version is kept beside it, not inside it |
| Does a new monthly file ask the person again? | Only about what changed in meaning. If nothing did, one command saves the dictionary for the new file |
| Where does "this is only approximate" go? | On the mapping, by a person, and from there onto every claim |
| Where does "we left this out on purpose" go? | In a list of its own, with the reason. It is not the same as "not decided yet" |
| What if `N/A` is used as a key? | The contract says so, before records are identified. The dictionary cannot repair it, and refuses to pretend |
| Units? | A person links the source's text to a term. The graph still does not show a complete measurement |

## 1. Contracts of version 1.1 (gap 17)

- **SR1. Admit them.** R-S25 accepts `contractVersion` `1.0` and `1.1`, and `1.2` once NSC has it. This needs NSC's current validator as well: the copy SDD holds refuses 1.1 by itself. Work saved by v3.0.0 has to replay byte for byte on the old engine first, as CS-001 already says.
- **SR2. Two kinds of target.** In a reference, `target` is either an entity ID of this contract, as today, or `{contractId, entity}` for another one. Containment stays inside one contract. The prompt shows the same two members, plus the target's accepted class when it is known. Everything else R-S29 withholds stays withheld.
- **SR3. One format name.** R-S17 refuses a previous dictionary whose source has another `format`. If 1.1 became `nsc/1.1`, a source that moves from 1.0 to 1.1 would lose every acceptance. So the format is `nsc/1` for all of them, a stored `nsc/1.0` counts as equal, and `source` gets a separate member `contractVersion`.
- **SR4. What counts as a change.** The item hash of R-S31 gets these additions. A member that is absent adds nothing, so **no hash of a 1.0 contract changes**.

| Member of 1.1 | In the hash? | Why |
| --- | --- | --- |
| A target's contract ID and entity | Yes | Another target is another statement |
| The target contract's digest | **No** | It changes with every file. Today it would reopen the reference each month |
| `resolution`, `match`, `restates` | Yes | They change which thing a field points at, or what it repeats |
| `supertypes` | Yes, for the entity | It says what kind of thing the record is |
| A collection's `parent`, `normalization`, `contributes`, `locators` | Yes, for the entity | They change which records there are and where their values come from |
| `identity.assurance` | No. It goes in the identity snapshot (R-S33) | It is about the key, and a change is flagged there |
| An entity's own `source`, `discoveryStatus` | No | Labels and history |

- **SR5. The accepted class on the other side.** The commands MAY be given the target's contract and dictionary. The dictionary then records, in a new member `targets`, the contract ID, both digests and the accepted class of each entity used.
  - With a class on both sides, the range check of R-S35 covers the relation. Without one it is not checked, as for two local types today, and the flag `FL-TARGET-CLASS-UNKNOWN` says so.
  - When the target's accepted class later **changes**, the reference reopens. A new digest alone reopens nothing. SDD's own carry rule would miss this, because it looks for both types in one dictionary.
  - A target nobody had accepted before, and somebody has now, reopens nothing. The range check runs at the next save.
- **SR6. Readiness.** Without its target, a contract with an outside reference is valid but blocked (`NSC-X08`). SDD MAY still map it, since R-S25 does not ask for readiness. The Executor is where it stops.

## 2. Saving for the next file (gap 18, SDD's OS-11)

- **SR7. A save with no reply.** A new form of `accept` takes the new contract and the previous dictionary, and no checked reply. It applies R-S17 again in full. Every carried mapping keeps its acceptance byte for byte. The source details, the identity snapshot and `targets` are written fresh. A new member `lineage` names the previous dictionary by its digest, the act, who ran it and when.
  - The name in `lineage` is not an acceptance. So a scheduled job MAY run this command under its own name, and no person is needed when nothing changed. SDD asked for an explicit save, and running the command is one.
  - An ordinary `accept` with `--previous` writes `lineage` too.
- **SR8. When it refuses.**

| Situation | Result |
| --- | --- |
| An accepted mapping or an omission would reopen | `E-CARRY-REOPENED`, with every such key. Nothing is written. A person reviews those keys in the ordinary way |
| The contract and its targets are the same as before | `E-CARRY-NOTHING`. Otherwise the same content would get a second digest, and the graphs made from it a second name |
| Another source, format or term list | As R-S17, R-S32: nothing carries, so everything reopens |
| A new field | Saved, and listed as `open` |
| A field that is gone | Saved. Its mapping moves to `retired` with its last acceptance. Whether the run itself may go on is for [Intake](../intake/intake-and-repeat-extracts-draft-1.md), section 3 |

- **SR9. One new version, once.** These members need `sddVersion` 5. R-S24 refuses an older dictionary outright, which would throw away every acceptance. So version 5 MUST read version 4, with the new members at their empty values: `limitation` and `unit` are `null`, `omitted` and `targets` are `[]`, `lineage` is `null`.

## 3. Doubts and omissions (gap 19)

Both are decisions of a person. A model's reply MUST NOT contain them (R-S10).

- **SR10. Left out on purpose.** A third state beside accepted and open. `omitted` lists `{key, reason, itemSha256, acceptance}`, with a reason that is not empty. It needs no model reply, because nothing is being mapped.
  - Omitting an entity covers its own fields, also ones that appear later. A reference to it from elsewhere gives no relation and is reported.
  - An omission carries while its item hash and the contract ID are the same. A new term list does not reopen it, since it names no term.
  - A later acceptance of that key removes it from the list. The previous dictionary, named in `lineage`, still has it.
- **SR11. Accepted, with a limitation.** Every mapping gets `limitation`: `null` or a text. It says in what way the mapping is only approximate. The person sets it when accepting, or later on an accepted mapping without a new reply. Setting or removing it later is a new acceptance with its own name and time. It is part of the mapping, so it repeats with it and ends when the mapping is reopened.
- **SR12. Who has to read them.**

| Reader | Limitation | Omission |
| --- | --- | --- |
| Projector | In `trace.json`, on each row from that mapping. The place exists already | In `report.json`, once per field, as `omitted-by-decision` with the reason. There is no claim to attach it to |
| Entity resolution | A premise carries it, and the proof lists it. Whether a policy may refuse such a premise is for the next piece | Nothing. A missing key is missing |
| Relational view | `evidence.json` and the record of an edge name it. It does not change whether the edge is accepted | Nothing |
| Property graph | In the evidence of the value or edge | In the list of what was left out |

## 4. Texts that mean "no value" (gap 20)

A dictionary can say today that `N/A` means nothing (`nullEquivalents`). By then the Executor has already made one person out of everyone whose badge is `N/A`. So the statement has to be in the contract. **This section asks NSC for something, and SDD for one refusal.**

- **SR13. For NSC: `absence.texts`.** An optional member, for contracts of version 1.2:

```json
"absence": { "missing": "no-observation", "null": "no-value", "emptyString": "no-value", "emptyArray": "no-value",
             "texts": { "values": ["N/A", "-"], "means": "no-value" } }
```

  - A value is absent when its text in the source, or its text after the field's operations, equals one of `values` exactly. Both are needed. The first catches `n/a` before an operation changes it. The second catches `"N/A "` once the spaces are gone.
  - It is tested before defaults and other operations, as the other absence actions are (N24). So no default fills the gap, and no `lookup` or `parse-date` fails on it. For a list it is tested on each element.
  - `means` is `no-value` or `no-observation`. With the first, a second place that gives a real value is a disagreement. With the second it is not.
  - In a key, or in one part of a key, it leaves the record without an identifier. N3 then applies: the match is rejected with everything in it kept. Nobody is merged.
  - The source's text stays in the Executor's result, and the Projector writes it as written (A9). Nothing is removed.
  - A generator MAY suggest texts it finds often, and MUST NOT write them in. Whether `NA` is nothing or Namibia is for a person who knows the source.
- **SR14. References.** A reference declares its own texts. If the target's key has some that the reference lacks, the reference stays unresolved and is reported. That is not false, only less tidy, so the validator SHOULD warn and not refuse.
- **SR15. For SDD: one refusal.** `accept` MUST refuse `nullEquivalents` on a field that is part of its entity's key, or that supplies part of a reference (`match`), with `E-ACC-NULL-KEY`. The message says that the contract has to state it. Elsewhere `nullEquivalents` stays as it is. The Projector's stop `PRJ-06` (IN22) remains for dictionaries that were accepted before.

**Until NSC has this member, a source with such keys cannot be run.** Today's contract cannot express it: a `lookup` has to list every real key, and a text that `replace` turns into nothing is not treated as absent any more. The source has to be corrected at export, or wait.

**What it costs.** Records with no usable key are rejected, so they have no thing in the graph and appear only in the report. A source that needs them has to offer another key.

## 5. Units (gap 21)

- **SR16. Linking a unit.** An attribute mapping gets `unit`: `null`, or a list of `{text, term}`. `text` is the unit as the source writes it, compared exactly. `term` is a CCO unit such as `cco:ont00001477`, the kilogram, or `null` when the person says there is no fitting term. Only a person sets it, and only where the contract declares a unit (N31).
  - SDD's term list already contains these units, and permits none of them. It would permit an individual whose class is a kind of *Measurement Unit*, in this member only. The list needs each unit's class for that.
  - The unit is in the item hash already, because it is part of `value`.
- **SR17. Four answers, never mixed.** *Not declared*: the contract says nothing. *Unknown*: it declares a unit and this value has none (N31). *Not mapped*: there is a text, and nobody has linked it, or a person said that no term fits. *Mapped*.
- **SR18. What it changes downstream.** The Projector reports the term beside the text. It still writes no complete measurement (A28), because *uses measurement unit* in CCO begins at an *information bearing entity*, which our value nodes are not. Two numbers agree when their texts are the same, or when both are linked to the same term. So `kg` and `KG` can agree. `10 kg` and `22 lb` stay a conflict (B6), since nothing converts.

This part can wait until a source with measurements is used. The member should still go into version 5, so that no version 6 is needed for it.

## 6. What it looks like

Shortened. The existing members are left out.

```json
{
  "sddVersion": 5,
  "source": { "format": "nsc/1", "contractVersion": "1.1", "contractId": "nsc:example:shop" },
  "lineage": { "previousSddSha256": "eeea…", "act": "carry", "by": "The monthly run", "at": "2027-03-01T06:00:00Z" },
  "targets": [ { "contractId": "nsc:example:registry", "contractSha256": "41c0…", "sddSha256": "9b7e…",
                 "entities": [ { "key": "ent:party", "referentClass": "cco:ont00001180" } ] } ],
  "mappings": [ { "key": "att:party.name", "limitation": "The source mixes legal and trading names", "unit": null } ],
  "omitted": [ { "key": "att:party.mail", "reason": "Contact details are not needed", "itemSha256": "5d02…",
                 "acceptance": { "decision": "accepted", "by": "A person", "at": "2027-01-05T10:00:00Z" } } ]
}
```

## 7. In what order

1. **Admit 1.1, and move to CCO 2.2, in one release.** A new term list reopens every accepted mapping (R-S17). Done before the first real dictionaries are accepted, that costs nothing. Done after, each one is reviewed again. The same holds for the date types of R-S28.
2. **Version 5 in that same release**, with SR7 to SR11, so that what people accept first does not have to be converted.
3. **`absence.texts` in NSC 1.2**, before the first source that has such keys.
4. **Linking units**, when a source has measurements.

If SDD takes only one thing, it should be the first. Everything after the dictionary waits for it.

## Amendments

To texts of ours that are in force. They stay untouched until a Change Set is accepted.

| Text | Rule | Change |
| --- | --- | --- |
| Projection standard | A9, A11 | A text that the contract calls no value (SR13) is written as written and reported, as a null equivalent is |
| | A20, report codes | An omitted key gives no statement. New code `omitted-by-decision`, with the reason |
| | A28, B6 | The unit's term beside its text. Two numbers also agree when both units are linked to one term |
| | Trace | `limitation` comes from the mapping's member of that name |
| Executor specification, and its [result](../intake/executor-result-draft-1.md) | Absence | One more kind of absence, `declared-text`, with the source's text |
| NSC revision | N24, new | SR13 and SR14, and the warning. They belong in the same version as `value.unit` |
| ERS | Snapshot | A premise carries its mapping's limitation |

## What this does not do

- It does not decide which relations or classes are right. That stays with the person.
- It leaves four known limits of SDD: a relation between two things that are not records, a class that depends on a value, an act behind a reference, and a stretch of time. The Projector has to report what it cannot carry.
- It does not cover erasure. A limitation or reason is free text, and nobody should put a person's details in it.

## When it is done

SDD's own witnesses decide. At least these cases are needed, each with one thing changed:

| Case | Expected |
| --- | --- |
| The target renewed, and the target's class changed | Nothing reopens, and one reference reopens |
| A monthly file with no change, and with one renamed field | Saved with the old acceptances, and refused with that key |
| A version 4 dictionary with a version 1.1 contract of the same source | Everything carries |
| A limitation and an omission, through two saves | Both still there, and both readable from the graph's files |
| `N/A` in a key, in one part of a key, after cleaning, in a reference, and in one of two places | As SR13 and SR14 |
| A unit not declared, unknown, not mapped, mapped and in conflict | Five different results |

[`check_proposal.mjs`](check_proposal.mjs) has 41 checks. Run `node check_proposal.mjs DIR`, where `DIR` holds clones of SemanticDataDictionary and nsc.

- **Real code:** what SDD and NSC do today, the item hashes, and SDD's rule for what carries. For 1.1 it uses a temporary copy of SDD with a few lines changed.
- **Only small models:** the save, omissions, limitations, texts that mean no value, and units.
- **Not tested:** prompts and replies, the range check across contracts, reading a real version 4 dictionary, `E-ACC-NULL-KEY`, and every effect after the dictionary. One author wrote the rules and the checks.

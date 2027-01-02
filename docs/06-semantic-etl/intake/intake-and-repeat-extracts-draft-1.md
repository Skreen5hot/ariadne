# Intake and repeat extracts (draft 1)

Jan 2, 2027 · For Aaron's review

The same source comes back every month with a new file. This draft says what has to be known about a file, how last month's contract is used for it, what must stop a run, and whether old and new results may be used together.

**State.** A draft. It governs nothing until an accepted [Manifest](../scmp/config/manifest.jsonld) names it by its digest, and it gives no permission to build. It closes gaps 12, 13 and 14 of the [completeness pass](../alignment/completeness-pass.md). Gaps 15 and 16 are in [The Executor's result](executor-result-draft-1.md). Changes to texts in force are in [Amendments](#amendments), and those texts are untouched. MUST, SHOULD and MAY have their BCP 14 meanings.

## In short

| Question | Answer |
| --- | --- |
| A March export is opened in June. When was the source read? | In March. June is kept too, as the day it reached us |
| What if nobody knows when the export was taken? | The run record says so, and every rule takes the date that claims least |
| How does last month's contract fit this month's file? | A small function changes the file's digest and nothing that carries meaning |
| What stops a run nobody is watching? | Four signs that the source changed shape. Everything else goes on |
| May results from different versions be used together? | Within one result, no. Across extracts, yes, and the difference is stated |

## 1. The run record

One small file for each reading, given by whoever brings the file. Its form is in the [schema](run-record.schema.json).

```json
{"kind": "run-record", "version": "intake/draft-1", "contract": "9f2c…", "sourceSystem": "hr",
 "taken": {"at": "2027-03-01T06:00:00Z"}, "receivedAt": "2027-06-10T09:00:00Z", "namespace": "https://example.org/"}
```

- **IN1. `taken` is when the data left the source.** That is the reading time everywhere in the pipeline: `observedAt`, the age of a claim, and which answer is later. The date on a file is not proof of it, because copying can change it.
- **IN2. `receivedAt` is when the file reached us.** Only the cut-off uses it. "What did we have grounds to say on 1 April" cannot include a file that came in June, however old its contents are.
- **IN3. When `taken` is not known,** it is a range: `{"notBefore": …, "notAfter": …}`. `notBefore` may be `null`. `notAfter` is at the latest `receivedAt`. Each rule then uses the end that claims less:

| Use | End used |
| --- | --- |
| From when a claim counts | `notAfter` |
| Age, for a claim or value that can lapse | `notBefore`. If that is `null`, a claim that can lapse is *Undated*, and a value with a period counts as old |
| Which of two answers is later | Later only if its `notBefore` is after the other's `notAfter`. Otherwise both count, and a difference is a conflict |

- **IN4. One name for a source.** `sourceSystem` MUST equal the contract's `source.system`, followed by `/` and `source.instance` when the contract has one. Two installations of one product are thus two sources. If they copy each other, `sameOrigin` in the declaration says so.
- **IN5. "unknown" is not a name.** NSC-GEN writes it when nobody gives one. Two such sources would count as one. A run record for that contract is refused until a person names the system.

A run record that breaks IN1 to IN5 is refused with `INT-01`.

## 2. A contract for the next file

- **IN6. Renewing.** `renew(contract, files, time)` gives a new contract. It is a function without a service, and ships with the Executor. It MUST change only these:

| Member | Becomes |
| --- | --- |
| `source.artifacts[].sha256` and `name` | Those of the new file, for the artifact with the same ID |
| `provenance.generatedAt`, `contractSha256` | The caller's time, and the new digest |
| `provenance.inputs` | If absent, the files the contract had before. The `evidence` in the contract describes those, and not the new file |
| `provenance.acceptance` | Removed. Nobody has accepted this contract yet |
| Digest of a contract it refers to | The renewed one, when the caller gives it |

- **IN7. Everything else stays byte for byte,** the contract ID above all. Names of things depend on it. The result MUST pass the NSC validator as the old one did.
- **IN8. A change of shape is an edit, not a renewal.** When a column was renamed, a person or NSC-GEN changes the locator in the contract. The contract ID and the attribute's ID stay. SDD then asks again about that field alone, since its item hash covers the locator (R-S31).
- **IN9. No person is needed to renew.** What was accepted in the dictionary is carried by SDD's own rule (R-S17).

**Found while writing this.** SDD's item hash covers the whole `value` of a reference, and that holds the digest of the contract it points to. So renewing the target reopens every mapping that refers to it, every month, although nothing about its meaning changed. The dictionary proposal, the next piece, should leave that digest out of the hash and keep the contract ID.

## 3. What must stop a repeat run

A renewed contract can run perfectly and read nothing. So the new result is compared with the last one of the same contract ID. The comparison is a function of two results and needs no service.

- **IN10. Four signs hold the run.** A hold means that the result is kept and no claims are made from it.

| Code | Sign | Usual cause |
| --- | --- | --- |
| `column-gone` | A field was present in at least one match before, and now in none, although there are matches | A renamed or dropped column |
| `all-misfit` | A field had accepted values, and now everything written there is a misfit | A new date or number format |
| `nothing-found` | An entity had matches, and now has none | A moved list, or an empty export |
| `no-common-record` | An entity had at least five records before and has at least five now, and none is the same | Keys written in a new way, such as `7` for `007`. Everything would become a new thing |

  "Present" means that the place exists. A column that is there and empty holds nothing up, because a source may well stop filling it.
- **IN11. The first time,** there is nothing to compare with. Then a CSV column that the contract reads and the header lacks is `column-gone`, and the other three are not used.
- **IN12. A person releases a hold,** by name, with the time, the reason and the digest of the result. It is released for that result alone. The next run compares with the released one, so the same question does not come back.
- **IN13. Warnings do not hold.** Content that no locator reads is named already (NSC-E08). When one column is gone and another is new, the report names both side by side. It never decides that they are the same.
- **IN14. Chain of custody.** The manifest of the projection names the digest of the comparison. Without one it says `null`, and the Relational view reports the reading as `intake-unchecked`. So each service still runs alone, and nobody is misled.

The limit of five in `no-common-record` is my choice. In a smaller list, a complete change of records is ordinary.

## 4. Old results with new ones

Three texts say that results from different versions of NSC, or of Unicode, are never mixed. Every ruling on history says that earlier claims stay in use. Both are right, about different things:

- **IN15. Within one result, never.** One run follows one NSC text and one Unicode version. A target in another contract counts only when its result followed the same NSC text, and the same Unicode version where that matters (IN16). Otherwise its references stay unresolved, and the finding says why.
- **IN16. Unicode matters only where it is used.** A result says `unicodeDependent: true` when its contract uses `uppercase`, `lowercase` or a pattern with `\p` or `\P`. All other contracts give the same result under any version, so for them a browser update changes nothing.
- **IN17. Across extracts, results are used together.** Each claim says what one source said on one day. A newer version does not make it untrue. The risk is narrow: a key could be written differently, and one thing would then have two names. Nothing false is joined by that.
- **IN18. Run the old file again when a version changes.** The original files are kept, so this needs nobody's judgment.
  - If everything but the versions is the same, the old result stands, and the manifest of the next reading needs no note.
  - If something differs, the new result counts for that extract and the old one stays as history. This is the existing rule of one graph for each extract (PDM-01 §5.8).
- **IN19. Until then, say so.** When readings in use follow different NSC texts, or depend on different Unicode versions, the Relational view and the property graph report `versions-differ` with the readings. They do not refuse.

Rerunning everything at each browser update would also be safe, and would be needed almost never. Refusing would be worse than either: an update would silently remove all history from the view.

## Amendments

These take effect only through a Change Set.

| Text | Where | New wording |
| --- | --- | --- |
| Architecture | Rule 1, last sentence | "A result names its Unicode version. Versions are never mixed in one result. Across extracts, IN15 to IN19 apply" |
| Architecture | Each new extract, steps 2 and 5, and the last paragraph | The tool for step 2 is IN6. After step 2: compare the result with the last one (IN10) |
| Architecture | Projector, "Takes in" | The run record also has the day of receipt, and the comparison is added |
| Executor | E23, last sentence | "within one result, and IN15 applies to targets". The result states `unicodeDependent` |
| Executor | E26 | Add the condition of IN15 |
| NSC revision (proposal) | N10, last sentence | "within one result" in place of "compared or combined" |
| Projection standard | Inputs, run record | The form of section 1. A run record that breaks it is `PRJ-01`. A held result that nobody released is a new code, `PRJ-05` |
| Projection standard | Manifest | Add `taken`, `receivedAt`, the NSC text, the Unicode version, `unicodeDependent`, and the digest of the comparison or `null`. `readAt` stays as the day from which the claims count |
| PDM-01 | §5.1, §5.8 | `observedAt` is the time taken. Add `receivedAt`. "The cut-off always uses the day of receipt". A range is read as in IN3. New amendment PDM-A34 |
| Relational view, draft 1 | RV2, report | The cut-off uses `receivedAt`. Add `versions-differ` and `intake-unchecked` |
| Plain values, draft 1 | PV2, PV3, PV5 | The cut-off uses the day of receipt. For a range, IN3 decides what is later and what is old |

## When it is done

Each rule has a case that fails without it. A renewed contract passes the NSC validator, and SDD carries its mappings. Someone other than the builder checks the expected results.

None of this is done. [`check_intake.py`](check_intake.py) is a small model with invented data, by the author of this text. It covers IN3 to IN7, IN10 to IN13 and IN16. It does not run SDD.

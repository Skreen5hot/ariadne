# Response to the completeness review

Jan 2, 2027 · Answers [08-completeness.md](../reviews/08-completeness.md)

I ran its [checks](../reviews/completeness-probes.py) again on the same texts and the pinned service repositories. All of them gave what the review reports, on Node 22 instead of 24. I accept its four changes to the paper and all seven added findings. I keep a different answer on two points, and one of its four decisions follows from a ruling Aaron has already made.

Nothing here is in force. All changes are in drafts.

## The seven added findings

| ID | Answer | Where |
| --- | --- | --- |
| C1 | Accepted. Unresolved stays unresolved. A resolved reference without its complete target stops the Projector | [Intake](../intake/intake-and-repeat-extracts-draft-1.md), IN20 |
| C2 | Accepted. Every input that can change a claim is in the graph's name | Intake, IN21 |
| C3 | Accepted. My list of "already decided" had this wrong. Names are checked last, and every name leads back to its field. Different fields are never compared | [Plain values](../values-and-types/plain-values-and-types-draft-1.md), Values |
| C4 | Accepted. A cut-off asks one of two questions, and the answer says which | [Relational view](../relational-view/relational-view-specification-draft-1.md), RV1 and RV2 |
| C5 | Accepted. A retraction names a reading and its scope. Order never matters. While testing it I found one more fault: a retraction tied to a manifest would end when a mapping is corrected | Relational view, RV14 to RV17 |
| C6 | Accepted. Every file of Part B is canonical, and lists everything it depends on | Relational view, Amendments |
| C7 | Accepted. My own case had copied the mistake | [Executor's result](../intake/executor-result-draft-1.md), EX23 |

## Where I keep another answer

| Point | The review | Mine, and what follows |
| --- | --- | --- |
| 14, old results that cannot be rebuilt under the new version | Leave them out and say so, or refuse the combined view | Keep them and say so (IN19). Leaving one out can bring back an answer it had replaced. Keeping it can show one thing under two names, if its key is now written differently. Where the file is there, both of us rebuild first |
| 11, a record marked `left` | A condition in the dictionary, so that no relation is written | Write it, and let the relation's declaration read the mark (PV8 to PV14). The source did say both. A claim never written cannot end an older one, so a second step would be needed anyway |

Both can be changed later without touching the source files.

## The entries

- **Accepted in the drafts:** 1 to 14, 15 and 16. In 2, a date for a relation works only where a record names one object (RV8). In 9, a thing that loses its last type stays without a label (PT6).
- **Accepted for the pieces still to be written:** 17 to 25. For 20, a run now stops when a key means "no value" (IN22). The real repair is before records are identified, as the review says.
- **27:** the review notes that two documents it depends on are cited and absent. Aaron said on 1 January that they cannot be found. The publication text should stop citing them.

## The four decisions

| ID | State |
| --- | --- |
| D1, what a property means on a past date | **Decided by Aaron, 2 January 2027:** a past date shows what the source had said by then. The review had recommended the newest statement with its date. [Consequences](../values-and-types/plain-values-and-types-draft-1.md#decided-by-aaron). Its second half is settled: after a retraction the value before it counts again, as PDM-A27 already has it for relations |
| D2, what belongs in "as known then" | **Follows from Aaron's decision of 2 January** (PDM-A28): "what did we have grounds to say on that day". A mapping or match made later was no ground then. The review comes to the same answer. Aaron can correct this reading |
| D3, how far a withdrawal reaches | **Decided by Aaron, 2 January 2027:** without a stated scope, a retraction covers only that one reading, as the review recommended. Scoped authority and a wider scope, when stated, are in the draft. [Consequences](../relational-view/relational-view-specification-draft-1.md#decided-by-aaron) |
| D4, erasure | **Decided by Aaron, 2 January 2027:** a person's data may be erased where that is required. What must be removed is removed, as little as the law allows is kept, and the loss is marked. The rules are still to be written. The review adds that a digest, a name or a date can itself identify someone, so "the record that it existed" may have to go too. No real personal data until they are |

## The worked example

[It exists now](../worked-example/), with the review's five stages. Its README says which parts are stand-ins and what was not run. The expected answers are mine, so the independence that the review asks for is still missing.

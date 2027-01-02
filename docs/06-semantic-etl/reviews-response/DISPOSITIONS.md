# What was done about the review

Jan 2, 2027 · *The revised specifications came into force the same day with [CS-003](../scmp/config/changes/CS-003/README.md), which settles the six entries marked For CS-003.*

The [review](../reviews/README.md) has 84 entries. Each one is answered here, and the review's own files are unchanged. "Done" means the text is written. No service has been built or tested.

| Outcome | Entries | Meaning |
| --- | --- | --- |
| Done | 37 | The draft now has it |
| Done differently | 3 | The problem is fixed in another way than proposed |
| Kept as it was | 17 | The review agreed with the draft, or asked for no change |
| Edit written for its owner | 18 | The text is ready. It belongs to a specification outside our drafts, which was not changed |
| For CS-003 | 6 | Belongs to the next Change Set |
| Open | 3 | Nobody can close it with a text now |
| **Total** | **84** | |

## Two places where the drafts differ from the review

Both are written in the drafts the way I recommend. Aaron decided both that way on 2 January 2027.

### 1. Asking about a past date

**Decided by Aaron on 2 January 2027: two answers.**

REL-08. Lee's badge record is read on 5 January and says that Lee is on the Atlas team. One source is not enough here. On 10 March a second source is read, and it says that Lee has been on the team since January. Was Lee on the team on 1 February?

| | What you get | What it costs |
| --- | --- | --- |
| **Two answers (chosen, in the draft)** | "As we know today": yes. "As we knew on 1 February": no. The caller chooses by giving a cut-off | Someone who forgets the cut-off gets today's knowledge, and could take it for what was known then. Every output states which one it is |
| **One answer (the review)** | No. Evidence counts only from the day it was read | A late report never corrects the past. Lee's January and February stay empty for good, although both sources now agree. A trusted source would still fill in the past and a confirming one would not |

For a question about today, both give the same answer. For a moral person, this is the difference between "what was true" and "what could I have known when I acted". It needs both.

### 2. Matching on a key that has no dates

**Decided by Aaron on 2 January 2027: allowed when a policy names the key.**

ERS-16. Two systems both hold badge number 4471, and neither says from when to when it was valid. Is it one person?

| | What you get | What it costs |
| --- | --- | --- |
| **Allowed when a policy names the key (chosen, in the draft)** | One person, and the match is marked "validity not checked". A later contradiction undoes it | If badge 4471 was given to someone new, two people are treated as one until something contradicts it |
| **Only when someone vouches that the key is never reassigned (the review)** | Two people until then. Hardly any false matches from reused keys | A source without dates cannot match on email or badge until a person has vouched for that key. Correct matches are missed, with nothing to show for it |

You ruled on 31 December that shared keys are valid and may be proven false later. The draft follows that. The strict form is safer where a false match does harm, and a policy can still choose it for a given key.

## Every entry

### 1. Scope and small edits

| Entry | Outcome | What was done |
| --- | --- | --- |
| S-01 | Edit written for its owner | Slice 1 is untouched. The amendment covers future specification work only. [Small edits](../alignment/small-edits.md) |
| S-02 | Edit written for its owner | Trim, then lowercase, and only for CSV boolean columns. Small edits, NSC-GEN 1 |
| S-03 | Edit written for its owner | Padded numbers stay text, and the original file is passed in. Small edits, BIBSS 1 and 2 |
| S-04 | Edit written for its owner | A notice when an ID comes from a digest, and one name for each system. Small edits, NSC-GEN 2 and 3 |
| S-05 | Edit written for its owner | Replay of saved work comes first. CS-001 is not used. The repair itself is open, and is needed for every 1.1 contract |
| S-06 | Edit written for its owner | Date kinds get their XSD types. Whether a `uri` is typed or plain text is put to SDD as a question |
| S-07 | Edit written for its owner | The order of the steps is as the review has it. Nothing is retired before its replacement has passed the named cases |
| S-08 | Edit written for its owner | Two lists: what each graph was made from, and which graphs are in use. Small edits, EPS |

### 2. Relationships

| Entry | Outcome | What was done |
| --- | --- | --- |
| REL-01 | Kept as it was | An old claim still confirms, and one current claim is needed |
| REL-02 | Kept as it was | First identifier by code point, with the whole group listed |
| REL-03 | Done | A replaced answer does not come back. PDM-A27, T91 |
| REL-04 | Kept as it was | Silence ends nothing |
| REL-05 | Done | A match put together only from untrusted sources is not enough. RPM-A22, T94 |
| REL-06 | Done | Two buyers on one day are contested. RPM-A23, T93 |
| REL-07 | For CS-003 | PRA-C1 names the date, the identity view and the cut-off. PRA-01 is frozen, so the paragraph waits for approval |
| REL-08 | Done differently | Aaron decided on 2 January 2027: two answers, as known now and as known then. The review proposed only the second. PDM-A28, T92. See [below](#1-asking-about-a-past-date) |
| REL-09 | Done | Aaron decided on 2 January 2027: overlapping groups are one witness. PDM-A29, T95 |
| REL-10 | Done | A departure before a start that is still to come leaves that start alone. PDM-A31, T96 |
| REL-11 | Done | Aaron decided on 2 January 2027: a departure stands until corrected. PDM-A31, T97 |
| REL-12 | Done | Reading time and the source's own date are separate, and conflicting dates give none. T98, T99 |
| REL-13 | Edit written for its owner | For the ETL profile only. SHML point 1 |
| REL-14 | Edit written for its owner | A status code is what the source reports, not a quality. SHML point 2 |
| REL-15 | Edit written for its owner | Two rules: refresh on any retraction, withdraw on loss of the last support. SHML point 3 |
| REL-16 | Edit written for its owner | One identifier computed from all three parts. SHML point 4 |
| REL-17 | Edit written for its owner | Named graphs only with the equivalent structures. It is now called a change of rule. SHML point 5 |
| REL-18 | Edit written for its owner | The act and its record are told apart, and the class stays open. SHML point 6 |
| REL-19 | Edit written for its owner | An index of assertions, by digest, and a conflict list that is always present. SHML point 7. The projection standard (B9, B14) and its example already do this |
| REL-20 | Edit written for its owner | One role for each reference. SHML point 8 |
| REL-21 | Edit written for its owner | Only entity resolution joins things. SHML point 9 |
| REL-22 | Edit written for its owner | The direction of *designated by* is stated and needs its own test. SHML, CCO 2.2 |

### 3. Contract and Executor

| Entry | Outcome | What was done |
| --- | --- | --- |
| EX-01 | Done | Misfits stay. The two exceptions, keys and collisions under `error`, are stated. N2, N3, E12, E13 |
| EX-02 | Done | Absence actions, gaps in lists and which comes first. N24, E18, E25 |
| EX-03 | Done | A default cannot identify, link or give a unit. N32. **Cost:** a contract that fills a blank key with a default now gets rejected rows instead of one shared record |
| EX-04 | Done | Source text, value before a failure, and accepted value are separate. Ambiguous dates are misfits. N9, N18, N33 |
| EX-05 | Done | Three outcomes, a severity for each code, one result schema. E21, E24 |
| EX-06 | Done | A unit for each observation, and `unknown` is not `not declared`. N31, E20 |
| EX-07 | Done | Exact pins, and the target's result. N34, N35, E26 |
| EX-08 | Done | Order of refusals, dialect, and a limit on exponents. E28, N6, N28 |

### 4. Projection

| Entry | Outcome | What was done |
| --- | --- | --- |
| PR-01 | Done | Pairing is by the contract's computed digest. The example now has `840fb57d…`, the review's value |
| PR-02 | Done | Both ends need an accepted type, and keys are never read for meaning. A19, A30. A real format 4 dictionary is still untested |
| PR-03 | Done | Empty text, absent, supplied, changed and raw values are told apart. A8, A9, A11, A29. The missing sensor of R-005 is reported |
| PR-04 | Done | Each value in a list has its own node and position. A23 |
| PR-05 | Done | Names stay tied to the extract, and C7 compares facts, not names |
| PR-06 | Done | Latest value for each source and field, a tie counts both, and a unit is never hidden. B4 to B6, A28 |
| PR-07 | Done differently | `12.50` is shown, and counts are labelled. The rule is changed to the first spelling in code-point order. The review proposed record order, which could change the shown spelling when an unrelated row is added |
| PR-08 | Done | Each edge names an assertion with the digest of its reading, and both outputs use one identity view. B1, B7, B9, B14 |
| PR-09 | Kept as it was | The design stays. The standard lists what the evidence does not cover, and earlier texts stay until those cases pass |

### 5. Entity resolution

| Entry | Outcome | What was done |
| --- | --- | --- |
| ERS-01 | Kept as it was | Each determination already names its policy and snapshot. Each view is now pinned by digest. §4.6 |
| ERS-02 | Done | One primary reason for a pair of components. R-50, F-33 |
| ERS-03 | Kept as it was | Proof works without scoring |
| ERS-04 | Done | DISTINCT waits for the required checks. R-18, R-49, F-34 |
| ERS-05 | Kept as it was | The named fixtures stay required |
| ERS-06 | Done | Consumers state the view they used, and two products are combined only when it is the same. §4.6 |
| ERS-07 | Kept as it was | A contradicted group stays unmerged as a whole |
| ERS-08 | Open | The namespace stays an example. Its owner is open item OI-6 |
| ERS-09 | Done | F-19 compares bytes in every output file. No service exists to test |
| ERS-10 | Kept as it was | Three equal tiers, and missing history carries no weight |
| ERS-11 | Kept as it was | Qualitative acceptance stays off by default |
| ERS-12 | Kept as it was | Source mapping stays outside |
| ERS-13 | Kept as it was | Closure still needs authority and complete checks |
| ERS-14 | Done | Clusters are read first. Only a pair covered by none of the three lists was not evaluated. §4.6 |
| ERS-15 | Kept as it was | Rules stay pinned by version. OI-1 stays open |
| ERS-16 | Done differently | Aaron decided on 2 January 2027: a policy that names the key may admit it without dates, and the match is marked. R-80, F-35. See [below](#2-matching-on-a-key-that-has-no-dates) |
| ERS-17 | Done | Unrounded comparison, 253 pairs for 0.985, and no score from an empty audit. A.2, A.6 |
| ERS-18 | Done | A key below the floor does not contest an exclusion. R-68, F-36 |
| ERS-19 | Kept as it was | Uniqueness alone is no ground for DISTINCT |
| ERS-20 | Kept as it was | Aaron's ruling that an Agent can match a Person. Checking other pairs belongs with OI-1 |
| ERS-21 | Done | Retractions arrive as their own file and are never evidence. R-78 |
| ERS-22 | Kept as it was | The review withdrew it |
| ERS-23 | Done | A fixed way from the projection's files to a snapshot, with refusals. R-71, R-77. The example now states its layer |
| ERS-24 | Done | Split nodes leave first, and the cluster key has exact bytes. R-79 |

### 6. Architecture and boundaries

| Entry | Outcome | What was done |
| --- | --- | --- |
| AR-01 | Done | [Each new extract](../architecture/pipeline-architecture-draft-2.md#each-new-extract) has its own contract. SDD's support is still missing |
| AR-02 | Done | Inputs, diagram and roles follow the specifications. The correction to NSC §13.7 is in the small edits |
| AR-03 | Done | One set of inputs for one answer, and three times kept apart |
| AR-04 | Done | The architecture claims no fit with the two missing documents. What SPW-PUB should take in is in the small edits |
| AR-05 | Done | Draft numbers are corrected here. The two lines in `spec-index.md` are written as a proposal, because that index is outside this directory |
| AR-06 | Kept as it was | The five uploads stay out of the public repository |
| AR-07 | Open | Needs running services. The rules for it are E23, A17 and ERS R-77 |

### 7. Verification

| Entry | Outcome | What was done |
| --- | --- | --- |
| QA-01 | For CS-003 | The project folder holds the authoritative Manifest, and ariadne holds a copy. The README says so, and CS-003 should record it |
| QA-02 | For CS-003 | CS-002 stays in force. The inventory is computed after Aaron's review |
| QA-03 | For CS-003 | Each dependency whose digest changes is assessed again |
| QA-04 | For CS-003 | CS-003 has to say which checks apply to ariadne and EPS |
| QA-05 | For CS-003 | A separate record of the semantic review, on one frozen candidate |
| QA-06 | Open | Not part of this pipeline. It belongs to the owner of E-PC |

## What was checked

On 2 January 2027: 99 of 99 relationship fixtures; the original 45, unmodified; 13 of the review's 14 relationship evaluations, the other being REL-08 above; 10 of 10 handover checks; the checks beside the NSC revision and the entity resolution draft; and the projection example, which gives the same bytes when run again.

Not checked: a real accepted dictionary, a second query engine on the changed query, the reasoner on the new example files (its statements are the same), browser against Node.js, and any service.

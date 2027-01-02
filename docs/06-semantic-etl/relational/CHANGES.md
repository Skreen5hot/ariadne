# Relational drafts: what changed

## Draft 3, 2 January 2027

The [review](../reviews/02-relationship-rules.md) tried seven new situations. The draft 2 evaluator gave an answer the review disagreed with in each. All seven are settled, with nine new fixtures (T91 to T99). Each new fixture was also run on the draft 2 evaluator: eight fail there. T93 passes there, because its fix is in a query that is kept with the fixtures.

| Case | Draft 2 | Draft 3 | Where |
| --- | --- | --- | --- |
| A. A manager's replacement ends | The former manager came back | Nobody, until someone says so | PDM-A27, T91 |
| B. A second source reports in March that something began in January | Shown for February | Two questions, two answers: yes as known now, no as known in February. This differs from the review. Aaron's decision | PDM-A28, T92 |
| C. Two buyers on one day | Two owners | Both contested | RPM-A23, T93 |
| D. Old claims, and a match put together from two untrusted sources | Shown | Not shown | RPM-A22, T94 |
| E. Sources that share an origin through a third | Depended on the order of a list | One witness. Aaron's decision | PDM-A29, T95 |
| F. A departure before a start that is still to come | Cancelled the start | Changes nothing | PDM-A31, T96 |
| G. A departure recorded more than 180 days ago | Expired, and the person was back | Stands until corrected. Aaron's decision | PDM-A31, T97 |

Also new: the source's own observation date is kept apart from the reading date (T98), places that disagree about a start give none (T99), and a source that lists someone again after a recorded departure, with no new start, makes the two contested (T97). PRA-C1, the one paragraph proposed for the frozen PRA-01, now names the cut-off as well.

Checks on 2 January 2027: 99 of 99 fixtures, 10 of 10 in `check_handover.py`, `check_docs.py` clean, the original 45 fixtures pass unmodified, and the review's own 14 evaluations agree except the one in case B. Not run again: the second query engine, and removing one fix at a time.

# Draft 2: what changed

PRA-01, PDM-01 and RPM-01, with the reference evaluator and its fixtures · 31 December 2026, revised 1 January 2027 · Draft for Aaron's review

The originals at the top level of the project folder are unchanged. Wording was kept wherever no fix applies.

## Revised 1 January 2027

Aaron: "Keep the claim it is part of the history , even the contradiction only updates resolved claim the history should remain in tack. Think chain of custody".

The drafts now read this as: absence from a later extract changes nothing, and no claim is ever removed or altered. The earlier rule, that a claim missing from a newer complete extract loses its support, is gone from PDM-01, RPM-01 and the evaluator, together with the declaration that an extract is complete. T49, T50, T51 and T53 were rewritten, and T87 is new.

One consequence to know about: someone HR silently drops from its file stays a current member if HR is declared closed-world, until an ending event, a contradiction or a rejection. For any other source the claim lapses with the period.

## Result

- Four of the five gaps from the architecture review are closed. The fifth, a new extract not replacing the old one, is settled by Aaron's answer: it should not. The four about behavior were reproduced on the original evaluator first.
- Eighteen further gaps were found and closed, and one more was closed without a change (decision 4).
- 90 fixtures pass: your 45 and 45 new ones. Your original fixture file also passes unmodified against the new evaluator.
- Each new amendment is listed in the register of its document, with the earlier behavior and the test that covers it.

## Aligned with the other specifications, 1 January 2027

PDM-A23 to PDM-A26 and RPM-A21 connect these documents to the projection standard, SHML and the entity resolution draft. The comparison and its reasons are in [the relationship layer alignment](../alignment/relationship-layer-alignment.md). Three fixtures (T88 to T90) and `check_handover.py` are new.

## The six decisions

All six are settled. You decided the first; your specifications and rulings answered the others.

| # | Question | Answer | What settles it |
| --- | --- | --- | --- |
| 1 | When do two sources corroborate a claim? | When neither source copies the other and nothing contradicts either claim, however old it is (PDM-A16). The edge still needs one claim that is current | Your choice of 1 January: "Yes, unless something contradicts it" |
| 2 | When two matched nodes support one relation, how is the edge written? | One edge, on the first of the matched source nodes (PDM-A18) | Your decision of 31 December that matched things are one node in the property graph |
| 3 | Does a source's newer answer replace its older one, where only one answer is possible? | Yes, with no end date (PDM-A19) | Your answer of 1 January: a contradiction updates the resolved claim, and the history stays |
| 4 | Do claims from a closed-world source ever go stale? | No, as you first wrote it (T12). My recommendation to change that is withdrawn | The same answer: only a contradiction changes what is concluded |
| 5 | Must the data behind a derived relation come from an accepted source? | Yes, and so must evidence that a relation ended (RPM-A15) | PDM-R8, from your Version 2.1: the policy decides "for asserted and derived assertions alike" |
| 6 | If a good is bought again and nothing shows the first owner disposed of it, who owns it? | Neither is shown as owner; both are Contested (RPM-A19) | NSC I-13 and SHML C-18: no tool picks a winner |

PRA-C1 needs your approval, because PRA-01 is frozen. It will be part of the next Change Set. It adds one paragraph to Section 4.1: an operational view names its evaluation date and its identity view.

## Gaps from the architecture review

| Gap | Original behavior | Now | Tests |
| --- | --- | --- | --- |
| Two sources with different IDs cannot agree | One membership under two sets of IDs: no edge. One manager with two IDs: Contested | Judged through a named identity view, as defined in the entity resolution draft, Section 4.6 | T46 to T48, T84, T85 |
| A new extract does not replace the old one | In March's file and absent from September's: still a member | Unchanged, by Aaron's answer. The text now says so | T49 to T51, T53, T87 |
| Buying something back can lose ownership | Lost or kept, depending on processing order | Same answer in every order | T72 |
| Derived relations hold too early | An August purchase gave ownership in January | Not before it began, for every kind of relation | T59 |
| Types have no admission rule | Not covered | Limit stated. A type is part of the grounding and is admitted with it | T55 |

## Further gaps found

| Gap | Original behavior | Tests |
| --- | --- | --- |
| Admission could be bypassed through a rule | The evaluator had no source for grounding data, so every match of a sufficient rule was Accepted | T54, T57 |
| A claim could support itself | A rejected membership kept its edge through the role it had entailed | T58 |
| Derived relations never lapsed | No date was kept for grounding data | T64 |
| Corroboration survived its corroborator | Still Accepted after the other claim was rejected | T56 |
| Contradicted claims still corroborated | An old claim kept counting after the person had left, or after its source gave another answer | T90 |
| One source corroborated itself | Two readings of one HR system counted as two sources | T52 |
| Contests never cleared, and an ordinary change of manager caused one | Both managers Contested, even after one was rejected | T77, T79 |
| Asserted relations ignored ending events | A leaving act had no effect on the HR claim | T68, T69 |
| One role's end closed another's membership | Membership ended while a second role was live | T70 |
| Advance end dates took effect at once | Employment ending in 2027 had no edge in 2026 | T60 |
| Past dates got different answers once an end was known | No edge for June after September's end was recorded | T61 |
| A corrected end date was ignored | The first date stayed | T62 |
| Retracted evidence left event relations standing | `purchased from` stayed current with no purchase on record | T65 |
| A policy with no period meant forever | A 2001 location was current in 2026 | T63 |
| Transitive rules stopped at two hops | A chain of four gave only two of its four hops | T80, T81 |
| Rules cited the wrong thing | The middle place was cited, not the two assertions | T80, T86 |
| The later buyer kept an edge while the earlier one was Contested | One side of the same conflict was accepted | T74 |
| Same-day purchase and resale gave two owners | Both owned the good | T75 |

The printed CONSTRUCT rules also could not return the supports RPM-R1 requires, and differed from the queries executed. RPM-01 now prints the executed queries. In PDM-01, Section 3.1 was headed "process-grounded" although PDM-A11 had reclassified its example, and the list of presumptions lacked one that T39 uses. Both are corrected.

## Checks

| Check | Result |
| --- | --- |
| New fixtures on the new evaluator | 90 of 90 pass |
| The projection example handed over to the evaluator | 9 of 9 pass (`check_handover.py`) |
| Original fixture file, unmodified, on the new evaluator | 45 of 45 pass |
| Remove one fix at a time and rerun | 20 removals tried; each made at least one fixture fail |
| Every query run a second time in Oxigraph, the engine tried for the Relational view | 2,330 queries, no differences |
| Printed rules against executed rules, and cited tests against existing ones | They agree (`check_docs.py`) |

Run them with `python3 pra_semantic_fixtures.py`, `python3 check_docs.py` and `python3 check_handover.py`. They need Python and rdflib.

## Limits

- The evaluator is a Python reference for the meaning. The Relational view service must run in a browser and in Node.js, and still has to be written against these fixtures.
- Claude wrote both the fixes and their fixtures, so a shared misreading would pass. An independent implementation would be the stronger check.
- All data are invented and small. Nothing was run on real extracts.
- The identity view is given to the fixtures as pairs. The entity resolution file itself has not been read by this evaluator.
- The CCO and BFO statements were not checked again.

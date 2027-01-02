# Relationship rules · Items 4–8

Preliminary document review of [the six decisions](../relational/CHANGES.md#the-six-decisions) and [SHML proposals](../relational/SHML-proposed-changes.md). These are paper cases for confirmation. No service tests or approvals are recorded.

## Item 4 · Decisions

1. Preserve Aaron’s corroboration ruling. Apply [PDM §5.4](../relational/PDM-01-draft-2.md#54-corroboration) independently to each evaluation date.
2. Support one edge per matched relation. Reverse file order and require the same representative and both evidence paths. A split must restore the original source assignments.
3. Support replacement for a single-valued predicate within one source. Replaying an older answer must not displace a newer answer. Check equal timestamps separately.
4. Confirm explicitly that a closed-world source has no age cutoff. Silence and indefinite freshness are separate policy choices.
5. Support applying admission policy to derivations and endings. An unaccepted departure must remain visible as evidence without silently ending membership.
6. Support contesting both ownership claims when purchases conflict and disposal is unknown. Preserve both purchases and emit no owner edge.

## Items 5–7 · Membership walkthrough

Assume two independent sources, corroboration required, no alternative support and a fixed identity view. Start each case separately.

| Evidence at evaluation | Expected membership |
|---|---|
| Two agreeing claims, both lapsed | No edge |
| One lapsed and one current, both uncontradicted | One edge |
| Retract the lapsed claim in the previous case | Remaining claim lacks corroboration |
| Two systems copy one register | One origin cannot corroborate itself |
| A directly trusted closed-world register silently omits a member | Membership continues under proposed interpretation |
| An accepted departure ends that sole membership | No edge from the effective end onward |

Recommend confirming the current-support condition separately from indefinite freshness. Approve PRA-C1 only through CS-003. Record the evaluation date and identity view so earlier results can be reconstructed.

## Item 8 · SHML

| Point | Recommendation and check |
|---|---|
| 1 · C-05 | Allow declared field properties. Identical literals from different identifier schemes remain distinguishable. |
| 2 · C-03 | Keep a recorded status code as information. Require an accepted mapping before asserting a quality. |
| 3 · C-01 | Limit withdrawal to the operational edge. Verify another eligible claim can sustain it and all original events survive. |
| 4 · C-16 | Permit composite scope. Pin all three versions together so one changed declaration invalidates stale outputs. |
| 5 | Require RDF and property graph examples to preserve the same evidence paths. |
| 6 | Distinguish the act from its record and leave the act’s classification open. |
| 7 | Check repeatability with a fixed caller timestamp and a resolvable provenance manifest. |
| 8 | End one of two roles and verify the other survives. |
| 9 | Reserve matching for entity resolution. A shared identifier must not merge nodes independently. |

Before sign-off compare these proposals directly with the original SHML and frozen texts, verify ontology terms and run independent fixtures.

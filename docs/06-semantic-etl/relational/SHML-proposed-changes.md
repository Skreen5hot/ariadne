# SHML v3.3: proposed changes

Jan 1, 2027, revised Jan 2, 2027 after [the review](../reviews/02-relationship-rules.md#item-8--check-all-nine-shml-points)

**State.** Once the accepted [Manifest](../scmp/config/manifest.jsonld) names this file by its digest, these changes apply to the Semantic ETL pipeline, and to nothing else. Until then they are proposals. They can later go into SHML itself, in its own next version.

SHML v3.3 stays the pattern for keeping assertions apart from edges. This list is what it needs so that the pipeline's other specifications can conform to it. [The original](../../03-specifications/SHML-v3_3.md) is not edited. The comparison behind the list is in [the relationship layer alignment](../alignment/relationship-layer-alignment.md).

## Changes of rule

| # | Where | Now | Proposed | Why |
| --- | --- | --- | --- | --- |
| 1 | C-05, §7.3 | `is tokenized by` MUST be used for literal values on ICE and Quality instances | Add, for the Semantic ETL profile only: it MUST be used, **or** a declared property for the source field, which also says which field stated the value | One property for every value loses the field. Entity resolution needs the field to know which identifier scheme a value belongs to (ERS §4.5). The Graph Pattern Standard settled the same point (V-3). `is tokenized by` is an annotation property, so a reasoner loses nothing |
| 2 | C-03, §5.3 | Status MUST be modeled as a Quality instance | Add: "when a status is asserted as an entity. A status code recorded as what a source says is an information entity about the thing, and asserts no quality" | The pipeline records the code. Writing a quality that no person accepted would be a claim nobody made |
| 3 | C-01, §§3.3, 4.2 | A triple is removed when all its Assertion Events are retracted | Two rules in place of one. *Any* retraction: refresh the triple and its provenance index, or mark them out of date, even when another supporter remains. *Loss of the last eligible supporter*: withdraw the triple. A supporter is eligible while it is accepted and current under the predicate's declaration (PDM-01). Both events stay on record | Retraction is one of several reasons an edge is withdrawn. A claim can also be contested, superseded, lapsed or ended |
| 4 | C-16, §8.1 | One Scope Declaration generates the context, query, transform and tests | Add: "In the Semantic ETL pipeline the accepted dictionary, its contract and the predicate declarations are together the Scope Declaration. It has one identifier, computed from the digests of all three, so changing any of them changes it and everything made from it" | Each is accepted by a person for its own part. A fourth document would repeat them |
| 5 | §3.2 | The Middle Layer's substrate is a property graph | A property graph **or RDF named graphs**, if they carry an equivalent of §§4.1 to 4.4: the event structure, the provenance index, the flat scope registry and explicit comparison across scopes | This changes what conforms. §4.1 leaves labels to the implementation, but §3.2 names the substrate |
| 7 | C-17, §8.5 | `_derived_from` names Assertion Events, and `_generated_at` the time | `_generated_at` is given by the caller, not read from a clock. `_derived_from` may name a file instead, by digest, if that file lists every event with its graph, its reading and its scope. A graph name alone is not enough, because one graph can have two readings. `_conflicts` is always present, and empty when there are none | The same inputs must give the same bytes, and a large view has too many events to list inside its envelope |

Points 5 and 7 were called clarifications in the first version. The review showed that they change rules.

## Clarifications

| # | Where | Proposed |
| --- | --- | --- |
| 6 | §4.1, §9 | "An Assertion Event is the act. A record of it, such as a PDM-01 assertion, is an information entity about the act." This fits both readings while the class of the act stays [OPEN] |
| 8 | §6.4 | No change of rule. Add that a role taken from a source reference is one role for each reference, because the relationship rules reason about each bearing: when one of two roles ends, only the membership that rests on it ends (RPM-01 T70) |
| 9 | §3.4, §12 | Inside this pipeline only the entity resolution service says that two nodes are one thing. HIRI keys identify a thing across systems once that is known |

## CCO 2.2

SHML names CCO 2.0. I compared the 15 CCO terms used in SHML or the relational drafts in both releases (2.2 at commit `0bc7d33`).

- Every term still exists with the same label and kind. SHML can move to 2.2 without changing a pattern.
- `has text value` is now deprecated, which supports C-04.
- `designates`, `describes` and `is about` have reworded definitions. The first two now say *Designative* and *Descriptive* Information Content Entity, as their domains already did.
- §7.1, §8.3 and Appendix A use `IAO_0000235` for *designated by*. CCO 2.2 has its own *designated by* (`ont00001879`), the inverse of *designates*. SHML should use that one, so that one vocabulary covers the pattern. It runs from the thing to the information that designates it. The data, the query and Appendix A have to change together, and a query written in the wrong direction returns nothing without an error, so this needs its own test. No automatic equivalence with the IAO term is claimed.

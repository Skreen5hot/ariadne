# SHML v3.3: proposed changes

Jan 1, 2027 · Draft for Aaron's review

SHML v3.3 stays the pattern for keeping assertions apart from edges. This list is what it needs so that the pipeline's other specifications can conform to it. [The original](../../03-specifications/SHML-v3_3.md) is not edited. The comparison behind the list is in [the relationship layer alignment](../alignment/relationship-layer-alignment.md).

## Changes of rule

| # | Where | Now | Proposed | Why |
| --- | --- | --- | --- | --- |
| 1 | C-05, §7.3 | `is tokenized by` MUST be used for literal values on ICE and Quality instances | It MUST be used, **or** a declared property for the source field, which also says which field stated the value | One property for every value loses the field. Entity resolution needs the field to know which identifier scheme a value belongs to (ERS §4.5). The Graph Pattern Standard settled the same point (V-3). `is tokenized by` is an annotation property, so a reasoner loses nothing |
| 2 | C-03, §5.3 | Status MUST be modeled as a Quality instance | Add: "when a status is asserted as an entity. A status code recorded as what a source says is an information entity about the thing, and asserts no quality" | The pipeline records the code. Writing a quality that no person accepted would be a claim nobody made |
| 3 | C-01, §4.2 | A triple is removed when all its Assertion Events are retracted | Add: "or when none of them is accepted and current under the predicate's declaration (PDM-01)" | Retraction is one of several reasons an edge is withdrawn. A claim can also be contested, superseded, lapsed or ended |
| 4 | C-16, §8.1 | One Scope Declaration generates the context, query, transform and tests | Add: "In the Semantic ETL pipeline the accepted dictionary, its contract and the predicate declarations are together the Scope Declaration" | Each is accepted by a person for its own part. A fourth document would repeat them |

## Clarifications

| # | Where | Proposed |
| --- | --- | --- |
| 5 | §3.2 | The Middle Layer's substrate is a property graph **or RDF named graphs**, if the structure of §4.1 is kept. §4.1 already leaves labels to the implementation |
| 6 | §4.1, §9 | "An Assertion Event is the act. A record of it, such as a PDM-01 assertion, is an information entity about the act." This fits both readings while the class of the act stays [OPEN] |
| 7 | C-17, §8.5 | `_generated_at` is given by the caller, not read from a clock, so the same inputs give the same bytes. `_derived_from` may name a file that lists the assertions |
| 8 | §6.4 | No change of rule. Add that a role taken from a source reference is one role for each reference, because the relationship rules reason about each bearing: when one of two roles ends, only the membership that rests on it ends (RPM-01 T70) |
| 9 | §3.4, §12 | Inside this pipeline only the entity resolution service says that two nodes are one thing. HIRI keys identify a thing across systems once that is known |

## CCO 2.2

SHML names CCO 2.0. I compared the 15 CCO terms used in SHML or the relational drafts in both releases (2.2 at commit `0bc7d33`).

- Every term still exists with the same label and kind. SHML can move to 2.2 without changing a pattern.
- `has text value` is now deprecated, which supports C-04.
- `designates`, `describes` and `is about` have reworded definitions. The first two now say *Designative* and *Descriptive* Information Content Entity, as their domains already did.
- §7.1, §8.3 and Appendix A use `IAO_0000235` for *designated by*. CCO 2.2 has its own *designated by* (`ont00001879`), the inverse of *designates*. SHML should use that one, so that one vocabulary covers the pattern.

# Session 6 · Can the services exchange evidence without losing its meaning?

**Items 10–12 · Revise the handoffs before freezing CS-003.** Preserve a file-based core. The pipeline needs an explicit way to bind each new extract to an existing source and accepted decisions, plus a consistent set of inputs for identity, relationship and graph evaluation. Those decisions can be expressed as versioned files. They require no central server or registry.

[Pipeline draft](../architecture/pipeline-architecture-draft.md) · [Alignment map](../alignment/specification-alignment-map.md) · [Projection](../architecture/projection-standard-draft-3.md) · [EPS v0.2](https://github.com/Skreen5hot/edge-project-store/blob/04c8328d9b632fe9df07747e8b6c7ce24e28f00a/spec/edge-project-contract.md) · [SPW-PUB](../../03-specifications/semantic-publication%20Integration%20Profile%20v0.1.md)

## First correction · “Once per source” is not once per file

A source's meaning and stable identifiers persist. The binding to bytes changes. Executor step 2 must refuse new bytes under the old source digest. If a contract is regenerated its canonical digest changes. Projection PRJ-02 must then refuse the previous SDD pairing even when the stable contract ID matches. Removing either check would permit misattribution.

**Recommendation.** Retain the durable contractId and source-system key. For each extract produce a new immutable binding, verify the individual file digests and recompute the NSC §6.5 digest. Re-evaluate SDD carry eligibility under R-S17 and its rerun rules, record the prior decision and the new inventory binding, reopen changed mappings and prevent unaccepted output. Pin cross-contract targets separately by I-22. An unchanged source reread at a later time may share the same graph and must still get a distinct reading manifest. A mapping correction changes the active graph for that extract and never creates another independent source.

[The CLI probe](contract-probes.py) changed one amount with the same CSV filename, generation time, system and nsc:stable ID. The two ready contracts had digests beginning 2bfdae05 and a73ca85b. This verifies the binding problem. It does not exercise a rerun of an accepted dictionary.

## Two real file paths through the specifications

These are invented fixtures. To repeat the upstream run, give each [CSV](../architecture/executor-fixtures/readings.csv) and [JSON](../architecture/executor-fixtures/survey.json) file to `node cism2nsc/cli/nsc-gen.mjs FILE --generated-at 2026-03-10T00:00:00Z --system fixture`. Pass each resulting contract separately to `node nsc/cli/nsc-validate.mjs FILE` and `node SemanticDataDictionary/src/cli/sdd.mjs parse FILE`. Versions and exact commits are in [verification](07-verification.md).

**Observed boundary.** Default generation and the authored fixtures take different routes. Both automatically generated NSC 1.0 documents were ready with A05 and produced ready SDD inventories, without an accepted mapping. Both authored NSC 1.1 documents were ready in NSC and stopped at SDD E-USAGE. The later checks use independently supplied fixture data. No single production run crossed this boundary.

| Step and handoff | CSV reading R-002, sensor 01 | JSON visit v1, species ash | Failure and evidence to carry |
|---|---|---|---|
| 1 · BIBSS 1.7 → CISM | Structural inference under NSC-GEN. Sensor is text. | Visits selected as records. Species is text. | Record original digest, sample, omissions and dialect. Reject unreadable input. Never substitute a cleaned source. |
| 2 · NSC-GEN 0.5.1 → contract | One provisional entity. All six fields text, including value. | One provisional visits entity. Depth decimal. No species entity. | Preserve notices and keys. References and kinds in the richer contracts require additional declarations. |
| 3 · NSC-VAL 0.4 → validation report | Manual contract adds sensor identity and references, typed dates and decimals. | Manual contract adds split parts, references and composite plot IDs. | Pin report and logical digest. Refuse blocked contracts before execution. For both files distinguish profile 1 from 2. |
| 4 · SDD Service 1.0 → accepted format 4 dictionary | Mapping excerpt supplies the role and participant relation for the example. | No accepted JSON mapping provided. | Distinguish generated Inventory from a person's accepted mappings. Refuse unsupported inputs. Never infer that species implies a particular ontology relation. |
| 5 · Executor draft 3 → result | Rows 2 and 4 agree on 12.50 and 12.5 and refer to 01. | Split oak, blank and ash. Resolve ash at position 2. | Fixture model checked. Carry places, original spellings, holes and publication status. Reject digest mismatch. |
| 6 · Projector A → graph, manifest, trace, report | Two records about one reading. Four participant role occurrences across the complete file. | Conditional on a future accepted relation, trace the claim to /visits/0 and original position 2. | CSV RDF reconstructed. With no JSON SDD, PRJ-01 stops the call. With an open key in an otherwise valid SDD, report it under A20. |
| 7 · ERS 0.3.0-draft.1 → identity view | Keep 01 distinct in display from 1 absent proof. | The same key resolves within the source contract. Do not merge Oak and oak by case or another source's label. | No cross-source match needed in these fixtures. Unknown does not mean proven distinct. Supply layer, policy and identity digest when matching. |
| 8 · PRA/PDM/RPM draft 2 → dated assertion and edge set | Under the example's trusted declaration, R-002 has one participant edge with both supports. | No approved declaration supplied. No operational edge can be inferred. | Preserve claims without eligible support. Record evaluation date, status, view, sources and ending decisions. |
| 9 · Projection B → nodes, edges, evidence, exclusions and view | One R-002 node, numeric agreement and evidence for both places. | No output from a refused projection. Future evidence must distinguish a hole from a second reference. | Verify the active graph set, trace, units, labels and identical identity view. Withhold stale or mismatched products. |

## A dated comparison across services

[history-probes.py](history-probes.py) ran 18 checks in Node 24 and Python 3.12 with rdflib 7.6.0. It adapts the actual ERS pair-state model into the relational reference evaluator. Two reports from different sources, on January 1 and 2, 2026, each assert membership in team_atlas under a different person ID. Both need corroboration and expire after 180 days. The team is already represented by one ID. Each row starts from those same claims. Both insertion orders gave the same result and the two source assertions kept their IDs, terms, origins and observed dates.

| Evaluation | ERS input or change | Observed membership edges | Predicted B7 person nodes |
|---|---|---:|---:|
| Jan 3 | No positive proof | 0 | 2 |
| Jan 3 | Admitted match | 1 under agent_91 | 1 |
| Feb 1 | Match plus empty newer extract | 1 | 1 |
| Feb 1 | Match but common origin | 0 | 1 |
| Feb 1 | Match and trusted departure | 0 | 1 |
| Feb 1 | Withdraw sole match premise | 0 | 2 |
| Feb 1 | Admitted opposition with matching key | 0 | 2 |
| Feb 1 | Admitted exclusion only | 0 | 2 |
| Aug 1 | Match remains, both claims lapsed | 0 | 1 |

The caller supplied pair flags and model-level evidence. Changing a flag simulates recomputation. No certificate ingestion, persisted retraction, actual key validation or multi-source graph renderer ran. Keep the simulated steps distinct from the observed pair and edge decisions. A graph that simply deletes a departed person's node or treats all unjoined pairs as DISTINCT would fail this history.

## Required edits by owner

| Owner | Change and verification |
|---|---|
| Pipeline architecture | Replace draft 2 references with draft 3 where describing current proposals. Keep dated rulings historical. List target results at Executor, NSC and run record at Projector, claims and trace at both consumers and label file, exclusions and caller time at the writer. Add decision and retraction files to both consumers. Do not feed operational edges back into ERS. |
| Executor and NSC | Publish a versioned result schema with digest domains, stable ordering, finding codes and replay rules. A required target omitted at validation can give X08 before I-22 execution-time handling. State these phases separately. |
| SDD and Projector | Avoid the claim that only cross-contract references require repair. A local 1.1 contract already fails. Require one accepted target type decision per eligible endpoint. Keep type and ordinary property assertions visibly sourced even when displayed beside operational edges. |
| Projector, ERS and PDM | Declare graph layer, contract and field keys, immutable manifest digest, mapping version, role, accepted status, class evidence and active selection. Reconstruct ERS input deterministically. Use the PDM §5.8 assertion identifier with manifest digest. Preserve observed, recorded and effective times separately. |
| EPS | Version the registry for records, identity, decisions and relations. Keep immutable source membership distinct from active inputs and explicitly selected RDF graph/manifest pairs. A reprojected mapping does not retract source evidence. Preserve old versions for replay even when they are no longer current. |
| Relational view and Part B | Use one evaluation date, observation cutoff, identity version, declarations and active selection for both. Mark omitted matches and withheld claims in evidence. Never show an overlap between a source claim and the developer's current view as a second witness. |
| Publication | SPW-PUB §§2–4 presently assume RDF intake and a second graph build. Consume the pipeline view for this route. Keep descriptor integrity, ontology and pairing checks, loss reports, provenance tiers and reverse trace. Bare RDF cannot acquire pipeline-attested status by being wrapped. Keep the explorer and release process separate. |
| Ariadne index and alignment map | Update the active index references for BIBSS 1.3 → 1.7 and SHML 3.2 → 3.3, preserving the originals. Remove stale draft numbers and distinguish proposals from ratified texts. NSC §13.7's concluding SDD identity attribution conflicts with ERS-only matching. SDD accepts meaning, ERS decides identity. |

### Offline operation and custody

The file interfaces support standalone use in principle. The existing SDD offline browser and application network guard passed. Upstream suites and the Python/Node examples cover only parts of the architecture. Recheck the same immutable inputs with clock and network disabled, permuted file enumeration, preserved row order and byte comparison on Node and a browser. Pin Unicode, ontology, query engine and versioned serializers. Test unknown prefixes, missing labels, tampered digests, memory limits and interrupted writes. A server adapter must be removable. Browser size limits and parity for the proposed services are unverified.

### Documents and uploads

Searches of the six snapshots, available project files and GitHub code for SPW-ARCH and SDD-PUB-ARCH found citations, without the requested governing texts. The companion in SPW-PUB names SPW-ARCH v0.3, whereas the alignment map seeks v0.4.1. Also unresolved are SDD-PUB-ARCH v0.4.4 draft.2 and the cited version 6.0 method paper. Track the applicable revision and any supersession explicitly. Do not claim bundle compatibility or assume the missing text agrees.

| Artifact from the overview | Disposition |
|---|---|
| Original evaluator | Keep private. Compare digest against the draft 2 evaluator and establish reuse rights first. |
| Original fixtures | Keep private. The current 90 fixtures do not establish the identity or origin of an earlier file. |
| First investigation | Keep private until authorship, source data and publication rights are established. |
| Second investigation | Assess separately for private examples, identifiers and embedded correspondence. |
| Original verification report | Keep private pending reproducibility, disclosure and rights checks. |

The exact original uploads were not available for content inspection. This is a publication hold, not a finding about their contents. Only review material belongs in this directory. SDD repair is a separate implementation change with saved-work protection. No such work is started by this review.

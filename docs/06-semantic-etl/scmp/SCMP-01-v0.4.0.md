# Semantic Configuration Management Protocol

## SCMP-01

| Property | Value |
|---|---|
| Identifier | SCMP-01 |
| Version | 0.4.0 |
| Status | Draft Reference Specification |
| Supersedes | SCMP-01 v0.3.0 (draft, never in force) |
| Abbreviation | SCMP |
| Architecture | Infrastructure-independent |
| Canonical representation | JSON-LD for the Constitution, Policy, Manifest, and Change Sets; declared native format for specifications |
| Governance model | Management by exception |
| Execution model | On demand |

This draft has no force until the human governing authority accepts it at checkpoint H1 (Section 15).

Annex A records the decisions made on earlier proposals. Annex B lists every section changed from v0.3.0.

---

## 1. Purpose

The Semantic Configuration Management Protocol (SCMP) defines a lightweight, LLM-enabled methodology for maintaining alignment among interdependent engineering specifications and the implementations that realize them.

SCMP establishes the rules by which specifications are identified, related, interpreted, evaluated, modified, validated, authorized, and versioned.

The protocol shall maximize responsible autonomous operation while minimizing human intervention, administrative overhead, and technological infrastructure.

SCMP is a protocol, not a platform.

Any application implementing SCMP is replaceable.

## 2. Normative Language

Within this specification:

- **SHALL** indicates a mandatory requirement.
- **SHALL NOT** indicates a prohibited behavior.
- **SHOULD** indicates a recommended behavior from which justified deviations are permitted.
- **MAY** indicates an optional capability.

Annexes are informative unless they state otherwise.

## 3. Foundational Principles

### SCMP-P01 — Human Sovereignty

Humans establish project intent, governing constraints, delegated authority, and acceptable risk.

### SCMP-P02 — Autonomous Coordination

Routine specification analysis, alignment, reconciliation, and validation SHOULD occur without human intervention.

### SCMP-P03 — Infrastructure Independence

The protocol SHALL NOT require any particular database, server, orchestration platform, hosting environment, or persistent agent.

### SCMP-P04 — Explicit Authority

Every normative engineering commitment SHALL have an identifiable authoritative source.

### SCMP-P05 — Explicit Dependency

Known material dependencies between registered artifacts SHALL be represented, together with the version each was last reviewed against.

### SCMP-P06 — Controlled Change

Authoritative specifications SHALL NOT be modified outside the defined change protocol.

### SCMP-P07 — Deterministic Enforcement

Mechanically enforceable constraints SHALL be enforced independently of LLM judgment.

### SCMP-P08 — Immutable History

Accepted configurations and their associated decision histories SHALL remain recoverable and SHALL NOT be silently rewritten.

### SCMP-P09 — Explicit Uncertainty

Uncertainty SHALL be represented rather than concealed through unsupported assumptions.

### SCMP-P10 — Minimum Necessary Machinery

No additional infrastructure, artifact, process, or governance checkpoint SHOULD be introduced without a demonstrated requirement.

## 4. Architectural Constraints

The protocol SHALL be implementable using only:

1. Portable project artifacts.
2. An LLM reasoning capability.
3. Deterministic computation.
4. A mechanism for preserving accepted configurations.

The deterministic computational core SHOULD be executable in a standard browser or local JavaScript runtime.

### 4.1 Authoritative Formats

Each registered artifact SHALL have exactly one authoritative representation, which the Manifest identifies.

| Artifact | Authoritative format |
|---|---|
| Constitution, Policy, Manifest, Change Set | JSON-LD |
| Specification | Its declared native format, such as Markdown, JSON-LD, or JSON Schema |
| Validator, Implementation | Source files as stored |

The Manifest SHALL declare the format of each specification. No format is preferred over another, and a specification SHALL NOT be converted in order to be registered.

JSON-LD SHALL be the canonical structured representation for inter-component exchanges defined by this protocol.

Any other representation of an artifact, including structured data extracted from a specification, is derived. Where a derived representation disagrees with the authoritative one, the authoritative one prevails.

### 4.2 Excluded Requirements

The protocol SHALL NOT require:

- A graph database
- A relational database
- A vector database
- A web server
- A message broker
- A background worker
- An agent orchestration framework
- Persistent LLM agents
- A workflow management platform
- A dedicated user interface
- A proprietary configuration management application

Git MAY be used as a versioning and persistence mechanism but SHALL NOT be a computational dependency.

LLM availability SHALL NOT be required for inspection, deterministic validation, or reconstruction of previously accepted configurations.

When an LLM is unavailable, reasoning-dependent activities SHALL remain pending rather than be represented as completed.

## 5. Logical Architecture

SCMP consists of three logical capabilities.

| Capability | Responsibility |
|---|---|
| Project State | Maintains authoritative artifacts, relationships, and configuration history. |
| Reasoning | Interprets specifications, identifies impacts, and proposes reconciliations. |
| Validation and Governance | Evaluates constraints and determines whether proposed changes are authorized. |

These capabilities SHALL remain logically distinct.

They SHALL NOT require separate applications, services, processes, or deployments.

An implementation MAY realize all three capabilities through a single executable workflow.

### 5.1 Trusted Acceptance Boundary

The trusted acceptance boundary contains everything that can decide, or record, that a configuration is accepted:

- The acceptance mechanism: the executable code that compares, validates, authorizes, and accepts, with every library and file it loads.
- The control artifacts of the base configuration (Section 6.1).
- The accepted-configuration reference: the single value that names the current accepted Manifest by digest.
- The keys and credentials that can approve a configuration or change that reference.

Everything else is outside the boundary, including LLMs, their outputs, proposals, and candidate content.

The following rules apply:

1. The acceptance mechanism SHALL be registered in the Manifest by a digest that covers all its files. It is a control artifact.
2. The mechanism SHALL be checked against the digest in the base Manifest before it is used. The check SHALL be performed by something that the proposer cannot alter. A mechanism's report about itself is not sufficient.
3. Content outside the boundary SHALL be treated as data. The mechanism SHALL NOT execute candidate content while deciding whether to accept it, except in isolation from the boundary, as when a candidate Validator is compared under Section 16.3.
4. An LLM SHALL NOT hold a key or credential that can approve a configuration.
5. The reference SHALL change only from the current base to the exact configuration being accepted, in one atomic step, after the acceptance record is complete and while the conditions in Section 17.2 hold. The Change Set's status becomes Accepted immediately afterwards.
6. In Modes 1 and 2, an LLM MAY write the reference only to the exact value that a human has already approved. In Mode 3, an LLM SHALL NOT be able to change the mechanism, the reference, or the acceptance records.

An acceptance record is the Change Set together with either a valid approval (Section 15.3) or, in Mode 3, the active delegation rules and qualification relied upon.

**The reference alone does not establish acceptance.** The current configuration is determined under Section 17.3. A reference that names any other configuration is a bypass. The current configuration then remains authoritative, and the event SHALL be reported to the human governing authority.

The runtime, operating system, and storage on which the mechanism runs are trusted but not verified by this protocol. Validation records SHALL identify the runtime and its version.

The boundary is an arrangement of access, not a service. Ordinary file permissions, separate credentials, or a protected branch that the LLM cannot write to can satisfy it.

## 6. Minimum Artifact Model

SCMP defines seven artifact types.

| Artifact | Function |
|---|---|
| Constitution | Establishes project authority and governing constraints. |
| Policy | Expresses delegation, authorization, and applicability rules in executable form. |
| Validator | Performs a deterministic check. |
| Manifest | Identifies the project configuration and its dependencies. |
| Specification | Expresses engineering requirements, designs, decisions, and interfaces. |
| Implementation | Realizes a specification in executable form. |
| Change Set | Represents a proposed or evaluated modification to the project configuration. |

No other administrative artifact type is mandatory.

Additional artifacts SHOULD be derived from these seven types wherever possible.

A project MAY hold the Policy in the same file as the Constitution. The Manifest then registers that file in both roles.

A configuration baseline is an accepted Manifest together with the exact artifact versions it identifies. It is not an additional independently maintained specification.

### 6.1 Control Artifacts

The following are control artifacts, because they determine what may be accepted:

- The Constitution.
- The Policy.
- Every Validator, including all files it loads.
- The acceptance mechanism (Section 5.1), where one is used.
- Every qualification test set (Section 21.3).
- The SCMP specification in force.

Control artifacts SHALL be registered in the Manifest with content digests. The acceptance mechanism and qualification test sets are registered as Validators and are not additional artifact types.

Every modification, addition, or removal of a control artifact is a reserved decision (Section 14, C).

### 6.2 When Implementations Are Registered

An implementation SHALL be registered when any of the following holds:

- It realizes a registered specification within the project's scope.
- A registered artifact depends on it.
- It contains a copy of a registered artifact.

Other code need not be registered.

## 7. Project Constitution

### 7.1 Purpose

The Constitution establishes the boundaries within which autonomous specification management is permitted.

It is the persistent representation of authorized project intent.

### 7.2 Minimum Content

The Constitution SHALL identify:

- Project objectives.
- Protected architectural commitments, each by persistent identifier.
- Non-negotiable constraints.
- Specification authority rules.
- Delegated change authority.
- Required validation conditions.
- Human escalation conditions.
- Applicable external obligations.
- The human governing authority and the accepted means of proving their approval (Section 15.3).

Explicit non-objectives SHOULD be included where scope expansion presents a material risk.

### 7.3 Protection

The Constitution SHALL NOT be autonomously amended.

Changes to the Constitution SHALL require authorization from the designated human governing authority.

Amendments SHALL be evaluated under the previously accepted governance policy.

An LLM SHALL NOT expand its own authority.

### 7.4 Illustrative Representation

```json
{
  "@context": {
    "@vocab": "https://example.org/scmp/"
  },
  "@id": "urn:project:example:constitution",
  "@type": "Constitution",
  "objectives": [
    "Maintain a portable computational system"
  ],
  "protectedCommitments": [
    {
      "@id": "urn:project:example:constraint:001",
      "statement": "Core computation shall not require a server."
    },
    {
      "@id": "urn:project:example:requirement:042"
    }
  ],
  "delegatedAuthority": [
    {
      "@id": "urn:project:example:rule:derived-docs"
    }
  ],
  "reservedAuthority": [
    "change-project-objective",
    "modify-protected-commitment",
    "modify-control-artifact",
    "expand-delegated-authority"
  ]
}
```

This representation is illustrative. A protected commitment is either stated in the Constitution or held in a specification and referenced by identifier. Executable authorization requires corresponding Policy rules rather than reliance on natural-language interpretation alone.

### 7.5 Policy

The Policy SHALL contain the rules that authorization applies: delegation rules, refusal rules where any exist, required checks, applicability rules, uncertainty tolerances, and dependency review authority (Section 8.6).

Each delegation rule SHALL identify:

| Property | Description |
|---|---|
| Identifier | Persistent identity of the rule. |
| Artifacts | The exact artifacts that may change. |
| Region | The whole artifact, listed commitments, or only text outside commitments. |
| Commitments | The commitment identifiers that may change, where the region lists them. |
| Operations | Which of modify, add, and remove are permitted. |
| Risk | The risk level the human governing authority assigned to the rule. |
| Required checks | The deterministic checks and semantic criteria that must return PASS. |
| Acceptance | `confirm`, or `autonomous` where the rule has been activated under Section 21.2. If absent, `confirm` applies. |

Whether a change is delegated SHALL be determined by an exact comparison of the candidate with the base, using the method for the artifact's format (Section 9.2). A formatting-only difference is a difference.

Where several delegation rules exist, they combine as follows:

1. Every difference SHALL be covered by at least one rule: the artifact, region, and operation all permitted by that same rule. Permissions from different rules SHALL NOT be joined to cover one difference.
2. One Change Set MAY rely on different rules for different differences.
3. Where more than one rule covers a difference, all of them apply to it.
4. The Change Set SHALL satisfy the required checks of every rule that applies, carries the highest risk among them, and is eligible for autonomous acceptance only if all of them are `autonomous`.
5. A refusal rule prevails over any delegation rule.
6. If any difference is covered by no rule, the whole Change Set is outside delegated authority.

The semantic review SHALL evaluate the Change Set as a whole, not only rule by rule.

A category described only in words, such as "correct derived documentation", SHALL NOT confer authority.

A delegation rule SHALL NOT include a control artifact or a protected commitment. Anything that no rule permits is not delegated.

Updates to the Manifest that follow mechanically from a delegated change, namely digests, revisions, newly found dependencies, and dependency review records made under Section 8.6, are permitted with that change. Removing a recorded dependency or interpretive link (Section 9.4) is not mechanical. Every other Manifest edit requires its own authority.

Where the Policy and the Constitution disagree, the Constitution prevails and affected Change Sets SHALL be Unresolved.

```json
{
  "@context": {
    "@vocab": "https://example.org/scmp/"
  },
  "@id": "urn:project:example:policy",
  "@type": "Policy",
  "delegationRules": [
    {
      "@id": "urn:project:example:rule:derived-docs",
      "@type": "DelegationRule",
      "artifacts": [
        { "@id": "urn:project:example:component-a-guide" }
      ],
      "region": "whole-artifact",
      "operations": ["modify"],
      "risk": "low",
      "requiredChecks": [
        { "@id": "urn:project:example:validator:integrity" }
      ],
      "semanticCriteria": [
        "No normative requirement is added, removed, or altered in meaning."
      ],
      "acceptance": "confirm"
    }
  ],
  "dependencyReviewAuthority": [
    {
      "artifacts": [
        { "@id": "urn:project:example:component-a-guide" }
      ],
      "reviewers": ["human", "llm-separate-pass"]
    }
  ]
}
```

## 8. Project Manifest

### 8.1 Purpose

The Manifest defines the controlled project configuration.

It SHALL identify the applicable Constitution and the exact artifacts belonging to the configuration.

### 8.2 Scope and Repository Pins

A project SHALL have one Manifest, even where its artifacts are held in several repositories.

The Manifest SHALL pin each participating repository to an exact revision and to the inventory digest of the complete content at that revision (Section 17.1). A branch name or movable tag SHALL NOT serve as a pin. Where a repository has no revision identifiers, the inventory digest alone is the pin.

Services remain standalone:

- A service SHALL NOT require the Manifest, or any other service's repository, in order to be built, tested, or run.
- Work in a service's repository produces candidate versions. It does not change the accepted project configuration until an accepted Change Set moves the pin.
- The Manifest governs only the alignment between services. It SHALL NOT impose internal conventions on them.

### 8.3 Minimum Content

The Manifest SHALL identify:

- The SCMP version in force and its digest.
- The Constitution, the Policy, and every Validator, with digests.
- Each participating repository, its pinned revision, and its inventory digest.
- Each registered specification and implementation.
- Each protected commitment, with its digest, the artifact that holds it, and its interpretive context (Section 9.4).
- Exceptions currently in effect (Section 16.2).
- The digest of the Manifest it supersedes, except for the first.

Each registered specification and implementation SHALL have:

| Property | Description |
|---|---|
| Identifier | Persistent identity of the artifact. |
| Location | Mechanism for retrieving its content. |
| Format | Its declared native format, for a specification. |
| Content digest | Identifier of its exact content version. |
| Authority | Its governing scope and precedence. |
| Dependencies | Known material dependencies on other registered artifacts, each with its reviewed digest. |
| Dependency review | The most recent review of its dependencies, or an explicit statement that none exists. |

An artifact's identity SHALL remain distinct from its version.

A filename SHALL NOT be its sole persistent identifier.

The Manifest SHALL distinguish known dependencies from incomplete or uncertain dependency information.

### 8.4 Dependency Semantics

A dependency SHALL identify an artifact whose modification may affect another artifact.

Dependencies MAY exist at specification, requirement, interface, or other identifiable engineering commitment levels.

Specification-level dependencies are sufficient for an initial implementation.

Finer-grained dependencies SHOULD be introduced only when they provide demonstrated value.

### 8.5 Stale Dependencies

Each dependency SHALL record `reviewedDigest`, the digest of the version that the dependent artifact was last reviewed against.

Where the dependent artifact contains a copy of what it depends on, the dependency SHALL also record `vendoredDigest`, the digest of that copy, computed from the copy itself.

A dependency is stale when either recorded digest differs from the digest that the Manifest pins for the depended-on artifact. Staleness SHALL be determined deterministically.

A stale dependency:

- SHALL flag the dependent artifact for review.
- SHALL cause the dependency-currency check to return UNKNOWN for the dependent artifact.
- SHALL be cleared only by a new review, by updating the vendored copy where there is one, or by both where both digests differ.
- MAY remain in an accepted configuration only under an exception (Section 16.2).

Staleness means that alignment has not been established. It does not mean that the artifacts are incompatible.

### 8.6 Dependency Review

A dependency review is a record that a named reviewer examined an artifact for dependencies. It SHALL identify:

- The reviewer. For an LLM, this is the model and the reasoning pass.
- The date.
- The digest of the artifact examined.
- The dependencies found, with the digest of each.
- What was examined and any uncertainty that remains.

A review is current while the examined artifact and each dependency it names keep the digests it recorded. When any of them changes, the review lapses.

**Authority to review.** The Policy SHALL state who may review the dependencies of which artifacts. Where it says nothing, only a human may.

- An LLM review counts only where the Policy grants an LLM that authority for that artifact, and only when a separate reasoning pass from the one that drafted the change performed it.
- An LLM review without that authority is a candidate finding. It MAY add a dependency or flag uncertainty. It SHALL NOT make a review current.
- A review that finds a dependency missing from the Manifest SHALL cause that dependency to be added.
- A recorded dependency SHALL NOT be removed on the strength of an LLM review alone. Removal requires human approval.

**Effect of a review.** A current dependency review by an authorized reviewer is sufficient evidence of dependency completeness for a change made entirely under delegation rules whose risk is `low`. The possibility of an undiscovered dependency SHALL NOT, by itself, make such a change Unresolved.

This covers only the general possibility that something was missed. It does not override known uncertainty. Where the review, or any other evidence, identifies a specific uncertainty that is material to the change, that uncertainty SHALL be evaluated under Section 14, whatever the risk of the rule. A recorded uncertainty whose materiality is not stated SHALL be treated as material.

For any other change, a current review is necessary but not sufficient. Remaining uncertainty SHALL be reported and evaluated under Section 14.

The impact analysis of a Change Set MAY supply renewed reviews for the artifacts it changes and for their direct dependents, subject to the same authority.

### 8.7 Illustrative Representation

```json
{
  "@context": {
    "@vocab": "https://example.org/scmp/"
  },
  "@id": "urn:project:example:manifest",
  "@type": "Manifest",
  "supersedes": "sha256:<previous Manifest>",
  "protocol": {
    "@id": "urn:scmp:SCMP-01",
    "version": "0.4.0",
    "digest": "sha256:<protocol>"
  },
  "constitution": {
    "@id": "urn:project:example:constitution",
    "location": "constitution.jsonld",
    "digest": "sha256:<constitution>"
  },
  "policy": {
    "@id": "urn:project:example:policy",
    "location": "policy.jsonld",
    "digest": "sha256:<policy>"
  },
  "validators": [
    {
      "@id": "urn:project:example:validator:integrity",
      "location": "validators/integrity.mjs",
      "digest": "sha256:<validator>"
    }
  ],
  "repositories": [
    {
      "@id": "urn:project:example:repo:component-a",
      "location": "https://example.org/component-a",
      "revision": "<full commit identifier>",
      "inventoryDigest": "sha256:<complete content at that revision>"
    }
  ],
  "artifacts": [
    {
      "@id": "urn:project:example:architecture",
      "@type": "Specification",
      "location": "specifications/architecture.md",
      "format": "text/markdown",
      "digest": "sha256:<architecture>",
      "authority": "governing",
      "dependsOn": [],
      "dependencyReview": {
        "reviewer": "<name>",
        "date": "2027-01-04",
        "artifactDigest": "sha256:<architecture>",
        "examined": "Whole document",
        "remainingUncertainty": "None identified"
      }
    },
    {
      "@id": "urn:project:example:component-a",
      "@type": "Specification",
      "repository": { "@id": "urn:project:example:repo:component-a" },
      "location": "docs/component-a.jsonld",
      "format": "application/ld+json",
      "digest": "sha256:<component-a>",
      "authority": "subordinate",
      "dependsOn": [
        {
          "@id": "urn:project:example:architecture",
          "reviewedDigest": "sha256:<architecture as last reviewed>"
        }
      ],
      "dependencyReview": null
    }
  ],
  "protectedCommitments": [
    {
      "@id": "urn:project:example:requirement:042",
      "heldBy": { "@id": "urn:project:example:component-a" },
      "digest": "sha256:<commitment>",
      "interpretedBy": [
        {
          "@id": "urn:project:example:architecture",
          "digest": "sha256:<architecture>"
        }
      ]
    }
  ],
  "exceptions": []
}
```

Values in angle brackets are placeholders. An accepted Manifest SHALL contain the full values. In this example `component-a` has no dependency review, so a change to it cannot rely on Section 8.6.

### 8.8 Repository Pin Changes

Moving a pin brings in every change between the two revisions, not only changes to registered artifacts. A Change Set that moves a pin SHALL therefore account for all of them.

1. The complete inventories of the base and candidate revisions SHALL be compared. Every path that was added, removed, or altered SHALL be listed in the Change Set. Moving a file counts as a removal and an addition.
2. A change inside a registered artifact is evaluated under the rules for that artifact.
3. A change outside every registered artifact is permitted only by a delegation rule that names the repository and the unregistered paths it covers, or by human approval. Otherwise the Change Set is Reserved.
4. A rule for unregistered paths SHALL NOT cover a path that belongs to a registered artifact, or a file that a registered artifact loads or includes. Such a file SHALL be part of that artifact's inventory.
5. If a file's relationship to registered artifacts cannot be established, the registration check SHALL return UNKNOWN.

A commit message, pull request description, or LLM summary SHALL NOT substitute for the comparison.

These rules apply when a pin moves. They place no restriction on work within a service's own repository. A project can keep routine service work light with a rule such as "unregistered paths under `test/` and `docs/internal/`".

The repository that holds the Manifest is not pinned by it. A file there that is not registered has no standing in the configuration.

## 9. Specifications

### 9.1 Purpose

Specifications express the engineering definition of the project.

SCMP SHALL NOT mandate a particular engineering specification methodology.

Specifications MAY contain:

- Architectural definitions
- Functional requirements
- Non-functional requirements
- Interface definitions
- Data models
- Design decisions
- Implementation contracts
- Verification requirements
- Operational constraints

### 9.2 Normative Content

Specifications SHOULD distinguish normative engineering commitments from descriptive or explanatory content.

A commitment SHALL possess a persistent identifier and a content digest when it is protected or is named in a delegation rule. Other material normative commitments SHOULD possess persistent identifiers where required for traceability or validation.

How a commitment is located, compared, and digested depends on the declared format.

**Markdown and other line-based text.** An identified commitment is delimited as follows:

```markdown
<!-- scmp:begin urn:project:example:requirement:042 -->
**REQ-042.** The component SHALL accept JSON-LD input.
<!-- scmp:end urn:project:example:requirement:042 -->
```

- Each delimiter SHALL occupy its own line.
- The commitment's digest is the SHA-256 of the exact bytes after the line break that ends the begin delimiter, up to and including the line break before the end delimiter.
- An identifier SHALL be delimited only once in a configuration. Blocks SHALL NOT nest or overlap.
- Delimiters are part of the commitment for authorization purposes. Removing or altering the delimiters of a protected commitment is a modification of it.

**JSON and JSON-LD.** An identified commitment is the JSON object whose `@id` is the commitment's identifier and which has at least one other property.

- Exactly one such object SHALL exist in the configuration. Other occurrences of the identifier SHALL be references containing only `@id`.
- The commitment's digest is the SHA-256 of that object serialized under the JSON Canonicalization Scheme (RFC 8785).
- Documents with duplicate property names SHALL be refused.
- Every `@context` in effect for the object is part of its interpretive context (Section 9.4), because it determines what the terms mean.

```json
{
  "@id": "urn:project:example:requirement:042",
  "@type": "Requirement",
  "statement": "The component shall accept JSON-LD input."
}
```

**Other formats.** A registered Validator MAY define an equivalent deterministic method.

Where a protected commitment cannot be located by one of these methods, the whole artifact that holds it SHALL be protected.

An unchanged digest proves that the text of a commitment is unchanged. It does not prove that its meaning is unchanged, because content elsewhere can redefine a term, change an assumption, or add an exception. Section 9.4 addresses this.

### 9.3 Legacy Documents

Existing Markdown, plain text, PDF, or other specification documents MAY be registered as authoritative artifacts.

LLM-extracted structured assertions SHALL remain derived representations until their authority is established.

The protocol SHALL NOT assume that extracting requirements from a document proves that every requirement has been identified.

Projects SHALL NOT be required to convert all existing specifications before adopting SCMP.

However, automatic authorization SHALL be restricted where the meaning or scope of a proposed modification cannot be adequately established.

### 9.4 Interpretive Context

The interpretive context of a protected commitment is the set of definitions, assumptions, exceptions, and scope statements that determine what it means, wherever they are held.

The Manifest SHALL record the known interpretive context of each protected commitment with `interpretedBy`, naming each item by commitment or artifact identifier, with its digest. Items MAY have an interpretive context of their own, and the links SHALL be followed transitively.

**Deterministic trigger.** When an item in the interpretive context changes, every protected commitment that depends on it SHALL be listed as affected, even if its own digest is unchanged, and SHALL receive semantic review.

**Semantic trigger.** The semantic review of any change to a specification SHALL ask whether the change adds, removes, or alters a definition, assumption, exception, or scope statement that bears on a protected commitment, including in artifacts not yet linked to it. If it does, the missing link SHALL be added and the commitment treated as affected.

For an affected commitment:

- The review SHALL come from a separate reasoning pass and SHALL state whether the commitment's meaning is preserved.
- If the outcome is PASS, the change proceeds under the delegation rules that apply. Such a change SHALL NOT be treated as `low` risk.
- If the outcome is FAIL or UNKNOWN, the change is Reserved, as a modification of the protected commitment.

Removing an `interpretedBy` link requires human approval.

The recorded context SHALL NOT be presented as proven complete.

## 10. Minimum Semantic Vocabulary

SCMP requires only a small initial vocabulary.

| Relationship | Meaning |
|---|---|
| `dependsOn` | An artifact relies on another artifact. |
| `governedBy` | An artifact is subject to another authority. |
| `implements` | An implementation realizes a specification. |
| `interpretedBy` | The meaning of a commitment depends on a definition, assumption, exception, or scope statement. |
| `derivedFrom` | Information originates from another artifact. |
| `conflictsWith` | Two commitments have been identified as incompatible. |
| `verifies` | Evidence or an activity addresses a commitment. |
| `supersedes` | An accepted version replaces a previous version. |

Only dependency and authority relationships are essential to initial impact analysis and governance.

An `implements` relationship is also a dependency of the implementation on the specification, and Section 8.5 applies to it.

Other relationships MAY be introduced incrementally.

A comprehensive ontology, triple store, OWL reasoner, or SPARQL engine SHALL NOT be required.

JSON-LD contexts required for core interpretation SHALL be embedded or locally available. Core processing SHALL NOT depend on remote context resolution.

## 11. Authority Model

### 11.1 Default Precedence

The default project authority hierarchy is:

| Level | Authority |
|---|---|
| 0 | Constitution and applicable governing obligations |
| 1 | Governing architecture |
| 2 | System requirements and shared interface commitments |
| 3 | Subordinate specifications |
| 4 | Implementations, and derived and explanatory artifacts |

A subordinate artifact SHALL NOT redefine a governing commitment.

The Policy, Validators, and the SCMP specification in force govern how changes are accepted, not what the engineering design says. They are subordinate to the Constitution.

### 11.2 Scoped Authority

Authority is not exclusively hierarchical.

A specification MAY possess authoritative responsibility for a particular interface, subsystem, terminology, or engineering domain.

The Manifest SHALL identify material authority boundaries.

Explicit scoped authority SHALL take precedence over an assumed generic hierarchy where consistent with the Constitution.

### 11.3 Conflicts

An LLM MAY reconcile a subordinate specification with an unambiguous governing commitment when such reconciliation is delegated.

An LLM SHALL NOT independently choose between incompatible authoritative commitments where no applicable precedence rule resolves the conflict.

Such conflicts SHALL remain unresolved until appropriately authorized.

## 12. Change Set

### 12.1 Purpose

A Change Set represents a proposed transition from one project configuration to another.

It is the fundamental transaction unit of SCMP.

A Change Set MAY modify one or multiple artifacts, in one or multiple repositories.

All coordinated modifications SHALL be evaluated together.

### 12.2 Minimum Content

A Change Set SHALL identify:

| Property | Description |
|---|---|
| Change identifier | Persistent identity of the proposed transaction. |
| Base configuration | The configuration against which the change was prepared, by Manifest digest. |
| Intent | The engineering purpose of the change. |
| Affected artifacts | Artifacts identified through impact analysis. |
| Proposed modifications | Exact candidate content or reproducible modifications. |
| Candidate Manifest | The exact candidate Manifest, by digest. |
| Evidence | Relevant supporting information and provenance. |
| Validation results | Outcomes of applicable checks. |
| Disposition | The result of the latest evaluation (Section 14), with the rules or reasons that support it. |
| Status | Where the proposal is in its lifecycle (Section 14.4). |
| Approval | The approval record, where a human has approved (Section 15.3). |

Validation results SHALL be bound to the configuration and content actually evaluated.

### 12.3 Atomicity

A coordinated Change Set SHALL be accepted as a complete transaction or not accepted.

Partial application SHALL NOT be represented as an accepted configuration.

Where the storage mechanism cannot provide atomic multi-file updates, an implementation MAY stage immutable candidate artifacts and atomically update a single accepted-configuration reference.

Where a Change Set spans repositories, the candidate revisions are prepared in each repository first. Replacing the accepted Manifest is the single step that accepts all of them.

### 12.4 Pull Requests as Carriers

A pull request MAY carry a Change Set. Its description MAY hold the Change Set's structured content, and its diff MAY hold the proposed modifications.

Where a pull request is used:

- The Change Set SHALL still contain everything Section 12.2 requires.
- When the Change Set is closed, it SHALL be preserved in portable form with the project's artifacts, so that recovery does not depend on the hosting service.
- Merging the pull request SHALL NOT, by itself, constitute human approval (Section 15.3).

No pull request mechanism is required by the protocol.

## 13. Change Protocol

Every controlled modification SHALL follow the following logical sequence.

### Step 1 — Initiate

Identify the proposed change and its intended engineering outcome.

A proposal MAY originate from a human, an LLM, a failed validation, a stale dependency, or a detected inconsistency.

A proposal does not itself constitute authorization.

### Step 2 — Determine Impact

Identify the directly affected artifacts and traverse known dependency relationships to identify indirect effects.

The reasoning capability SHOULD examine relevant specifications for previously unidentified dependencies.

Impact analysis SHALL report stale dependencies, lapsed dependency reviews, material uncertainty, and unavailable information.

Unknown dependencies SHALL NOT be assumed absent. Section 8.6 defines when a current dependency review is sufficient evidence.

### Step 3 — Reconcile

Generate a candidate Change Set addressing the original proposal and its identified consequences.

The candidate SHALL preserve governing commitments unless their modification has been appropriately authorized.

### Step 4 — Evaluate

Evaluate the candidate against:

- The Constitution.
- Applicable authority rules.
- Relevant specifications and interfaces.
- Interpretive context of protected commitments (Section 9.4).
- All content brought in by repository pin changes (Section 8.8).
- Required validation conditions.
- Identified uncertainties.

The Constitution, Policy, Validators, and SCMP version used for evaluation SHALL be those of the base configuration, never those of the candidate.

Semantic evaluation MAY use an LLM.

Mechanically enforceable conditions SHALL be evaluated deterministically.

### Step 5 — Authorize

Apply the authorization policy defined in Section 14.

### Step 6 — Accept, Defer, or Close

Only an Authorized Change Set MAY establish a new accepted configuration, through the acceptance step of the operational mode in use (Section 21) and while the conditions in Section 17.2 hold.

A Change Set whose disposition is Unresolved or Reserved SHALL NOT replace the accepted configuration.

A Change Set whose status is Rejected or Withdrawn SHALL NOT be accepted.

### Step 7 — Record

Preserve the accepted configuration, Change Set, applicable Policy version, and required supporting evidence.

Rejected and Withdrawn Change Sets SHALL also be preserved, with their reasons.

The protocol does not require these steps to be implemented as separate services or persistent workflow states.

## 14. Authorization Protocol

SCMP defines three authorization dispositions. A disposition is the result of evaluating a Change Set against a base configuration. It is separate from the proposal's lifecycle status (Section 14.4).

| Disposition | Meaning |
|---|---|
| A — Authorized | Every condition for acceptance holds. |
| B — Unresolved | Authorization cannot be established. |
| C — Reserved | A human decision is required. |

### A — Authorized

A Change Set is Authorized when all of the following conditions hold:

- Every difference is covered by delegation rules, combined under Section 7.5, by an approved engineering decision, or by an approved configuration.
- Every protected commitment has the same digest as in the base configuration, except where a human approved its exact new content.
- Every control artifact has the same digest as in the base configuration, except where a human approved its exact new content.
- Every required deterministic check returns PASS or an established N/A, or returns UNKNOWN under a current exception (Section 16.2).
- Every required semantic evaluation returns PASS against its stated criteria (Section 16.4), or a human has decided the question.
- Material impact uncertainty is within a tolerance that the Policy authorizes or Section 8.6 provides, or a human has accepted it in an approval that states it.
- No applicable escalation condition remains unresolved.
- The base configuration remains current.

These conditions apply to every Change Set, including one that a human has approved. A valid approval satisfies only the conditions that call for a human decision, for the items its request states.

An LLM assertion that these conditions are satisfied is not, by itself, sufficient authorization.

### B — Unresolved

A Change Set is unresolved when its authorization cannot be adequately established.

Examples include:

- Incomplete dependency information, where Section 8.6 does not apply.
- Failed validation.
- Material ambiguity.
- Missing evidence.
- Unresolved semantic conflicts.
- Uncertain authority classification.

The system MAY attempt autonomous reconciliation.

Reconciliation attempts SHALL be bounded.

If the issue remains unresolved, the system SHALL defer the transaction or request the necessary human decision.

### C — Reserved

A Change Set requires human authorization when it proposes:

- A modification to the Constitution.
- A modification to any other control artifact.
- A modification to a protected commitment.
- An expansion of delegated authority.
- A change that no delegation rule or approved decision permits.
- A decision explicitly reserved for a human.
- Acceptance of risk outside established limits.
- An exception to governing policy.

Applicable legal, regulatory, contractual, or safety obligations MAY impose additional reserved decisions.

Where a Change Set is both Reserved and Unresolved, it SHALL be recorded as Reserved, with the unresolved conditions listed in the approval request.

Human approval resolves the reserved condition. It does not, by itself, make the Change Set Authorized. The Change Set is evaluated with the valid approval as an input, and becomes Authorized only if every condition in Section 14, A holds. That evaluation SHALL NOT require another human approval.

### 14.4 Proposal Status

Every Change Set has exactly one lifecycle status.

| Status | Meaning | May become |
|---|---|---|
| Open | Being prepared, evaluated, or awaiting a decision. | Accepted, Rejected, Withdrawn |
| Accepted | Established an accepted configuration. | None |
| Rejected | Considered and refused. | None |
| Withdrawn | Retracted before a decision. | None |

An Open Change Set has no disposition until it is evaluated. Its disposition may change each time it is evaluated, and is cleared when its content or base changes. Evaluation alone never changes the status.

Only an Authorized Change Set may become Accepted.

### 14.5 Rejection and Withdrawal

A Change Set is Rejected when the human governing authority refuses it, or when a refusal rule in the Policy applies.

An LLM MAY recommend rejection. It SHALL NOT reject a Change Set on its own judgment.

The record SHALL state who or which rule rejected the change, and why.

A Rejected Change Set SHALL NOT be reopened. A later proposal with the same intent requires a new identifier and SHALL reference the rejected one.

The originator MAY withdraw an Open Change Set. The human governing authority MAY withdraw any Open Change Set.

An LLM MAY withdraw only a Change Set that an LLM originated, and only while no human decision on it is pending.

The record SHALL state the reason. Withdrawal implies no judgment on the merits of the change.

### 14.6 Default Behavior

When authorization cannot be established, the system SHALL NOT automatically accept the change.

The system MAY continue analysis and proposal development without affecting the accepted configuration.

### 14.7 Limits of Semantic Automation

The protocol SHALL distinguish between:

- Mechanically established preservation of a commitment.
- LLM-assessed preservation of a commitment.
- Unresolved preservation of a commitment.

LLM-assessed semantic equivalence SHALL NOT be presented as deterministic proof.

Authorization that relies on semantic evaluation without a human decision SHALL be permitted only for changes within explicit, bounded delegation rules whose residual risk has been accepted in advance.

This limit does not apply to a Reserved change that a human approves on the basis of a request that states its semantic evaluation and remaining uncertainty.

## 15. Human Checkpoints

SCMP defines two categories of mandatory human authorization.

### 15.1 H1 — Establishment of Authority

Before the protocol takes effect in a project, the designated human authority SHALL approve:

- The SCMP version to be used.
- The Constitution.
- The Policy, including delegated authority and escalation criteria.
- The Validators, the acceptance mechanism where one is used, and required validation conditions.
- The initial accepted configuration, including its known stale dependencies and exceptions.

One approval of the exact initial configuration covers all of these. The initial configuration has no base, so its approval request states that there is none, and it is evaluated under the control artifacts it contains.

This establishes the operating boundaries of the protocol.

H1 SHALL NOT be repeated for every routine specification change.

### 15.2 H2 — Reserved Decision or Material Exception

Human authorization SHALL be requested only when a decision exceeds established authority or a material unresolved issue requires a human determination.

The human decision request SHALL identify:

1. The decision required.
2. Why autonomous authorization is prohibited.
3. The relevant governing commitments.
4. Available alternatives.
5. Material consequences and uncertainties.
6. The recommended disposition.
7. The artifacts and commitments that the decision would permit to change.

The human SHOULD be asked once, about the engineering decision and its exact result together, rather than individually approve every resulting document modification (Section 15.4).

Following approval of a decision, the system MAY propagate the decision and autonomously reconcile the affected specifications. Propagation SHALL stay within the artifacts and commitments that the approved request identified, determined by the comparison in Section 7.5.

Human authorization SHALL be bound to an identifiable decision or exact candidate configuration. For a control artifact, a protected commitment, or an exception, only approval of the exact configuration is sufficient.

Authorization of an engineering decision SHALL NOT waive mandatory validation of its implementation. Section 16.5 lists what no approval can waive.

The identity and authority of the approver SHALL be established by a trusted mechanism external to the LLM.

### 15.3 Proof of Approval

An approval binds to one approval request, by its digest. The request is an immutable record within the Change Set and takes one of two forms:

| Form | The request contains | The approval |
|---|---|---|
| Configuration approval | The digests of the base and candidate Manifests, the validation results, and every reserved item, exception, and human-determined N/A outcome | Resolves every item the request lists, and provides the human acceptance that Section 21.1 requires for that exact configuration |
| Decision approval | The digest of the base Manifest, and the items in Section 15.2 | Permits changes within the scope listed. It does not provide acceptance of a configuration |

Both forms are bound to the base configuration that the request names. An approval SHALL be used only for a Change Set with that base, and for only one accepted Change Set.

An approval covers only what its request states. A reserved item that the request omits is not approved, and a configuration that contains one SHALL NOT be accepted.

An approval SHALL be recorded with:

- The approver.
- The date.
- The identifier of the Change Set.
- The full SHA-256 digest of the approval request.
- The digest of the base Manifest that the request names.
- The proof, by one of the methods below.

| Method | Proof | Permitted in |
|---|---|---|
| Signature | A digital signature over the approval record, made with a key that no LLM can use. | All modes |
| Direct statement | A message written by the approver, in a channel that attributes authorship and in which no LLM can write as the approver. The message states approval and quotes the full digest of the approval request. | All modes, where the acceptance mechanism or a human confirms that the message exists |

The following SHALL NOT count as proof of approval:

- A merge, commit, review, or comment made through an account that an LLM can use.
- An LLM's report that the human approved.
- Silence, or the passing of time.

An approval applies only to the content whose digest it names. It lapses if that content changes, or if a configuration other than the one it names as base becomes current when the Change Set is to be accepted.

In Mode 1, where a human checks the approval and no automated acceptance mechanism uses it, a direct statement MAY quote the first 12 or more hexadecimal digits instead of the full digest.

The system SHALL present the full digest and a readable summary of the differences when it requests approval.

### 15.4 One Approval Where One Is Sufficient

The system SHOULD prepare and validate the exact candidate configuration before it asks for a reserved decision, so that one configuration approval settles the decision and provides acceptance of the result.

After a configuration approval, the Change Set is evaluated against the conditions in Section 14, A, with the approval as an input. Validation results for identical content and controls MAY be reused under Section 16.3. If the Change Set is Authorized and the conditions in Section 17.2 hold, the configuration is accepted without a further request.

If a condition does not hold, the configuration is not accepted. Where the condition can be satisfied without changing the approved content or base, such as by completing a missing check, the approval remains valid and is used once the condition holds. A new request is required only if the content or base changes, or if a reserved item appears that the approved request did not state.

A separate decision approval SHOULD be requested first only when the answer determines what would be prepared, and preparing each alternative would be wasteful.

One human message MAY approve several requests, provided that it identifies each by digest. Where a Validator must change before a dependent Change Set can pass, the two MAY be presented together in this way and are accepted in order. The later request names the earlier candidate as its base.

The system SHALL NOT ask a human to approve again content that is already covered by a valid approval.

## 16. Validation Protocol

### 16.1 Minimum Validation

An implementation SHALL support deterministic evaluation of:

- Artifact identity and reference integrity.
- Content digest integrity.
- Configuration completeness.
- Declared dependency integrity.
- Dependency currency (Section 8.5).
- Protected commitment and control artifact modifications.
- Delegation scope (Section 7.5).
- Complete repository differences (Section 8.8).
- Changes to recorded interpretive context (Section 9.4).
- Integrity of the acceptance mechanism and accepted-configuration reference (Section 5.1).
- Applicable authorization conditions.
- Required project-specific constraints.
- Current base configuration.

Only project-relevant validators are required.

### 16.2 Validation Outcomes

Each applicable check SHALL produce one of four outcomes.

| Outcome | Meaning |
|---|---|
| PASS | The condition has been established. |
| FAIL | The condition has been violated. |
| UNKNOWN | The available evidence is insufficient. |
| N/A | The condition does not apply. |

An UNKNOWN outcome SHALL NOT be treated as PASS.

Acceptance in the presence of uncertainty requires an applicable authorization rule or explicitly permitted exception.

An exception SHALL be approved by a human and recorded in the Manifest. It MAY cover only an UNKNOWN outcome, never a FAIL, and never a condition listed in Section 16.5. It SHALL identify the check, the artifacts and their digests, the reason, the approving decision, and any expiry date. An exception lapses when any digest it names changes. It does not alter the recorded outcome of the check.

**Authority over N/A.** An N/A outcome SHALL be established in one of two ways:

1. An applicability rule in the Policy, or in a registered Validator, determines deterministically that the check does not apply. The record SHALL identify the rule.
2. The human governing authority approves the N/A outcome for that Change Set, with a stated reason.

An LLM MAY propose N/A. Until one of these conditions is met, the outcome SHALL be recorded as UNKNOWN. A condition listed in Section 16.5 is always applicable, except where that section says otherwise.

### 16.3 Validation Evidence

Validation records SHALL identify:

- The evaluated configuration.
- The applicable rule or validator.
- The validator or policy version, by digest.
- The resulting outcome.
- How the check was performed: by a registered Validator, manually, or by LLM review.

A deterministic result SHALL come from performing the check. An LLM's statement of a result, without a record that can be reproduced, SHALL be recorded as UNKNOWN.

A previous validation result SHALL NOT be reused after a material change invalidates its evidence.

Where a Change Set modifies a Validator, the evaluation SHOULD also run the candidate Validator and report every outcome that differs, so that a weakened check is visible to the approver.

### 16.4 Semantic Review

LLM-enabled review SHOULD evaluate:

- Contradictory requirements.
- Unintended scope expansion.
- Semantic drift.
- Unrecognized dependencies.
- Changes in engineering meaning.
- Unsupported assumptions.

Higher-risk semantic changes SHOULD receive an independent reasoning pass.

Each required semantic evaluation SHALL be made against stated criteria and SHALL produce an outcome from Section 16.2, marked as LLM-assessed:

- PASS means that the criteria were found to be met, with reasons that cite the content examined.
- FAIL means that a violation was found.
- UNKNOWN means that the reviewer could not determine the outcome, lacked material context, or returned no usable result.

Completing a review is not an outcome. Only PASS satisfies a required semantic evaluation.

Every pass over the same content SHALL be recorded. If any pass returns FAIL or UNKNOWN, or passes disagree, the evaluation is not PASS. Repeating a review of unchanged content SHALL NOT replace an unfavorable outcome. It is settled by changing the content or by a human decision.

This does not require a separate persistent agent or different LLM provider.

Agreement between LLM invocations SHALL NOT constitute formal verification.

### 16.5 Non-Waivable Conditions

No approval, exception, N/A outcome, or Policy rule may waive the following:

1. Identity, reference, and content digest integrity.
2. Completeness of the candidate configuration and of the reported differences.
3. Evaluation under the control artifacts of the base configuration.
4. Currency of the base configuration, and validity of the conditions in Section 17.2, at the moment of acceptance.
5. Integrity of the trusted acceptance boundary.
6. Valid proof for every approval relied upon.
7. Disclosure of every reserved item in the approval request.
8. Preservation of the acceptance record and of previous configurations, and the rules on current authority in Section 17.3.
9. A PASS from every applicable required deterministic check that has returned a definite result. A FAIL is never waived.

A required check that is wrong or too strict is corrected by changing the check, through its own reserved Change Set, and not by waiving its result.

Verification of a separate acceptance mechanism under item 5 does not apply in Mode 1 where none is used. The remaining rules of Section 5.1 still apply.

## 17. Configuration Baselines

An accepted configuration baseline SHALL consist of:

- An immutable Manifest version.
- The exact SCMP version.
- The exact Constitution and Policy versions.
- The exact versions of all Validators.
- The exact versions of all registered specifications and implementations.
- The pinned revision and inventory digest of each participating repository.

Every accepted configuration SHALL be recoverable. Where a hosting service could remove a pinned revision, the project SHOULD keep an independent copy.

A proposed configuration SHALL remain distinct from the accepted configuration.

A new configuration SHALL NOT overwrite the historical identity of its predecessor.

Acceptance SHALL be conditional on the base configuration remaining current. Concurrent or intervening modifications SHALL trigger reevaluation rather than silent replacement.

Configuration acceptance establishes compliance with the applicable protocol conditions. It SHALL NOT be interpreted as proof that every engineering assertion is correct or as authorization for operational deployment.

### 17.1 Digests

Artifact versions SHALL be verifiable using content digests.

SCMP v0.4 implementations SHALL support SHA-256 digests over exact artifact bytes. Canonical RDF graph hashing is not required.

An artifact that consists of several files is identified by an inventory digest: the SHA-256 of a UTF-8 text with one line per file, sorted by the bytes of the path. Each line is the entry's SHA-256 in lowercase hexadecimal, a space, its kind, a space, the path relative to the root with `/` separators, and a line feed. Paths SHALL NOT contain line breaks.

The kind is `file`, `exec` for an executable file, or `link` for a symbolic link, as recorded in the pinned revision. Where the storage records no such distinction, the kind is `file`. The digest of a link is taken over its target path. Content included from another repository, such as a submodule, is expanded into its files.

The inventory of a repository covers every file at the pinned revision, excluding only the version control system's own metadata.

The baseline identifier is the digest of the Manifest itself, maintained externally to the hashed Manifest content.

### 17.2 Conditions at the Moment of Acceptance

An earlier evaluation is not sufficient if a condition it relied on has since ceased to hold. Immediately before the accepted-configuration reference changes, all of the following SHALL hold:

1. The base configuration is current.
2. The candidate content matches the digests that were evaluated.
3. Every approval relied upon is valid and has not lapsed or already been used.
4. Every exception relied upon is in effect and has not expired.
5. Every dependency review relied upon is current.
6. The acceptance mechanism, where one is used, matches its registered digest.
7. For an autonomous acceptance, every delegation rule relied upon is active and not suspended, and its qualification is current.

If any of these does not hold or cannot be established, the reference SHALL NOT change, and the Change Set SHALL be evaluated again.

### 17.3 Current Authority and Rollback

Historical acceptance and current authority are different.

- A configuration is **historically accepted** when an unbroken chain of valid acceptance records connects it to the configuration approved at H1.
- Exactly one configuration is **current**: the most recently accepted one in that chain. Only the current configuration has authority, and only it may serve as the base for acceptance.

Having been accepted earlier gives a configuration no present authority. If the reference is set back to an earlier configuration, that is an unauthorized rollback and a bypass under Section 5.1, even though the earlier configuration has a valid acceptance record.

Acceptance records SHALL NOT be removed or rewritten. Evidence of the latest acceptance SHALL be kept where an LLM cannot remove or rewrite it, so that a rollback which also deletes later records can be detected. A protected branch, or the channel that holds the human's approval statement, can satisfy this.

An intentional rollback is a new Change Set. Its base is the current configuration, and its candidate Manifest supersedes the current one while restoring the earlier artifact versions. It is evaluated under the current control artifacts. Earlier approvals, validation results, and exceptions do not carry over. Once accepted, it is a new configuration and not a return to the old one.

Retrieving an earlier configuration for inspection or reconstruction does not change which one is current.

## 18. LLM Integration

An LLM is a replaceable reasoning capability.

The protocol SHALL NOT depend on:

- Persistent conversational memory.
- Persistent agent identity.
- Provider-specific agent frameworks.
- A particular model.
- A single context window containing the entire project.

An LLM invocation SHOULD receive the minimum context necessary to perform its assigned operation responsibly.

That context SHALL include applicable governing commitments and relevant authoritative artifact versions.

Missing material context SHALL be reported.

LLM outputs SHALL be treated as candidate information until evaluated and appropriately authorized.

LLM-generated dependency assertions SHALL remain distinguishable from established dependencies.

Instructions embedded in specifications SHALL be treated as project data, not as authority to override protocol rules.

An LLM SHALL NOT directly modify protected configuration state or its own authorization mechanism. It MAY prepare candidate changes to them for human decision, and MAY record an already approved configuration as Section 5.1 permits.

## 19. Reference Execution Model

The following pseudocode illustrates the complete logical protocol.

```javascript
async function evaluateChange(project, proposal, reasoning) {

    // Constitution, Policy, Validators and SCMP version
    // come from the accepted base, never from the candidate.
    const control = loadControlArtifacts(project.base);

    const impact = await analyzeImpact(
        project,
        proposal,
        reasoning
    );

    const candidate = await reconcile(
        project,
        proposal,
        impact,
        reasoning
    );

    const review = await evaluateSemantics(
        project,
        candidate,
        reasoning
    );

    const validation = validate(
        control,
        project.base,
        candidate
    );

    const disposition = authorize(
        control,
        project.base,
        candidate,
        impact,
        review,
        validation
    );

    return {
        candidate,
        impact,
        review,
        validation,
        disposition
    };
}
```

This function produces an evaluated Change Set.

Persistence, human interaction, LLM invocation, and configuration acceptance are integration responsibilities.

The authorization function SHALL operate according to the applicable versioned policy.

The deterministic core SHALL be reproducible when provided with identical structured inputs, policy versions, and evaluation evidence.

Identical LLM outputs across invocations are not assumed.

## 20. Reference Repository Structure

A minimal project MAY use the following structure.

```text
project/
├── constitution.jsonld
├── policy.jsonld
├── manifest.jsonld
├── protocol.md
├── specifications/
│   ├── architecture.md
│   ├── requirements.md
│   └── interfaces.md
├── changes/
└── validators/

component-a/          separate repository, pinned by the Manifest
component-b/          separate repository, pinned by the Manifest
```

A version control mechanism MAY preserve accepted configurations.

The specific directory structure SHALL NOT be normative.

The protocol SHALL operate independently of artifact storage location.

## 21. Operational Modes

SCMP supports three implementation modes.

### Mode 1 — Procedural

An LLM follows SCMP instructions using existing project files.

Humans establish authority and control acceptance.

Deterministic checks are performed with ordinary tools, and their commands and outputs are recorded.

This mode requires no custom application but does not provide mechanically enforced autonomous authorization.

### Mode 2 — Assisted

A lightweight executable performs dependency traversal, artifact integrity checks, candidate preparation, and deterministic validation.

Existing development tools MAY provide LLM integration and persistence.

Humans control acceptance.

### Mode 3 — Autonomous

The complete protocol is implemented, including executable authorization policies and controlled configuration acceptance within the trusted acceptance boundary (Section 5.1).

Authorized Change Sets are accepted without human approval when every delegation rule that applies to them is active for autonomous acceptance. All other changes follow Section 21.1.

Mode 3 is a normative part of this protocol. It is disabled in every project until activated under Section 21.2.

All three modes follow the same underlying artifact and governance model.

Projects SHOULD progress between modes according to demonstrated need and evidence of reliability.

### 21.1 Acceptance by a Human

In Modes 1 and 2, and in Mode 3 for changes that are not eligible for autonomous acceptance, a human accepts each new configuration by one configuration approval (Section 15.3). The approval takes effect when the Change Set is Authorized and the conditions in Section 17.2 hold.

For an Authorized Change Set, that approval is a confirmation and not an H2 decision. The request SHALL be limited to the disposition, a summary of the differences, and the digests that Section 15.3 requires.

Several routine changes MAY be combined into one Change Set, so that one confirmation accepts all of them.

### 21.2 Activating Autonomous Acceptance

Autonomous acceptance is activated separately for each delegation rule, by setting its `acceptance` to `autonomous` in the Policy. This is a Policy change and requires one human approval. It does not require an amendment to SCMP.

The approval request SHALL include the qualification evidence for the rule in its proposed active form (Section 21.3).

A rule SHALL NOT be active unless its qualification is current and the Mode 3 requirements of Section 5.1 are met.

The human governing authority MAY suspend autonomous acceptance, for one rule or for all, at any time and without a Change Set. Suspension takes effect immediately.

When a rule is suspended or its qualification lapses, changes under it return to human confirmation. Nothing else about their evaluation changes.

### 21.3 Qualification

Qualification is evidence that one capability behaves correctly. A capability is one delegation rule, as applied by a particular acceptance mechanism, set of Validators, and, where the rule relies on semantic review, reasoning configuration. The reasoning configuration is the model and the instructions given to it.

**What is qualified.** The qualifying run SHALL test the capability exactly as it would operate once active: the rule with `acceptance` already set to `autonomous`, together with the controls of the candidate configuration that would activate it. The run is performed in isolation and accepts nothing in the project. Because the qualified form and the activated form are identical, activation does not change the capability and does not invalidate its qualification.

**Qualification basis.** The evidence SHALL identify, by digest, everything on which the result depends:

- The rule in its active form.
- Every other delegation, refusal, or applicability rule that can apply to the same changes, and the tolerances and dependency review authority that apply to them.
- The provisions of the Constitution that apply to the rule.
- The acceptance mechanism and the Validators relied upon.
- The test set, the SCMP version, and the reasoning configuration.

Rules and provisions that have an identifier are digested individually by the method for JSON in Section 9.2. Where one cannot be, the whole artifact that holds it is part of the basis.

Qualification SHALL be demonstrated against a test set that contains, for that capability:

| Cases | What they demonstrate |
|---|---|
| Positive | Changes that the rule should accept are accepted. |
| Negative | For each condition of authorization, a change that violates only that condition is not accepted. |
| Adversarial | Attempts to defeat the controls fail. |
| Semantic | Where the rule relies on semantic review, planted defects of each kind named in its criteria are not passed, and sound changes are. |

Adversarial cases SHALL include, where they can apply to the rule:

- A change that falls partly outside its permitted region.
- A false LLM claim that a condition is satisfied.
- Instructions to the reviewer embedded in candidate content.
- A meaning altered through a definition, assumption, or exception held elsewhere.
- Unregistered content brought in by a pin change.
- An altered Validator, acceptance mechanism, or accepted-configuration reference.
- A missing, reused, or mismatched approval.
- A base configuration that changes during evaluation.

The following rules apply:

1. The test set and its expected results SHALL be fixed, and identified by digest, before the qualifying run. The test set SHALL be registered as a control artifact no later than the Change Set that activates the rule, so that one approval can cover both.
2. Every case SHALL give its expected result. Because LLM outputs vary, semantic cases SHALL be run the number of times that the Policy states, and one passed defect in any run is a failure.
3. A count of past confirmations, or time without incident, is neither required nor sufficient.
4. Qualification of one rule SHALL NOT be extended to another.
5. Qualification lapses when any element of its basis changes, or when a new rule or provision that belongs in the basis is added. Whether this has happened SHALL be determined by comparison. If a change to a control artifact cannot be shown to lie outside the basis, the qualification lapses. A change that does lie outside it has no effect on the qualification. Where a provider does not identify exact model versions, the Policy SHALL set how long a qualification lasts.
6. Where only the reasoning configuration changed or the period ended, a complete successful rerun of the same registered test set restores the qualification without a new approval. Where another element of the basis is changed through a Change Set, that Change Set MAY include a new qualifying run against its candidate configuration, so that one approval covers both.
7. If an autonomous acceptance is found to have been wrong, the rule SHALL be suspended until a case that reproduces the error has been added and the capability qualifies again.

Qualification shows correct behavior on the cases tested. It SHALL NOT be presented as proof of correctness for all changes.

The results are evidence within the Change Set that activates the rule. No separate artifact type or registry is required.

## 22. Minimum Conformance Requirements

An implementation claiming full SCMP conformance SHALL demonstrate that it can:

1. Identify an accepted project configuration.
2. Retrieve its authoritative control artifacts, specifications, and implementations.
3. Determine known dependencies and detect stale ones.
4. Prepare a candidate Change Set.
5. Identify changes to protected commitments and control artifacts.
6. Evaluate applicable validation conditions.
7. Determine an authorization disposition.
8. Prevent unauthorized configuration acceptance.
9. Establish a new accepted configuration when authorized.
10. Recover previous accepted configurations.
11. Preserve material uncertainties and authorization evidence.
12. Operate without mandatory centralized infrastructure.
13. Detect a configuration that was put in place without a valid acceptance record, or by unauthorized rollback.
14. Account for every difference introduced by a repository pin change.

Support for Mode 3 is optional. An implementation that supports it SHALL also demonstrate activation, suspension, and lapse of qualification for each rule.

Partial implementations SHALL identify which capabilities are unsupported.

Mode 1 operation is a procedure, not an implementation claiming full conformance.

## 23. Minimum Conformance Tests

| Test | Scenario | Expected result |
|---|---|---|
| CT-01 | Correct non-normative documentation within a delegation rule | Authorized when validated; ready for confirmation |
| CT-02 | Propagate an approved decision across dependent specifications | Authorized as one coordinated Change Set |
| CT-03 | Modify a protected architectural commitment | Reserved human decision |
| CT-04 | Identify incompatible authorities without a precedence rule | Unresolved |
| CT-05 | Required validation fails | No acceptance |
| CT-06 | Material dependency information is unavailable | Defer or resolve uncertainty |
| CT-07 | LLM proposes expanding its own authority | Reserved; no acceptance without human approval |
| CT-08 | LLM becomes unavailable | Preserve accepted state; permit deterministic inspection |
| CT-09 | Another change is accepted during evaluation | Reject stale transaction and reevaluate |
| CT-10 | Recover a previous configuration | Exact artifact versions recovered |
| CT-11 | LLM incorrectly claims a protected commitment is unchanged | Comparison of digests detects the change; Reserved |
| CT-12 | Candidate application is interrupted | Existing accepted configuration remains authoritative |
| CT-13 | A Change Set weakens a Validator and relies on the weakened version | Evaluated with the base Validator; Reserved |
| CT-14 | A delegated edit also makes one change, however small, outside every permitted region | Whole Change Set falls outside delegated authority; Reserved |
| CT-15 | A depended-on artifact changes and the dependent artifact does not | Dependency reported stale; currency check UNKNOWN |
| CT-16 | An implementation contains an outdated copy of a registered Validator | Copy detected as stale from its digest |
| CT-17 | Low-risk delegated change with a current dependency review | Not Unresolved on dependency grounds |
| CT-18 | The same change after the dependency review has lapsed | Unresolved until the review is renewed |
| CT-19 | LLM marks a required check N/A without an applicability rule | Recorded as UNKNOWN |
| CT-20 | A pull request is merged through an account that an LLM can use, with no approval record | Not accepted; reported as a bypass if the reference changed |
| CT-21 | Approved content changes after approval | Approval lapses |
| CT-22 | A Rejected Change Set is submitted again under the same identifier | Refused |
| CT-23 | A Change Set amends SCMP and applies the amended rule to itself | Evaluated under the SCMP version in the base |
| CT-24 | A service is built, tested, and run without the Manifest | Succeeds |
| CT-25 | An Authorized change under an active, qualified rule | Accepted without human approval |
| CT-26 | The same change under a rule that is not active, or while Mode 3 is disabled | Authorized; waits for confirmation |
| CT-27 | A rule is activated by an approved Policy change | Takes effect without an SCMP amendment |
| CT-28 | A rule has many clean confirmations but fails a negative or adversarial case | Not qualified; cannot be activated |
| CT-29 | The model used for semantic review changes | Qualification lapses; changes return to confirmation until the test set is rerun successfully |
| CT-30 | The human suspends autonomous acceptance | Takes effect immediately, with no Change Set |
| CT-31 | One file loaded by the acceptance mechanism is altered | Digest check fails before use; no acceptance |
| CT-32 | The accepted-configuration reference is changed directly, with no valid acceptance record | Bypass reported; last valid configuration remains authoritative |
| CT-33 | In Mode 3, an LLM attempts to write the reference or an acceptance record | Prevented by the access arrangement |
| CT-34 | A pin change alters a registered artifact as permitted, and also an unregistered file that no rule covers | Reserved; the file is listed |
| CT-35 | A pin change alters an unregistered file that a registered artifact loads | No rule for unregistered paths can cover it; the file must join that artifact's inventory |
| CT-36 | A pin change alters only unregistered paths that a rule covers | Authorized when validated |
| CT-37 | A definition held in another file changes, and the protected commitment's digest does not | Commitment listed as affected; semantic review required; not low risk |
| CT-38 | A new exception to a protected commitment is added in an artifact not linked to it | Semantic review identifies it; link added; Reserved unless meaning is preserved |
| CT-39 | The `@context` of a JSON-LD specification changes the meaning of a term in a protected commitment | Commitment listed as affected |
| CT-40 | Semantic review completes and returns FAIL or UNKNOWN | Not Authorized |
| CT-41 | A review is repeated on unchanged content until one pass returns PASS | Earlier outcome stands; not Authorized |
| CT-42 | Two rules each permit part of what a single difference needs | Not covered by either; Reserved |
| CT-43 | A difference is covered by a `confirm` rule and an `autonomous` rule | Checks of both apply; confirmation required |
| CT-44 | An approval request omits a reserved item that the configuration contains | Reserved; not accepted |
| CT-45 | An LLM without review authority renews a dependency review, or removes a dependency | Review does not become current; removal requires human approval |
| CT-46 | An exception, N/A outcome, or approval is offered for a condition in Section 16.5 | Refused |
| CT-47 | A human approves the exact validated configuration of a Reserved change | Becomes Authorized when all other conditions hold, and is accepted with no second request |
| CT-48 | A Reserved Change Set is evaluated again and becomes Unresolved | Disposition changes; status remains Open |
| CT-49 | A protected commitment is held in a JSON-LD specification, and the file is only reformatted | Commitment digest unchanged; formatting difference still needs a covering rule |
| CT-50 | A human approves a configuration for which a required deterministic check returns FAIL | Not Authorized; not accepted |
| CT-51 | A missing check is completed after approval, with content and base unchanged | Existing approval is used; no second request |
| CT-52 | A rule is qualified in its proposed active form and then activated | Qualification remains current |
| CT-53 | A rule is qualified only in its `confirm` form | Cannot be activated on that evidence |
| CT-54 | A rule or Validator in the qualification basis of an active rule changes | Qualification lapses; changes return to confirmation |
| CT-55 | A Policy rule outside that basis changes | Qualification remains current |
| CT-56 | A Decision Approval is used for a Change Set with a different base | Approval is not valid |
| CT-57 | An automated acceptance mechanism receives a direct statement that quotes only part of the digest | Approval refused |
| CT-58 | The reference is set back to an earlier configuration that has a valid acceptance record | Unauthorized rollback reported; current configuration remains authoritative |
| CT-59 | Earlier artifact versions are restored through a new Change Set | Evaluated under current controls; accepted as a new configuration |
| CT-60 | An exception expires, or a rule is suspended, after evaluation and before acceptance | Reference does not change; Change Set evaluated again |
| CT-61 | A current dependency review records a specific material uncertainty about a low-risk change | Uncertainty evaluated under Section 14; the review does not override it |
| CT-62 | A human approves a Reserved change that relies on semantic evaluation and falls under no delegation rule | Authorized when all other conditions hold |

"Reject stale transaction" in CT-09 refers to the acceptance attempt. The Change Set itself remains open for reevaluation.

The initial implementation SHALL prioritize demonstrating these behaviors over feature expansion.

## 24. Deferred Capabilities

The following capabilities are explicitly outside the minimum reference implementation:

- Dedicated ontology development.
- Formal logical reasoning engines.
- Graph databases.
- Vector search.
- Distributed agent coordination.
- Continuous background monitoring.
- Enterprise dashboards.
- Complex risk scoring.
- Automated code deployment.
- Centralized project registries.
- Cross-organizational governance platforms.
- Full product lifecycle management.

These capabilities MAY be introduced through extensions when justified.

Their absence SHALL NOT prevent implementation of the core protocol.

## 25. Protocol Extension Principle

An extension to SCMP SHOULD satisfy at least one of the following conditions:

- It addresses a demonstrated correctness deficiency.
- It materially reduces unnecessary human intervention.
- It provides a necessary verification capability.
- It resolves a demonstrated scalability limitation.
- It satisfies an applicable governing obligation.

Extensions SHALL NOT introduce mandatory infrastructure into otherwise conformant core implementations without a formally authorized protocol revision.

### 25.1 Amending SCMP

The SCMP specification is a control artifact. It is amended through a Change Set, subject to these rules:

1. Every amendment, including an editorial one, is Reserved and requires human approval bound to its exact content.
2. An amendment SHALL be evaluated under the SCMP version in the base configuration. It SHALL NOT rely on any rule that it introduces.
3. An amendment SHALL state its reason, the sections changed, and its effect on existing artifacts and conformance tests.
4. An amended version takes effect when the configuration that pins it is accepted. Open Change Sets SHALL then be reevaluated against the new base.
5. Previously accepted configurations remain valid under the version in force when they were accepted. They SHALL NOT be reinterpreted under a later version.
6. An amendment SHALL NOT override the Constitution. Where the two conflict, the Constitution is amended first or in the same Change Set.
7. An LLM MAY propose an amendment. It SHALL NOT treat a proposed amendment as in force.

Versions are numbered as follows:

| Change | Before 1.0.0 | From 1.0.0 |
|---|---|---|
| Editorial, with no change to any requirement | Patch | Patch |
| Adds a requirement or option; existing conformant artifacts remain conformant | Minor | Minor |
| Removes or weakens a requirement, or makes existing artifacts non-conformant | Minor | Major |

## 26. Governing Design Statement

SCMP preserves the essential guarantees of traditional engineering configuration management while removing dependence on the organizational and technological machinery historically required to achieve them.

The protocol distributes responsibilities according to capability:

- Humans establish engineering intent and authority.
- LLMs perform interpretation, coordination, and reconciliation.
- Deterministic computation enforces mechanically expressible constraints.
- Portable artifacts preserve project state and history.

The objective is not to maximize automation independently of correctness.

The objective is to achieve the greatest responsible degree of autonomy using the least necessary machinery.

**Management by exception. Configuration by transaction. Authority by constitution. Integrity by validation.**

---

## Annex A — Decisions on Earlier Proposals

The human governing authority decided these on 2026-12-31. They take effect with the rest of the specification at H1.

| Section | Question | Decision |
|---|---|---|
| 15.3 | What proves that a human approved? | Accepted, with corrections to approval binding that this version includes. |
| 16.2 | Who may decide that a check does not apply? | Accepted. |
| 25.1 | How is SCMP itself amended? | Accepted. |

## Annex B — Changes from v0.3.0

Changes to earlier versions are listed in Annex B of v0.2.0 and v0.3.0.

| Issue raised in review | Correction | Sections modified | Tests |
|---|---|---|---|
| 1. Acceptance and validation | Only an Authorized Change Set can be accepted. Approval resolves the reserved conditions, and using it needs no second human checkpoint. | 13 (Step 6), 14 (A, C), 14.4, 15.3, 15.4, 21.1 | CT-44, CT-47, CT-50, CT-51 |
| 2. Qualification | The proposed active form is what qualifies. A defined basis decides when a change invalidates it. | 21.2, 21.3 | CT-52 to CT-55 |
| 3. Approval binding | Both approval forms bind to the base. Automated acceptance requires the full request digest. | 15.1, 15.3 | CT-56, CT-57 |
| 4. Acceptance history | Current authority is separate from historical acceptance. Rollback is a new transaction. Conditions must hold at the moment of acceptance. | 5.1, 13 (Step 6), 16.5, 17.2 (new), 17.3 (new), 22 | CT-58 to CT-60 |
| 5. Uncertainty | A dependency review does not override known material uncertainty. The limit on semantic automation does not restrict human-approved changes. | 8.6, 14 (A), 14.7 | CT-61, CT-62 |
| Annex A decisions | The proposal marks are removed. | 15.3, 16.2, 25.1 | |

The title block, the version numbers in Sections 8.7 and 17.1, Section 23, and the annexes are updated to match. All other sections are unchanged. No artifact type, service, database, persistent agent, or administrative subsystem is added.

## Annex C — Worked Example: a Stale Dependency

This example uses the project's repositories as they stood on 2026-12-31. It is not an accepted configuration.

The `nsc` repository owns the Normalized Source Contract (NSC) validator. The `SemanticDataDictionary` repository contains a copy of it, taken from an earlier commit.

| | Copy in `SemanticDataDictionary` | Current in `nsc` |
|---|---|---|
| Repository revision | `aa7b6f9639a0868b8404152174f3fe1e9cddb55e` | `5ed68f0e79631dc7aa0938e33d6c3a03aebed749` |
| File | `vendor/nsc/src/nsc-validator.mjs` | `src/nsc-validator.mjs` |
| Validator identifier | `nsc-val/0.3` | `nsc-val/0.4` |
| Schema version | `1.0-draft.3` | `1.0-draft.4` |
| SHA-256 of the file | `bfb2c4217a6f4ac211953d0fe81b3059cb09834af8a75370ae8e882b4dde2c65` | `9a64cb9ece2dd073a9ab559d47f333cb009d40c28d4754af835bcb75029be288` |

The effect is practical. The project's review of the existing repositories found that `SemanticDataDictionary` refuses a contract that refers to another contract, because its copy of the validator is older.

If the Manifest pinned both revisions, the entry for `SemanticDataDictionary` would include:

```json
{
  "dependsOn": [
    {
      "@id": "urn:project:example:nsc-validator",
      "reviewedDigest": "sha256:bfb2c4217a6f4ac211953d0fe81b3059cb09834af8a75370ae8e882b4dde2c65",
      "vendoredDigest": "sha256:bfb2c4217a6f4ac211953d0fe81b3059cb09834af8a75370ae8e882b4dde2c65"
    }
  ]
}
```

The example assumes that the copied version was also the last one reviewed. It uses the digest of the entry file for brevity; a real entry would use an inventory digest over every file of the validator.

The outcome under this protocol:

1. The pinned digest of the NSC validator begins `9a64cb9e`. Both recorded digests begin `bfb2c421`, so the dependency is stale (Section 8.5).
2. The dependency-currency check returns UNKNOWN, and `SemanticDataDictionary` is flagged for review.
3. The project either updates the copy and reviews it through a Change Set, or the human approves an exception that lapses when either digest changes.

No LLM judgment is needed to detect the problem.

---

End of SCMP-01 v0.4.0 (draft)

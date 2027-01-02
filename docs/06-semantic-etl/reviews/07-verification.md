# Verification and readiness for CS-003

**Recommendation — keep CS-002 in force.** The accepted configuration can be reproduced. No CS-003 manifest, change set or approval request was present at the reviewed snapshot. The evidence below covers the accepted versions and documents the checks still required when the candidate is frozen.

## Scope and method

The review used [Ariadne 90370cf](https://github.com/Skreen5hot/ariadne/tree/90370cf09bff1bab45d00a67a3bb9ea2e8da98d2/docs/06-semantic-etl) for the protocol, review materials and [CS-002 record](../scmp/config/changes/CS-002/README.md). The **inventory check** used separate clean Git checkouts of all six revisions in the [accepted Manifest](../scmp/config/manifest.jsonld). The tests ran in disposable copies to keep generated files out of the inventory. Linux, Node 24.22.3. All input was synthetic or already in the repositories.

| Repository | Exact accepted commit | Command | Observed result |
|---|---|---|---|
| BIBS | `3d3d51e94ffd4dd64fa86bce8d268a0474f3fe5e` | `node test/run.mjs` | 1,139 passed |
| nsc | `5ed68f0e79631dc7aa0938e33d6c3a03aebed749` | `node test/run.mjs` | 3,173 passed |
| cism2nsc | `12d7a958a645c04d6ff4cc0cd31b653b09a3a0bb` | `node test/run.mjs` | 12,664 passed |
| SemanticDataDictionary | `aa7b6f9639a0868b8404152174f3fe1e9cddb55e` | [Policy](../scmp/config/policy.jsonld), 14 commands below | See results below |
| edge-project-store | `04c8328d9b632fe9df07747e8b6c7ce24e28f00a` | `npm run check` | Four generation checks and 160 tests passed, 0 skipped |
| ariadne | `37ac917ce04cb91488cc96a590f024c4043da79d` | `python3 -m pytest -q -rs tests` | 486 passed, 4 skipped, 1 failed. See E-PC below. |

The last two commands are supplemental. Neither is listed in the current service-suite policy. First attempts under restricted execution blocked child-process output and browser sockets. Repeating in isolated copies with subprocess access resolved those environment errors. These results do not establish conformance of proposed service revisions.

## Configuration replay

The validator returned **exit 0, 71 PASS, 13 UNKNOWN, 0 FAIL**. It verified 734 historical path differences and 211 changed Manifest values. All 84 result lines match [the recorded output](../scmp/config/changes/CS-002/validation.txt). Only the summary runtime differs from Node 22.24.0 in the historical run.

Before replay, the validator digest matched `dec2bc9a16a076005b59f191a3127a35b38b5984f3e1bd3392c1a2c095f0cad6`. The policy digest is `ed6eff3577257abf0f9c649feec72014d1e80ac0bb1486a4f83702d37c0949c0`. Independent file checks confirmed that CURRENT, the accepted copy, working Manifest and CS-002 candidate agree on `2e5373580199fec2832ef053a91c2978ceb015669b23ffe3f0aeab091de9069c`. Base, approval request, validation report and recorded approval references agree. This checks the records internally. It does not authenticate a private message.

To reproduce, use Bash with `cfg` set to the absolute path of `docs/06-semantic-etl/scmp/config` in the review snapshot. In a separate working directory, put the six checkouts in `pins/<repository>`, one empty directory in `empty`, and a second SDD checkout in `base-sdd`. Run `node src/test/site.mjs` in that second checkout to reproduce the historical ignored build outputs. Keep the candidate checkout clean.

```bash
args=()
for repo in BIBS nsc cism2nsc SemanticDataDictionary ariadne edge-project-store
do
  args+=(--repo "$repo=pins/$repo")
done
node "$cfg/validators/scmp-check.mjs" --config "$cfg" \
  --manifest "$cfg/manifest.jsonld" \
  --base "$cfg/accepted/894f2289689e.manifest.jsonld" \
  --change "$cfg/changes/CS-002/change-set.jsonld" "${args[@]}" \
  --base-repo SemanticDataDictionary=base-sdd \
  --base-repo ariadne=empty --base-repo edge-project-store=empty
```

**Negative control.** Replacing only the Ariadne checkout with `90370cf` correctly produced exit 1, 68 PASS, 13 UNKNOWN and 3 FAIL on revision, inventory and complete differences. The later snapshot adds 75 paths and modifies two relative to `37ac917`, including the first three review files. These 77 paths are a snapshot comparison. Regenerate the list for the actual next pin, including later review files.

**Exception exposure.** All 13 UNKNOWN results concern dependency currency. Eight concern SDD and its vendored or replay copies. The other five cover NSC identity → NSC, SDD projection → NSC, Graph Pattern Standard → SDD specification and decisions, and ERS Appendix A → ERS. Twelve distinct exceptions cover those checks, including one for two replay engines. Recheck each named digest under SCMP §16.2. Also address dropped or unrecorded links in the Manifest's `incompleteDependencyInformation`, including the SDD copy of EPS, NSC-GEN extensions, ontology releases and missing architecture texts.

## SDD regression evidence

All 14 commands passed after the browser rerun described below. Full history and tags were available for replay. The browser harness uses a local server. Package Playwright 1.62.1 was kept outside the repository. Test commands are relative to the SDD root.

| Command | Observed result |
|---|---|
| `node tools/run-witnesses.mjs` | 644 passed, 0 skipped |
| `node src/test/witnesses.mjs` | 281/281 passed |
| `node src/test/schemas.mjs` | Passed |
| `node tools/registry-check.mjs` | 557 rows recomputed, all 555 governed files listed |
| `node tools/witness-check.mjs` | 261 files, 5,409 embedded digests. Seven rerun inventory references lack standalone inventory fixtures. |
| `node tools/oracle-check.mjs` | 52 reports checked against oracle-v1 |
| `node tools/citations.mjs` | 345 citations and six mirrored rows checked |
| `node tools/vendor-check.mjs` | All six sets matched their internal pins |
| `node src/test/project-mode.mjs` | 46/46 passed |
| `node src/test/site.mjs` | 165/165 passed |
| `node harness/h-o2.mjs` | Three checks passed including a positive control, 644 guarded cases and zero application network attempts. Local Node guard only. |
| `node tools/build-site.mjs` | 2,652,296 bytes, 113 modules |
| `node harness/h-o1.mjs` | 144/144 passed on Chromium 151.0.7922.34, exit 0 |
| `node harness/h-o3.mjs` | First run 24/25. Matched browser rerun 25/25 passed, exit 0. |

The first H-O3 run with system Chromium 156.0.8078.79 failed W-PRJ-Δ14 while the harness navigated to the intentional HTTP 404 at `judge-not-the-app` in `harness/h-o3.mjs`. The failure occurred before the intended deletion and recovery assertion. The unchanged harness passed the same scene and every other H-O3 check with Playwright’s matched Chromium Headless Shell 151.0.7922.34. Keep this browser dependency explicit in the run record.

### Independent checks across service boundaries

Run `node service-probes.mjs /path/to/pins` with [the probe script](service-probes.mjs) and the exact checkouts above. All four format cases and three inventory comparisons reproduced the baseline. Exit 0 means the known mismatches were observed. It does not imply compatibility.

**Internal pins and upstream versions answer different questions.** For every relative path listed in the SDD vendor folder’s `PROVENANCE.md`, compare its bytes to the same path in the upstream checkout above. The 10 EPS files match exactly. Eight of 18 NSC files differ, as do 14 of 47 files in the test-only NSC-GEN copy. These counts include provenance files. This explains why a successful vendor check can coexist with stale dependencies.

**R-S25 is a separate compatibility gate.** Pass the same bytes to NSC's `NSCValidator.validate` and SDD's `src/core/parse.mjs` function `detectFormat`. Use the NSC fixtures under `test/fixtures`. For the last two rows reproduce the `targetEntity` edit and digest recomputation in `test/cli.test.mjs` FR-504. The only difference between those rows is the set of target bytes supplied to NSC.

| Source | NSC readiness | SDD format detection |
|---|---|---|
| `jira.clean.json` (1.0) | ready | `nsc/1.0` |
| `eg.library.json` (1.1) | ready | `E-USAGE` |
| External reference, target omitted | blocked, NSC-X08 | `E-USAGE` |
| External reference, pinned `eg.roster.json` supplied | ready | `E-USAGE` |

Changing the validator alone leaves format detection in place. For SDD R-S25 and the NSC-GEN handoff, require independent evidence for version handling, target supply, diagnostics, and replay of existing saved work before accepting a repair.

## Supplemental Ariadne finding

Python 3.12.14 and pytest 9.2.0 yielded the same result on clean copies of both Ariadne revisions. The four skips concern missing E-PC outputs or empty input cases. The failure is `tests/e-pc/test_annotator_tool.py::test_generated_tool_is_current`. Rebuilding the page on Linux changes its embedded ValueNet `SHA256SUMS` digest from `0cee915b86a0…` to `89861ced4f54…`. The former matches CRLF bytes and the latter the LF checkout. In a third temporary copy, changing only that input's line endings to CRLF made the individual test pass. The failure remains recorded for the unmodified revisions. Resolve in E-PC without silently regenerating frozen artifacts.

## Acceptance assessment

1. **Resolve where the authoritative Manifest lives.** [SCMP §8.8](../scmp/SCMP-01-v0.4.0.md#88-repository-pin-changes) excludes its host repository from pinning. Ariadne contains the published Manifest and is itself pinned to an earlier revision predating that directory. If this is a mirror, record the authoritative location. Otherwise reconcile the hosting rule before moving the pin. The validator does not settle this question.
2. **Freeze the exact candidate under the base controls.** List every changed path, reviewed dependency, new and lapsed exception, unresolved reference and user-visible effect. Confirm how the policy covers Ariadne and EPS. Its deterministic N/A rule applies to unchanged inventories or no base. A missing command by itself does not establish an exemption.
3. **Rerun on candidate checkouts.** Preserve clean inventories, including the base. Run the configuration validator and applicable service suites in fresh copies. Keep draft model results, service regressions and real-data evidence distinct. Any required definitive failure prevents acceptance under §16.5.
4. **LLM-assessed candidate semantic review — UNKNOWN.** The candidate's stated intent versus actual changes, impact on protected commitments, disclosure of observable changes, and absence of undisclosed scope are all unverified without the candidate and approval request. Under §16.4 retain every pass and finding. Use a reviewer independent of the candidate author.
5. **Keep review separate from acceptance.** Mode 1 permits progressing the review and recording recommendations. The [Constitution](../scmp/config/constitution.jsonld) reserves pin changes, control changes and exceptions. Its proof clause identifies the originating project channel and at least 12 hexadecimal digits of the request digest. A repository commit cannot stand in for that evidence.


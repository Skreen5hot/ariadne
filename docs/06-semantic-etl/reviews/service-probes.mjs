// Read-only cross-service checks for the CS-002 pins. Run on disposable,
// trusted checkouts. These assertions characterize the current mismatch.
// A repair should change the expectations in a separately reviewed revision.
// Usage: node service-probes.mjs path/to/pins
import { strict as assert } from 'node:assert';
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

if (process.argv.length !== 3) throw new Error('Usage: node service-probes.mjs path/to/pins');
const root = resolve(process.argv[2]);
const sdd = join(root, 'SemanticDataDictionary');
const nsc = join(root, 'nsc');
const { NSCValidator: validator } = await import(pathToFileURL(join(nsc, 'src/nsc-validator.mjs')));
const { detectFormat } = await import(pathToFileURL(join(sdd, 'src/core/parse.mjs')));
const fixture = name => readFileSync(join(nsc, 'test/fixtures', name + '.json'));

const library = fixture('eg.library');
const target = fixture('eg.roster');
const contract = JSON.parse(library);
const roster = JSON.parse(target);
// Adapt the external reference case in nsc/test/cli.test.mjs FR-504.
contract.entities[0].attributes[2].value.targetEntity = {
  contract: { contractId: roster.contractId, sha256: validator.hash(roster) },
  entity: 'ent:group',
};
contract.provenance.contractSha256 = validator.hash(contract);
const external = Buffer.from(JSON.stringify(contract));

for (const [name, bytes, targets, readiness, expected] of [
  ['v1.0', fixture('jira.clean'), [], 'ready', 'nsc/1.0'],
  ['v1.1', library, [], 'ready', 'E-USAGE'],
  ['v1.1 without target', external, [], 'blocked', 'E-USAGE'],
  ['v1.1 with target', external, [target], 'ready', 'E-USAGE'],
]) {
  const report = validator.validate(bytes, { targets });
  assert.equal(report.readiness.status, readiness, name);
  if (readiness === 'blocked') assert(report.diagnostics.some(d => d.code === 'NSC-X08'));
  let format;
  try { format = detectFormat(bytes); }
  catch (error) {
    if (error.code !== 'E-USAGE') throw error;
    format = error.code;
  }
  console.log(name, report.readiness.status, format);
  assert.equal(format, expected, name);
}

for (const [folder, repo, total, expectedChanges] of [
  ['edge-project-store', 'edge-project-store', 10, 0],
  ['nsc', 'nsc', 18, 8],
  ['nsc-gen', 'cism2nsc', 47, 14],
]) {
  const vendor = join(sdd, 'vendor', folder);
  const provenance = readFileSync(join(vendor, 'PROVENANCE.md'), 'utf8');
  const files = [...provenance.matchAll(/^\| `([^`]+)` \| `[\da-f]{64}` \| \d+ \|$/gm)].map(m => m[1]);
  assert.equal(files.length, total, repo);
  const changed = files.filter(file =>
    !readFileSync(join(vendor, file)).equals(readFileSync(join(root, repo, file))));
  console.log(repo, changed.length, 'of', files.length, 'files differ', changed);
  assert.equal(changed.length, expectedChanges, repo);
}

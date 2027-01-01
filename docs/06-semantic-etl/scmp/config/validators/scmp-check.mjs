#!/usr/bin/env node
// SCMP-01 v0.4.0 deterministic checks for Mode 1. Node built-ins only; no network, no git commands, no writes.
//   node scmp-check.mjs --config <dir> --manifest <file> --repo <name>=<checkout> ... [--base <file> --base-repo <name>=<checkout> ... --change <change-set>]
// Checkouts are plain folders at the pinned revisions (.git is ignored). Exit 0: every check PASS, or UNKNOWN under a
// listed exception. Exit 1 otherwise. With --base it also compares the candidate with the base; every difference must be listed in
// the Change Set. Outside this script: its own digest (sha256sum before use), that --base is the current configuration, and a
// copy that no dependency declares.
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto';

const args = { repo: {}, 'base-repo': {} };
for (let i = 2; i < process.argv.length; i += 2) {
  const k = process.argv[i].slice(2), v = process.argv[i + 1];
  if (k === 'repo' || k === 'base-repo') { const j = v.indexOf('='); args[k][v.slice(0, j)] = v.slice(j + 1); } else args[k] = v;
}
const sha = (b) => 'sha256:' + createHash('sha256').update(b).digest('hex');
const byBytes = (a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b));
// RFC 8785 for the JSON used here (strings, booleans, null, safe integers): member order by UTF-16 code units.
export const jcs = (v) => Array.isArray(v) ? '[' + v.map(jcs).join(',') + ']'
  : v && typeof v === 'object' ? '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + jcs(v[k])).join(',') + '}' : JSON.stringify(v);

const load = (f) => {
  const text = fs.readFileSync(f, 'utf8'); const doc = JSON.parse(text);
  // 9.2: refuse duplicate property names. A re-serialization has as many member names as the text only if none repeats.
  const names = (s) => (s.match(/"(?:[^"\\]|\\.)*"\s*:/g) || []).length;
  if (names(text) !== names(JSON.stringify(doc))) throw new Error(`${f}: duplicate property name`);
  return doc;
};
const listing = new Map();
function files(root) { // path -> {kind, digest}
  if (listing.has(root)) return listing.get(root);
  const out = new Map();
  const walk = (d) => { for (const e of fs.readdirSync(path.join(root, d), { withFileTypes: true })) {
    const p = d ? d + '/' + e.name : e.name; if (p === '.git') continue;
    const full = path.join(root, p);
    if (e.isSymbolicLink()) out.set(p, { kind: 'link', digest: sha(fs.readlinkSync(full)) });
    else if (e.isDirectory()) walk(p);
    else out.set(p, { kind: fs.statSync(full).mode & 0o100 ? 'exec' : 'file', digest: sha(fs.readFileSync(full)) });
  } };
  walk(''); listing.set(root, out); return out;
}
// 17.1 inventory digest of the files under `at` that match `include` (exact path, or a prefix ending in "/").
const matches = (p, include) => include.some((x) => x === p || (x.endsWith('/') && p.startsWith(x)));
function inventory(root, at = '', include = null) {
  const rows = [...files(root)].filter(([p]) => p.startsWith(at)).map(([p, f]) => [p.slice(at.length), f])
    .filter(([p]) => !include || matches(p, include)).sort((a, b) => byBytes(a[0], b[0]));
  return { digest: sha(rows.map(([p, f]) => `${f.digest.slice(7)} ${f.kind} ${p}\n`).join('')), count: rows.length };
}
// The checkout's commit, read from .git without running git. The inventory digest is what binds the content.
function head(dir, want) {
  try {
    const g = path.join(dir, '.git'); let h = fs.readFileSync(path.join(g, 'HEAD'), 'utf8').trim();
    if (h.startsWith('ref: ')) { const ref = h.slice(5), f = path.join(g, ref);
      h = fs.existsSync(f) ? fs.readFileSync(f, 'utf8').trim() : fs.readFileSync(path.join(g, 'packed-refs'), 'utf8').split('\n').find((l) => l.endsWith(' ' + ref)).split(' ')[0]; }
    return h === want ? ['PASS'] : ['FAIL', `checkout is at ${h}`];
  } catch { return ['UNKNOWN', 'no readable .git']; }
}
const results = []; let bad = 0;
const report = (check, subject, outcome, detail = '') => { results.push({ check, subject, outcome, detail }); if (outcome === 'FAIL' || (outcome === 'UNKNOWN' && !detail.startsWith('exception '))) bad++; };
const same = (check, subject, got, want) => report(check, subject, got === want ? 'PASS' : 'FAIL', got === want ? '' : `computed ${got}, recorded ${want}`);
const id = (x) => x['@id'], short = (s) => s.replace('urn:semantic-etl:', '');

function evaluate(m, repoDirs) {
  const cfg = args.config; const all = [m.protocol, m.constitution, m.policy, ...m.validators, ...m.repositories, ...m.artifacts];
  const ids = new Set(all.map(id)); same('identity', 'unique identifiers', String(ids.size), String(all.length));
  for (const c of [m.protocol, m.constitution, m.policy, ...m.validators]) same('control-artifact-digest', id(c), sha(fs.readFileSync(path.resolve(cfg, c.location))), c.digest);
  const dirOf = new Map();
  for (const r of m.repositories) {
    const dir = repoDirs[r.name]; if (!dir) { report('repository-inventory', r.name, 'UNKNOWN', 'no checkout given'); continue; }
    dirOf.set(id(r), dir); report('repository-revision', r.name, ...head(dir, r.revision)); same('repository-inventory', r.name, inventory(dir).digest, r.inventoryDigest);
  }
  const art = new Map(m.artifacts.map((a) => [id(a), a]));
  const filesOf = (a) => { const root = a.repository && dirOf.get(id(a.repository)); return root && inventory(root, '', a.files); };
  for (const a of m.artifacts) {
    const inv = filesOf(a); if (!inv || !inv.count) { report('artifact-digest', short(id(a)), 'FAIL', 'no files found'); continue; }
    const one = a.files.length === 1 && !a.files[0].endsWith('/');
    same('artifact-digest', short(id(a)), one ? files(dirOf.get(id(a.repository))).get(a.files[0]).digest : inv.digest, a.digest);
  }
  // no file belongs to two artifacts
  for (const [rid, dir] of dirOf) for (const p of files(dir).keys()) {
    const own = m.artifacts.filter((a) => id(a.repository) === rid && matches(p, a.files)); if (own.length > 1) report('artifact-overlap', p, 'FAIL', own.map(id).join(' '));
  }
  const today = new Date().toISOString().slice(0, 10);
  for (const a of m.artifacts) for (const d of a.dependsOn) {
    const target = art.get(id(d)), name = `${short(id(a))} -> ${short(id(d))}${d.copyAt ? ' (copy at ' + d.copyAt + ')' : ''}`;
    if (!target) { report('dependency-integrity', name, 'FAIL', 'target not registered'); continue; }
    if (d.copyAt) same('vendored-copy-digest', name, inventory(dirOf.get(id(a.repository)), d.copyAt, target.files).digest, d.vendoredDigest);
    if (d.reviewedDigest === target.digest && (!d.copyAt || d.vendoredDigest === target.digest)) { report('dependency-currency', name, 'PASS'); continue; }
    const ex = m.exceptions.find((e) => e.check === 'dependency-currency' && id(e.dependent) === id(a) && id(e.dependsOn) === id(d)
      && e.dependent.digest === a.digest && e.dependsOn.digest === target.digest && (!e.expires || e.expires >= today));
    report('dependency-currency', name, 'UNKNOWN', ex ? `exception ${short(id(ex))}` : 'stale, no current exception');
  }
  for (const a of m.artifacts) { const r = a.dependencyReview; if (r) same('dependency-review-current', short(id(a)), r.artifactDigest + JSON.stringify(r.found.map((x) => x.digest)), a.digest + JSON.stringify(r.found.map((x) => art.get(id(x))?.digest))); }
  const con = load(path.resolve(cfg, m.constitution.location));
  same('protected-commitment', 'all registered', JSON.stringify(m.protectedCommitments.map(id)), JSON.stringify(con.protectedCommitments.map(id)));
  for (const c of m.protectedCommitments) { const o = con.protectedCommitments.find((x) => id(x) === id(c)); if (o) same('protected-commitment', short(id(c)), sha(jcs(o)), c.digest);
    if (c.interpretedBy.length) report('interpretive-context', short(id(c)), 'UNKNOWN', 'this Validator does not check interpretedBy yet'); }
}

const manifest = load(args.manifest); evaluate(manifest, args.repo);
if (manifest.supersedes && !args.base) report('supersedes-base', 'manifest', 'FAIL', 'this Manifest has a base: give --base and --change');
// Every value in a Manifest, by path. Lists of identified objects are keyed by @id (and copyAt), so order alone is not a difference.
function flat(v, at = '', out = new Map()) {
  if (Array.isArray(v)) v.forEach((x, i) => flat(x, `${at}/${x && x['@id'] ? x['@id'] + (x.copyAt ? '@' + x.copyAt : '') : i}`, out));
  else if (v && typeof v === 'object') for (const k of Object.keys(v)) flat(v[k], `${at}/${k}`, out);
  else out.set(at, v);
  return out;
}
if (args.base) {
  const baseBytes = fs.readFileSync(args.base), base = load(args.base), change = load(args.change);
  same('supersedes-base', 'manifest', manifest.supersedes, sha(baseBytes));
  same('change-set-binding', 'base', change.baseConfiguration, sha(baseBytes));
  same('change-set-binding', 'candidate', change.candidateManifest.digest, sha(fs.readFileSync(args.manifest)));
  const [fb, fc] = [flat(base), flat(manifest)];
  const manifestChanges = [...new Set([...fb.keys(), ...fc.keys()])].filter((k) => fb.get(k) !== fc.get(k)).sort(byBytes);
  // 8.8: every changed path in every moved repository. The Policy has no delegation rule, so each one is reserved.
  const paths = [];
  for (const r of manifest.repositories) {
    const b = base.repositories.find((x) => x.name === r.name); if (b && b.inventoryDigest === r.inventoryDigest) continue;
    const [bf, cf] = [files(args['base-repo'][r.name]), files(args.repo[r.name])];
    if (b) same('base-repository-inventory', r.name, inventory(args['base-repo'][r.name]).digest, b.inventoryDigest);
    for (const p of [...new Set([...bf.keys(), ...cf.keys()])].sort(byBytes)) {
      const x = bf.get(p), y = cf.get(p); if (x && y && x.digest === y.digest && x.kind === y.kind) continue;
      const owner = manifest.artifacts.find((a) => id(a.repository) === id(r) && matches(p, a.files));
      paths.push({ repository: r.name, path: p, change: !x ? 'added' : !y ? 'removed' : 'altered', artifact: owner ? id(owner) : null });
    }
  }
  same('complete-differences', `${paths.length} changed paths`, sha(jcs(paths)), sha(jcs(change.changedPaths)));
  same('complete-differences', `${manifestChanges.length} changed Manifest values`, sha(jcs(manifestChanges)), sha(jcs(change.manifestChanges)));
  if (args.print) console.error(JSON.stringify({ changedPaths: paths, manifestChanges }));
}
const n = (o) => results.filter((r) => r.outcome === o).length;
for (const r of results) console.log(`${r.outcome.padEnd(7)} ${r.check} | ${r.subject}${r.detail ? ' | ' + r.detail : ''}`);
console.log(`runtime node ${process.version}; ${n('PASS')} PASS, ${n('UNKNOWN')} UNKNOWN, ${n('FAIL')} FAIL; ${bad ? 'NOT ACCEPTABLE' : 'acceptable'}`);
process.exitCode = bad ? 1 : 0;

// Checks the facts and the small rules of SDD-revision-draft-1.md.
// node check_proposal.mjs DIR    DIR holds read-only clones of SemanticDataDictionary and nsc.
// The clones are not changed: a copy of SDD is patched in a temporary folder. The patch is a probe, not an implementation.
import { cpSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const services = process.argv[2];
if (!services) { console.error('usage: node check_proposal.mjs DIR'); process.exit(2); }
const SDD = join(services, 'SemanticDataDictionary'), NSC = join(services, 'nsc'), here = dirname(fileURLToPath(import.meta.url));
const from = (base, path) => import(pathToFileURL(join(base, path)).href);
let failed = 0, count = 0;
const same = (what, got, want) => {
  count++; const ok = JSON.stringify(got) === JSON.stringify(want); if (!ok) failed++;
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}${ok ? '' : `\n     got  ${JSON.stringify(got)}\n     want ${JSON.stringify(want)}`}`);
};
const code = (f) => { try { f(); return null; } catch (e) { return e.code ?? e.name; } };
const clone = (x) => JSON.parse(JSON.stringify(x)), bytes = (x) => new TextEncoder().encode(JSON.stringify(x));

// ---- the probe: SDD with NSC's current validator, 1.1 admitted, and the item hash of SR4 ----
const tmp = mkdtempSync(join(tmpdir(), 'sdd-probe-'));
try {
  for (const d of ['src', 'ontology', 'vendor/nsc']) cpSync(join(SDD, d), join(tmp, d), { recursive: true });
  for (const d of ['src', 'vendor']) cpSync(join(NSC, d), join(tmp, 'vendor/nsc', d), { recursive: true });
  const patch = (base, pairs) => {
    for (const [file, a, b] of pairs) {
      const p = join(base, file), t = readFileSync(p, 'utf8');
      if (t.split(a).length !== 2) throw new Error(`patch does not fit ${file}: ${a}`);
      writeFileSync(p, t.replace(a, () => b));
    }
  };
  patch(tmp, [['src/core/parse.mjs', 'doc.contractVersion === NSC_CONTRACT_VERSION', "['1.0', '1.1'].includes(doc.contractVersion)"]]);
  const gate = tmp + '-gate'; cpSync(tmp, gate, { recursive: true }); // only the version check is opened
  patch(tmp, [
    ['src/core/nsc.mjs', "projection[k] = a[k];", "projection[k] = a[k];\n      if (hasOwn(a, 'restates')) projection.restates = a.restates;\n      if (isObj(v.targetEntity)) projection.value = { ...v, targetEntity: { contractId: v.targetEntity.contract.contractId, entity: v.targetEntity.entity } };"],
    ['src/core/nsc.mjs', "if (slotKind === 'reference') entry.target = v.targetEntity;", "if (slotKind === 'reference') entry.target = isObj(v.targetEntity) ? { contractId: v.targetEntity.contract.contractId, entity: v.targetEntity.entity } : v.targetEntity;"],
    ['src/core/nsc.mjs', "    inv.objectTypes.push({", "    if (hasOwn(e, 'supertypes')) projection.supertypes = e.supertypes;\n    c.collections.filter((x) => x.entity === e.id).sort((x, y) => cmp(x.id, y.id)).forEach((x, i) => { for (const k of ['parent', 'normalization', 'contributes', 'locators']) if (hasOwn(x, k)) projection.collections[i][k] = x[k]; });\n    inv.objectTypes.push({"],
  ]);

  const now = { parse: await from(SDD, 'src/core/parse.mjs'), nsc: await from(SDD, 'src/core/nsc.mjs'), accept: await from(SDD, 'src/core/accept.mjs') };
  const open = { parse: await from(gate, 'src/core/parse.mjs') };
  const next = {
    parse: await from(tmp, 'src/core/parse.mjs'), carry: await from(tmp, 'src/core/carry.mjs'), skeleton: await from(tmp, 'src/core/skeleton.mjs'),
    accept: await from(tmp, 'src/core/accept.mjs'), terms: await from(tmp, 'src/core/terms.mjs'), canonical: await from(tmp, 'src/core/canonical.mjs'),
  };
  const { NSCValidator: V } = await from(NSC, 'src/nsc-validator.mjs');
  const terms = next.terms.indexTerms(JSON.parse(readFileSync(join(SDD, 'ontology/term-list.json'), 'utf8')));
  const shop = JSON.parse(readFileSync(join(here, '../worked-example/output/1-contract.json'), 'utf8'));
  const read = (m, c) => m.parse.parseInput(bytes(c)), hash = (inv) => Object.fromEntries([...inv.objectTypes, ...inv.attributes].map((x) => [x.key, x.itemSha256]));
  const changed = (a, b) => Object.keys(a).filter((k) => a[k] !== b[k]);
  const attribute = (c, id) => c.entities.flatMap((e) => e.attributes).find((a) => a.id === id);

  // ---- 1. contracts of version 1.1 ----
  same('SDD as released refuses the worked example contract', code(() => read(now, shop)), 'E-USAGE');
  same('its vendored validator does not know version 1.1 either', now.nsc.readContract(bytes(shop)).errors.length > 0, true);
  same('with the version check opened, the same contract gives its slots', read(next, shop).attributes.length, 8);
  const old = readdirSync(join(SDD, 'fixtures/nsc')).filter((f) => f.endsWith('.contract.json')).map((f) => readFileSync(join(SDD, 'fixtures/nsc', f)));
  const pairs = old.map((b) => [now.parse.parseInput(b), next.parse.parseInput(b)]).filter(([a]) => a.errors.length === 0);
  same(`no item hash changes for SDD's ${pairs.length} own valid 1.0 contracts`, pairs.filter(([a, b]) => changed(hash(a), hash(b)).length).length, 0);

  const ten = clone(shop); ten.contractVersion = '1.0'; delete ten.profile;
  same('SR3: a source that moves from 1.0 to 1.1 keeps every item hash', changed(hash(read(next, ten)), hash(read(next, shop))), []);

  // ---- 2. a reference to another contract ----
  const registry = clone(shop); registry.contractId = 'nsc:example:registry'; registry.source.system = 'registry';
  const report = (c, o) => { const r = V.validate(bytes(c), { maxLevel: 2, ...o }); return [r.valid, r.readiness.status, r.diagnostics.filter((d) => d.class !== 'advisory').map((d) => d.code)]; };
  const pin = (target) => { const c = clone(shop); attribute(c, 'att:order.buyer').value.targetEntity = { contract: { contractId: target.contractId, sha256: V.validate(bytes(target)).computedSha256 }, entity: 'ent:party' }; return c; };
  const january = pin(registry), later = clone(registry); later.source.artifacts[0].sha256 = 'a'.repeat(64); const february = pin(later);
  same('without the pinned target the contract is valid, but its readiness is blocked', report(january), [true, 'blocked', ['NSC-X08']]);
  same('with it, ready', report(january, { targets: [registry] }), [true, 'ready', []]);
  same('with a renewed target it is no longer valid', report(january, { targets: [later] })[0], false);
  same('SDD admits it without the target, since readiness is not required (R-S25)', read(next, january).errors, []);
  same('with only the version check opened, renewing the target reopens the reference', changed(hash(read(open, january)), hash(read(open, february))), ['att:order.buyer']);
  same('SR4: renewing the target reopens nothing', changed(hash(read(next, january)), hash(read(next, february))), []);
  const other = clone(january); attribute(other, 'att:order.buyer').value.targetEntity.entity = 'ent:order';
  same('SR4: another target entity does reopen it', changed(hash(read(next, january)), hash(read(next, other))), ['att:order.buyer']);
  const cut = clone(shop); cut.entities[0].supertypes = ['ent:order'];
  same('SR4: a supertype added reopens that entity; released projection would not see it', [changed(hash(read(next, shop)), hash(read(next, cut))), changed(hash(read(open, shop)), hash(read(open, cut)))], [['ent:party'], []]);

  // ---- 3. an accepted dictionary for the shop, then repeats. Classes here only have to pass SDD's own carry rule ----
  const C = { record: 'cco:ont00000958', referent: 'cco:ont00001180', relation: 'cco:ont00001833' };
  const curie = (kind, ok) => { for (const t of JSON.parse(readFileSync(join(SDD, 'ontology/term-list.json'), 'utf8')).terms) if (t.kind === kind && t.permitted && ok(t)) return t.curie; };
  C.relation = curie('object_property', (t) => !(t.domain || []).length && !(t.range || []).length && terms.judgeRelation(t, C.referent, C.referent).status !== 'error');
  const by = { decision: 'accepted', by: 'A person', at: '2027-01-05T10:00:00Z' }, H = 'b'.repeat(64);
  const provenance = { round: 1, batch: '1/1', promptSha256: H, proposalSha256: H, checkReportSha256: H };
  const fresh = (inv, skip = []) => {
    const slots = next.skeleton.buildSlots(inv), mappings = [];
    for (const slot of slots) {
      if (skip.includes(slot.key)) continue;
      const m = { key: slot.key, kind: slot.kind, source: next.carry.sourceOf(slot, inv).source };
      if (slot.kind === 'type') Object.assign(m, { recordClass: C.record, referentClass: C.referent });
      else if (slot.kind === 'attribute') Object.assign(m, { about: 'record', role: null, relation: null, iceClass: null, datatype: slot.datatype, nullEquivalents: [], limitation: null, unit: null });
      else m.relation = C.relation;
      mappings.push({ ...m, rationale: 'example', provenance, acceptance: by });
    }
    const things = mappings.filter((m) => m.kind === 'type').map((m) => ({ key: m.key, class: m.referentClass, label: m.key, evidence: [m.key], rationale: 'example', splitFrom: null, provenance, acceptance: by, confirmation: null }));
    return { sddVersion: 5, source: { ...inv.source }, environment: { termListSha256: terms.termsSha256 }, things, mappings, omitted: [], open: slots.map((s) => s.key).filter((k) => !mappings.some((m) => m.key === k)).sort(), retired: [], retiredThings: [], targets: [], lineage: null, entities: next.accept.entitySnapshot(inv) };
  };
  const sha = (x) => next.canonical.sha256Hex(next.canonical.canonicalBytes(x));
  // SR7 to SR9, over SDD's own carry code. `who` and `at` say who saved; they are not an acceptance.
  const save = (previous, inv, who, at, targets = previous.targets) => {
    const slots = next.skeleton.buildSlots(inv), carried = next.carry.carryPrevious({ slots, inventory: inv, previous, terms });
    if (previous.source.contractSha256 === inv.source.contractSha256 && JSON.stringify(previous.targets) === JSON.stringify(targets)) return { refused: 'E-CARRY-NOTHING' };
    const hashes = hash(inv), keys = new Set(slots.map((s) => s.key)), entityOf = new Map(inv.attributes.map((a) => [a.key, a.owner]));
    const scope = previous.source.contractId === inv.source.contractId;
    const omitted = scope ? previous.omitted.filter((o) => hashes[o.key] === o.itemSha256) : [], out = new Set(omitted.map((o) => o.key));
    const gone = (k) => out.has(k) || (out.has(entityOf.get(k)) && !carried.mappings.has(k));
    for (const [k, m] of carried.mappings) { // SR5
      if (m.kind !== 'reference' || typeof m.source.target === 'string') continue;
      const entry = (list) => list.find((t) => t.contractId === m.source.target.contractId)?.entities.find((e) => e.key === m.source.target.entity)?.referentClass ?? null;
      if (entry(previous.targets) !== null && entry(previous.targets) !== entry(targets)) carried.mappings.delete(k);
    }
    const before = new Set([...previous.mappings, ...previous.omitted].map((m) => m.key));
    const reopened = slots.map((s) => s.key).filter((k) => before.has(k) && !carried.mappings.has(k) && !gone(k)).sort();
    if (reopened.length) return { refused: 'E-CARRY-REOPENED', keys: reopened };
    return { ...previous, source: { ...inv.source }, mappings: slots.filter((s) => carried.mappings.has(s.key)).map((s) => carried.mappings.get(s.key)), things: [...carried.things.values()], omitted,
      open: slots.map((s) => s.key).filter((k) => !carried.mappings.has(k) && !gone(k)).sort(), retired: [...previous.retired, ...previous.mappings.filter((m) => !keys.has(m.key))], retiredThings: [...previous.retiredThings, ...carried.retiredThings],
      targets, entities: next.accept.entitySnapshot(inv), lineage: { previousSddSha256: sha(previous), act: 'carry', by: who, at } };
  };
  same('SDD as released cannot save without a checked reply (OS-11)', code(() => now.accept.acceptMappings({ skeletonBytes: bytes({}), inventoryBytes: bytes({}), decisionsBytes: bytes({ by: 'x', decisions: [] }), checked: [], terms, at: by.at })), 'E-USAGE');
  const invJan = read(next, shop), first = fresh(invJan), march = clone(shop); march.source.artifacts[0].sha256 = 'c'.repeat(64);
  const second = save(first, read(next, march), 'The monthly run', '2027-03-01T06:00:00Z');
  same('SR7: a renewed contract saves; every acceptance is the old one', [second.mappings, second.open], [first.mappings, []]);
  same('SR7: it is bound to the new contract and names its predecessor', [second.source.contractSha256 !== first.source.contractSha256, second.source.contractSha256 === V.validate(bytes(march)).computedSha256, second.lineage], [true, true, { previousSddSha256: sha(first), act: 'carry', by: 'The monthly run', at: '2027-03-01T06:00:00Z' }]);
  same('SR8: saving again for the same contract is refused', save(second, read(next, march), 'x', by.at), { refused: 'E-CARRY-NOTHING' });
  const renamed = clone(march); attribute(renamed, 'att:party.mail').source.locator.expression = '/e_mail';
  same('SR8: one changed field refuses the save and names it', save(first, read(next, renamed), 'x', by.at), { refused: 'E-CARRY-REOPENED', keys: ['att:party.mail'] });
  const wider = clone(march); wider.entities[0].attributes.push({ ...clone(attribute(shop, 'att:party.mail')), id: 'att:party.phone', name: 'phone' });
  same('SR8: a new field saves as open', save(first, read(next, wider), 'x', by.at).open, ['att:party.phone']);
  const fewer = clone(march); fewer.entities[0].attributes = fewer.entities[0].attributes.filter((a) => a.id !== 'att:party.mail');
  same('SR8: a removed field keeps its last acceptance in retired', save(first, read(next, fewer), 'x', by.at).retired.map((m) => [m.key, m.acceptance.by]), [['att:party.mail', 'A person']]);
  const keyed = clone(march); keyed.entities[0].identity.collisionPolicy = 'error';
  same('SR7: the identity snapshot is refreshed', save(first, read(next, keyed), 'x', by.at).entities.find((e) => e.key === 'ent:party').identity.collisionPolicy, 'error');

  // the accepted class of a target in another contract (SR5)
  const tJan = [{ contractId: registry.contractId, entities: [{ key: 'ent:party', referentClass: C.referent }] }], tNew = [{ contractId: registry.contractId, entities: [{ key: 'ent:party', referentClass: 'cco:ont00001262' }] }];
  const ext = { ...fresh(read(next, january)), targets: tJan };
  same('SR5: the target renewed with the same accepted class: saves', save(ext, read(next, february), 'x', by.at, tJan).open, []);
  same('SR5: the target now has another accepted class: the reference reopens', save(ext, read(next, february), 'x', by.at, tNew), { refused: 'E-CARRY-REOPENED', keys: ['att:order.buyer'] });
  same('SR5: a target nobody had accepted before, accepted now: nothing reopens', save({ ...ext, targets: [] }, read(next, february), 'x', by.at, tJan).open, []);
  same('SDD\'s own carry rule does not see that change', next.carry.carryPrevious({ slots: next.skeleton.buildSlots(read(next, february)), inventory: read(next, february), previous: ext, terms }).mappings.has('att:order.buyer'), true);

  // ---- 4. omissions and limitations ----
  const omit = (inv, key) => ({ key, reason: 'Contact details are not needed', itemSha256: hash(inv)[key], acceptance: by });
  const partial = { ...fresh(invJan, ['att:party.mail']), open: [], omitted: [omit(invJan, 'att:party.mail')] };
  partial.mappings.find((m) => m.key === 'att:party.name').limitation = 'The source mixes legal and trading names';
  const kept = save(partial, read(next, march), 'x', by.at);
  same('SR11: an omission with its reason, and a limitation, survive a repeat save', [kept.omitted, kept.open, kept.mappings.find((m) => m.key === 'att:party.name').limitation], [partial.omitted, [], 'The source mixes legal and trading names']);
  same('SR11: a change in an omitted field asks again', save(partial, read(next, renamed), 'x', by.at), { refused: 'E-CARRY-REOPENED', keys: ['att:party.mail'] });
  const whole = { ...fresh(invJan, ['ent:party', ...invJan.attributes.filter((a) => a.owner === 'ent:party').map((a) => a.key)]), open: [], omitted: [omit(invJan, 'ent:party')] };
  same('SR10: omitting an entity covers its fields, also a new one', save(whole, read(next, wider), 'x', by.at).open, []);

  // ---- 5. texts that mean "no value" ----
  const shopFile = JSON.parse(readFileSync(join(here, '../worked-example/sources/shop-sentinel.json'), 'utf8'));
  const step = (text, { texts = [], means = 'no-value', trim = false, upper = false } = {}) => { // SR13
    const one = (t) => texts.includes(t); if (one(text)) return { means, text };
    let v = text; if (trim) v = v.trim(); if (upper) v = v.toUpperCase();
    return one(v) ? { means, text } : { value: v, text };
  };
  const ids = (rows, parts, rules) => rows.map((r) => { const s = parts.map((p) => step(r[p], rules[p])); return s.every((x) => 'value' in x) ? s.map((x) => x.value).join('||') : null; });
  const party = (rule) => ids(shopFile.parties, ['code'], { code: rule });
  same('today: two walk-in parties become one thing', party({}), ['N/A', 'N/A', 'N/A ', '2']);
  same('SR13: with the text declared, neither has a key; a different text stays a key', party({ texts: ['N/A'] }), [null, null, 'N/A ', '2']);
  same('SR13: a text that becomes one after cleaning is caught too', party({ texts: ['N/A'], trim: true }), [null, null, null, '2']);
  same('SR13: and one that cleaning would have hidden', ids([{ code: 'n/a' }], ['code'], { code: { texts: ['n/a'], upper: true } }), [null]);
  same('SR13: one declared part of a key in two parts leaves no key', ids([{ a: '7', b: '-' }, { a: '7', b: '1' }], ['a', 'b'], { b: { texts: ['-'] } }), [null, '7||1']);
  const refs = (texts) => shopFile.orders.map((o) => step(o.buyer, { texts })).map((s) => ('value' in s ? (party({ texts: ['N/A'] }).includes(s.value) ? 'resolved' : 'unresolved') : s.means));
  same('SR14: a reference that does not declare it is unresolved, never wrong', refs([]), ['unresolved', 'unresolved']);
  same('SR14: one that does is absent', refs(['N/A']), ['no-value', 'no-value']);
  const agree = (x, y) => x.means === 'no-observation' || y.means === 'no-observation' || (x.means ?? x.value) === (y.means ?? y.value);
  same('SR13: two places for one record: "no-value" disagrees with a name, "no-observation" does not', ['no-value', 'no-observation'].map((means) => agree(step('-', { texts: ['-'], means }), step('Globex'))), [false, true]);
  const strange = clone(shop); strange.entities[0].attributes[0].absence.texts = { values: ['N/A'], means: 'no-value' };
  same('NSC today refuses the new member, so an old reader cannot miss it', report(strange)[0], false);

  // ---- 6. units ----
  const units = { kg: 'cco:ont00001477' };
  const unit = (declared, text, table) => declared === null ? 'not-declared' : text === null ? 'unknown' : Object.hasOwn(table, text) ? table[text] : 'not-mapped';
  const u = [[null, null], ['attribute', null], ['text', 'kg'], ['attribute', 'KG']].map(([d, t]) => unit(d, t, units));
  same('SR16: not declared, unknown, mapped and not mapped are four answers', u, ['not-declared', 'unknown', 'cco:ont00001477', 'not-mapped']);
  const ttl = readFileSync(join(SDD, 'vendor/cco-upstream/CommonCoreOntologiesMerged.ttl'), 'utf8'), block = (id) => ttl.split(`\ncco:${id} rdf:type`)[1].split('\n###')[0];
  same('CCO has the kilogram as an individual with the symbol "kg"', /NamedIndividual/.test(block('ont00001477')) && block('ont00001477').includes('"kg"'), true);
  same('and "uses measurement unit" still starts at an information bearing entity', block('ont00001863').includes('rdfs:domain cco:ont00000253'), true);
  same('SDD\'s term list knows the kilogram but lets nobody choose it', [terms.get('cco:ont00001477').kind, terms.get('cco:ont00001477').permitted], ['individual', false]);
  rmSync(gate, { recursive: true, force: true });
} finally { rmSync(tmp, { recursive: true, force: true }); rmSync(tmp + '-gate', { recursive: true, force: true }); }
console.log(`${count - failed} of ${count} checks pass`);
process.exitCode = failed ? 1 : 0;

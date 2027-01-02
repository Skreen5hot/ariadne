// Checks for ERS-RS-CORE 0.3.0-draft.2. No dependencies. Run with Node.js: node check.mjs
// It is a model of section 5.7 and Appendix A, not an implementation of the service.
const out = []; const say = s => out.push(s);
const assert = (c, m) => { if (!c) throw new Error(m); };

// ---- Section 5.7: state function over pair flags ----
// pair flags: adm 'ok'|'inadmissible'|'undetermined'; pos, neg, opp, hold, complete, closure
export function states(n, flag) {
  const F = (i, j) => { const f = flag(Math.min(i, j), Math.max(i, j)); return f.adm === 'ok' ? f : { ...f, pos: false, neg: false, opp: false }; };
  const contest = f => f.pos && (f.neg || f.opp);
  const edge = f => f.adm === 'ok' && f.pos && !f.neg && !f.opp && !f.hold && f.complete;
  const comp = [...Array(n).keys()];
  for (let c = true; c;) { c = false; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
    if (edge(F(i, j)) && comp[i] !== comp[j]) { const m = Math.min(comp[i], comp[j]), M = Math.max(comp[i], comp[j]); comp.forEach((x, k) => { if (x === M) comp[k] = m; }); c = true; } }
  const acc = [...Array(n).keys()], why = {};
  for (const k of new Set(comp)) {
    const K = comp.flatMap((x, i) => x === k ? [i] : []); if (K.length < 2) continue;
    let r = null; const rank = ['CHECK_INCOMPLETE', 'HELD', 'CONTESTED'];
    const up = x => { if (rank.indexOf(x) > rank.indexOf(r)) r = x; };
    const allClosure = K.every(i => K.every(j => j <= i || !edge(F(i, j)) || F(i, j).closure));
    for (const i of K) for (const j of K) if (i < j) { const f = F(i, j);
      if (f.adm !== 'ok' || f.neg || f.opp) up('CONTESTED');   // includes types that cannot belong to one particular
      if (f.hold) up('HELD');
      if (!f.complete || (!allClosure && !f.pos)) up('CHECK_INCOMPLETE'); }
    if (r) K.forEach(i => why[i] = r); else K.forEach(i => acc[i] = k);
  }
  const st = (a, b) => {
    const f = F(a, b);
    if (f.adm !== 'ok') return f.adm === 'inadmissible' ? 'U:INADMISSIBLE' : 'U:TYPE_UNDETERMINED';
    if (acc[a] === acc[b]) return 'SAME';
    let neg = false, con = false, held = false, typed = false, open = false, direct = false;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (acc[i] === acc[a] && acc[j] === acc[b]) { const g = F(i, j);
      if (g.adm !== 'ok') typed = true; if (g.neg) neg = true; if (contest(g)) direct = true; if (contest(g) || g.pos) con = true; if (g.hold) held = true; if (!g.complete) open = true; }
    // one primary reason for the whole component pair (R-50); an individual hold stays as a flag
    if (direct || (neg && con)) return 'U:CONTESTED'; if (held) return 'U:HELD';
    if (neg && !typed) return open ? 'U:CHECK_INCOMPLETE' : 'DISTINCT';
    if (comp[a] === comp[b] && why[a]) return 'U:' + why[a];
    if (open) return 'U:CHECK_INCOMPLETE';
    return 'U:INSUFFICIENT';
  };
  return { st, acc, comp };
}
function properties(n, flag, ctx) {
  const { st, acc } = states(n, flag); const S = []; for (let i = 0; i < n; i++) S.push([...Array(n).keys()].map(j => i === j ? 'self' : st(i, j)));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j) {
    assert(S[i][j] === S[j][i], 'P-1/P-3 symmetry ' + ctx());
    for (let k = 0; k < n; k++) if (k !== i && k !== j && S[i][j] === 'SAME') {
      if (S[j][k] === 'SAME') assert(S[i][k] === 'SAME', 'P-1 ' + ctx());
      if (S[j][k] === 'DISTINCT') assert(S[i][k] === 'DISTINCT', 'P-3 ' + ctx()); } }
  for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) for (let c = 0; c < n; c++) for (let d = 0; d < n; d++)   // R-50: same component pair, same reason, unless the types of a pair forbid comparing it
    if (acc[a] === acc[c] && acc[b] === acc[d] && acc[a] !== acc[b] && ![S[a][b], S[c][d]].some(x => /INADMISSIBLE|TYPE_/.test(x))) assert(S[a][b] === S[c][d], 'R-50 ' + S[a][b] + ' ' + S[c][d] + ctx());
  for (const row of S) for (const x of row) assert(/^(self|SAME|DISTINCT|U:(CONTESTED|HELD|CHECK_INCOMPLETE|INSUFFICIENT|INADMISSIBLE|TYPE_UNDETERMINED))$/.test(x), 'P-2 ' + x);
  return S;
}
const kinds = []; for (const adm of ['ok', 'inadmissible', 'undetermined']) for (let b = 0; b < (adm === 'ok' ? 64 : 1); b++)
  kinds.push({ adm, pos: !!(b & 1), neg: !!(b & 2), opp: !!(b & 4), hold: !!(b & 8), complete: !(b & 16), closure: !(b & 32) });
let cnt = 0; const ix = (i, j) => i === 0 ? j - 1 : 2;
for (const x of kinds) for (const y of kinds) for (const z of kinds) { const p = [x, y, z]; properties(3, (i, j) => p[ix(i, j)], () => JSON.stringify(p)); cnt++; }
say(`5.7 exhaustive, 3 references: ${cnt} cases, P-1 to P-3 hold`);
let seed = 20261231; const rnd = () => (seed = (Math.imul(seed, 1103515245) + 12345) & 0x7fffffff) / 0x7fffffff;
const R = 60000; let same = 0, dist = 0;
for (let t = 0; t < R; t++) { const n = 4 + (t % 3), m = {}; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const r = rnd(); m[i + ',' + j] = { adm: r < .03 ? 'inadmissible' : r < .05 ? 'undetermined' : 'ok', pos: rnd() < .4, neg: rnd() < .08, opp: rnd() < .03, hold: rnd() < .03, complete: rnd() < .98, closure: rnd() < .97 }; }
  const S = properties(n, (i, j) => m[i + ',' + j], () => JSON.stringify(m));
  const perm = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [perm[i], perm[j]] = [perm[j], perm[i]]; }
  const g = (i, j) => { const a = perm[i], b = perm[j]; return m[Math.min(a, b) + ',' + Math.max(a, b)]; }; const T = states(n, g).st;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j) { assert(T(i, j) === S[perm[i]][perm[j]], 'P-4'); if (S[i][j] === 'SAME') same++; if (S[i][j] === 'DISTINCT') dist++; } }
say(`5.7 random, 4 to 6 references: ${R} cases (${same} SAME, ${dist} DISTINCT directed pairs), P-1 to P-4 hold`);
const ok = { adm: 'ok', pos: false, neg: false, opp: false, hold: false, complete: true, closure: true }, Y = { ...ok, pos: true };
const three = (ab, ac, bc) => { const { st } = states(3, (i, j) => [ab, ac, bc][ix(i, j)]); return [st(0, 1), st(0, 2), st(1, 2)].join(' '); };
const fx = (name, got, want) => { assert(got === want, `${name}: got ${got}, want ${want}`); say(`${name}: ${got}`); };
fx('F-10 (AB AC BC)', three(Y, { ...ok, neg: true }, Y), 'U:CONTESTED DISTINCT U:CONTESTED');
fx('F-15 (AB AC BC)', three(Y, { ...ok, hold: true }, Y), 'U:HELD U:HELD U:HELD');
fx('F-16 (AB AC BC)', three(Y, { ...ok, neg: true }, { ...ok, hold: true }), 'SAME U:HELD U:HELD');
fx('F-29 Person, Agent, Organization (AB AC BC)', three(Y, { ...ok, adm: 'inadmissible' }, Y), 'U:CONTESTED U:INADMISSIBLE U:CONTESTED');
fx('F-30 qualified key agrees, birth dates conflict', three({ ...Y, neg: true }, ok, ok).split(' ')[0], 'U:CONTESTED');

for (const [name, a, b, c, want] of [['AB first', Y, { ...Y, neg: true }, { ...ok, hold: true }, 'SAME U:CONTESTED U:CONTESTED'], ['AC first', { ...Y, neg: true }, Y, { ...ok, hold: true }, 'U:CONTESTED SAME U:CONTESTED'], ['BC first', { ...Y, neg: true }, { ...ok, hold: true }, Y, 'U:CONTESTED U:CONTESTED SAME']]) fx('F-33 ' + name, three(a, b, c), want);
fx('F-34 exclusion, check unfinished', three({ ...ok, neg: true, complete: false }, ok, ok).split(' ')[0], 'U:CHECK_INCOMPLETE');
const keyed = floor => ({ ...ok, pos: lower(486, 2) >= floor, neg: true }); fx('F-36 floor 0.985, then 0.99', [0.985, 0.99].map(f => three(keyed(f), ok, ok).split(' ')[0]).join(' '), 'U:CONTESTED DISTINCT');

// ---- Appendix A ----
export function lower(confirmed, contradicted) { // 95% two-sided Wilson lower bound; + - * / sqrt only, so identical in every engine
  const n = confirmed + contradicted; if (!n) return null; const z = 1.96, p = confirmed / n, zz = z * z;
  return (p + zz / (2 * n) - z * Math.sqrt(p * (1 - p) / n + zz / (4 * n * n))) / (1 + zz / n); }
const bits = p => Math.log2(p / (1 - p)); // display only
assert(lower(252, 0) < 0.985 && lower(253, 0) >= 0.985 && lower(0, 0) === null, 'A.6'); for (const n of [100, 246, 253, 984, 3934]) say(`A.6 clean audit ${n}: lower bound ${lower(n, 0).toFixed(4)}, ${bits(lower(n, 0)).toFixed(2)} bits`);
const w = lower(486, 2); say(`A.10 audit 486/2: lower bound ${w.toFixed(5)}, error bound ${(1 - w).toFixed(4)}, ${bits(w).toFixed(2)} bits`);
const X = 2994 * 3176 / 1e9; say(`A.10 chance overlap ${X.toFixed(5)}, lift ${Math.round(2695 / X)}, containment ${(2695 / 2994).toFixed(3)}, uniqueness B ${(3176 / 3180).toFixed(4)}`);
say(`R-64 audit 200 confirmed, 300 unverifiable: ${lower(200, 0).toFixed(4)} on 200; ${lower(500, 0).toFixed(4)} wrongly on 500`);
// perfect key, one source with duplicate records
for (const d of [0, .005, .01, .02]) { const distinct = 1000, recs = Math.round(distinct * (1 + d)); say(`L-13 perfect key, ${(d * 100).toFixed(1)}% duplicate records in one source: uniqueness ${(distinct / recs).toFixed(4)}, one-to-one ${(1 - d).toFixed(4)} (both need 0.995)`); }
export const report = out.join('\n'); console.log(report);

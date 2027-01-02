// A small model of NSC revision draft 2, sections 1, 3 and 7, with examples. A check on the text, not a processor.
import assert from 'node:assert/strict';
const FAIL = Symbol('fails');
const FORM = { integer: /^(0|-?[1-9][0-9]*)$/, decimal: /^(0(\.[0-9]+)?|-?[1-9][0-9]*(\.[0-9]+)?|-?0\.[0-9]*[1-9][0-9]*)$/, boolean: /^(true|false)$/ };
const leap = y => y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0);
const isDate = s => { const m = /^([0-9]{4})-([0-9]{2})-([0-9]{2})$/.exec(s); if (!m) return false; const [y, mo, d] = m.slice(1).map(Number);
  return y > 0 && mo > 0 && mo < 13 && d > 0 && d <= [31, leap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mo - 1]; };
const isTime = s => { const m = /^([0-9]{2}):([0-9]{2}):([0-9]{2})(\.[0-9]+)?(Z|[+-]([0-9]{2}):([0-9]{2}))$/.exec(s);
  return !!m && +m[1] < 24 && +m[2] < 60 && +m[3] < 60 && (m[5] === 'Z' || (+m[6] < 14 && +m[7] < 60) || (+m[6] === 14 && +m[7] === 0)); };
const isDateTime = s => s[10] === 'T' && isDate(s.slice(0, 10)) && isTime(s.slice(11));
// Exact value of a decimal text in full digits; keepZeros keeps the zeros the source wrote after the point.
function digits(t, keepZeros) {
  const m = /^([+-]?)([0-9]*)\.?([0-9]*)(?:[eE]([+-]?[0-9]+))?$/.exec(t); let [, sign, i, f, e] = m; e = Number(e ?? 0);
  if (Math.abs(e) > 1000) return FAIL;
  if (e >= 0) { i += f.slice(0, e).padEnd(e, '0'); f = f.slice(e); } else { const p = i.padStart(-e, '0'); f = p.slice(p.length + e) + f; i = p.slice(0, p.length + e); }
  i = i.replace(/^0+/, '') || '0'; if (!keepZeros) f = f.replace(/0+$/, '');
  const zero = /^0*$/.test(i + f); return (sign === '-' && !zero ? '-' : '') + i + (f ? '.' + f : '');
}
const PART = { YYYY: '(?<Y>[0-9]{4})', MM: '(?<M>[0-9]{2})', DD: '(?<D>[0-9]{2})', hh: '(?<h>[0-9]{2})', mm: '(?<m>[0-9]{2})', ss: '(?<s>[0-9]{2})', M: '(?<M>[0-9]{1,2})', D: '(?<D>[0-9]{1,2})', h: '(?<h>[0-9]{1,2})', f: '(?<f>[0-9]+)', Z: '(?<Z>Z|[+-][0-9]{2}:?[0-9]{2})' };
function parseDate(t, format, withTime) {
  if (format === undefined) return (withTime ? isDateTime(t) : isDate(t)) ? t : FAIL;
  let re = '', seen = new Set(), open = false; // open: the last part may take more digits
  for (let r = format; r;) { const k = ['YYYY', 'MM', 'DD', 'hh', 'mm', 'ss', 'M', 'D', 'h', 'f', 'Z'].find(x => r.startsWith(x));
    if (k) { if (seen.has(k[0]) || (open && k !== 'Z')) return FAIL; open = k.length === 1 && k !== 'Z'; seen.add(k[0]); re += PART[k]; r = r.slice(k.length); } else if (/^[A-SU-Za-z]/.test(r)) return FAIL; else { if (open && /^[0-9]/.test(r)) return FAIL; open = false; const c = String.fromCodePoint(r.codePointAt(0)); re += c.replace(/[\\^$.*+?()[\]{}|/]/g, '\\$&'); r = r.slice(c.length); } }
  const need = withTime ? ['Y', 'M', 'D', 'h', 'm', 'Z'] : ['Y', 'M', 'D']; if (need.some(k => !seen.has(k)) || (!withTime && seen.size > 3)) return FAIL;
  const g = new RegExp(`^${re}$`, 'u').exec(t)?.groups; if (!g) return FAIL; const p = x => x.padStart(2, '0');
  const d = `${g.Y}-${p(g.M)}-${p(g.D)}`; if (!withTime) return isDate(d) ? d : FAIL;
  const z = g.Z.length === 5 ? g.Z.slice(0, 3) + ':' + g.Z.slice(3) : g.Z, r = `${d}T${p(g.h)}:${g.m}:${g.s ?? '00'}${g.f ? '.' + g.f : ''}${z}`; return isDateTime(r) ? r : FAIL;
}
function adf(doc) {
  if (!doc || doc.type !== 'doc') return [FAIL, []]; const lost = [];
  const go = (n, at) => { const a = n.attrs ?? {};
    if (n.type === 'text') return n.text; if (n.type === 'hardBreak') return '\n'; if (['mention', 'status', 'emoji'].includes(n.type)) return a.text ?? a.shortName;
    if (/^(inline|block|embed)Card$/.test(n.type)) return a.url;
    if (n.content) { const kids = n.content.map((k, i) => go(k, `${at}/content/${i}`)); return ['paragraph', 'heading', 'codeBlock', 'caption'].includes(n.type) ? kids.join('') : kids.filter(x => x).join('\n'); }
    if (!['paragraph', 'doc'].includes(n.type)) lost.push([n.type, at]); return ''; };
  return [go(doc, ''), lost];
}
const cp = (a, b) => { const x = [...a], y = [...b]; for (let i = 0; i < Math.min(x.length, y.length); i++) if (x[i] !== y[i]) return x[i].codePointAt(0) - y[i].codePointAt(0); return x.length - y.length; };
const replace = (t, p, r) => t.replace(new RegExp(p, 'gu'), r);
const lookup = (v, m) => Object.hasOwn(m, String(v)) ? m[String(v)] : FAIL;
const parseInteger = t => /^[+-]?[0-9]+$/.test(t) ? digits(t) : FAIL;
const parseDecimal = t => /^[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)([eE][+-]?[0-9]+)?$/.test(t) ? digits(t, true) : FAIL;
let n = 0; const eq = (a, b) => { n++; assert.deepEqual(a, b); };
// N5
for (const [k, yes, no] of [['integer', '0 42 -7 9007199254740993', '-0 00 007 +5 1e3 1.0 ٣ True'], ['decimal', '0 0.5 -0.5 1.50 0.0 -12.25 10', '-0 -0.0 00.5 .5 1. 1e3 +5 1,5'], ['boolean', 'true false', 'True FALSE 1 0 yes']]) {
  for (const v of yes.split(' ')) eq(FORM[k].test(v), true); for (const v of no.split(' ')) eq(FORM[k].test(v), false); }
for (const v of ['', ' 5', '5 ']) for (const k in FORM) eq(FORM[k].test(v), false);
// N11, N15, N19
eq(replace('a.b.c', '\\.', '-'), 'a-b-c'); eq(replace('2026 3', '(\\d+) (\\d+)', '$2/$1'), '3/2026'); eq(replace('2026-03-01T10:30:00', '$', 'Z'), '2026-03-01T10:30:00Z');
eq(['b', 'é', 'a', 'Z', '\u{1F600}', '\uFFFD'].sort(cp), ['Z', 'a', 'b', 'é', '\uFFFD', '\u{1F600}']); // code points, not UTF-16 units
eq(lookup('US', { US: 'USA' }), 'USA'); eq(lookup('FR', { US: 'USA' }), FAIL); eq(lookup('toString', { US: 'USA' }), FAIL); eq(lookup('-', { '-': null }), null);
// N16, N17: every result is in the form of N5
for (const [a, b] of [['+007', '7'], ['-0', '0'], ['000', '0'], ['9007199254740993', '9007199254740993'], ['1.0', FAIL], [' 5', FAIL], ['', FAIL]]) { eq(parseInteger(a), b); if (b !== FAIL) eq(FORM.integer.test(b), true); }
for (const [a, b] of [['1.50', '1.50'], ['1.50e1', '15.0'], ['1e3', '1000'], ['15e-1', '1.5'], ['1e-3', '0.001'], ['.5', '0.5'], ['5.', '5'], ['-0.0', '0.0'], ['007.10', '7.10'], ['1e1001', FAIL], ['1,5', FAIL], ['.', FAIL]]) { eq(parseDecimal(a), b); if (b !== FAIL) eq(FORM.decimal.test(b), true); }
// N18
for (const [t, f, w, r] of [['01/03/2026', 'DD/MM/YYYY', 0, '2026-03-01'], ['1.3.2026', 'D.M.YYYY', 0, '2026-03-01'], ['31/02/2026', 'DD/MM/YYYY', 0, FAIL], ['TBD', undefined, 0, FAIL], ['01/03/2026', undefined, 0, FAIL], ['1 Mar 2026', 'D MMM YYYY', 0, FAIL], ['01/03/26', 'DD/MM/YY', 0, FAIL], ['20260301', 'YYYYMMDD', 0, '2026-03-01'],
  ['2026-03-01 10:30 +0100', 'YYYY-MM-DD hh:mm Z', 1, '2026-03-01T10:30:00+01:00'], ['2026-03-01 10:30', 'YYYY-MM-DD hh:mm', 1, FAIL], ['2026-03-01T10:30:00.25Z', 'YYYY-MM-DDThh:mm:ss.fZ', 1, '2026-03-01T10:30:00.25Z'], ['2026-03-01T10:30:00.25Z', undefined, 1, '2026-03-01T10:30:00.25Z'], ['2026-03-01 25:30 Z', 'YYYY-MM-DD hh:mm Z', 1, FAIL]]) eq(parseDate(t, f, w), r);
eq(parseDate('1112026', 'MDYYYY', 0), FAIL); eq(parseDate('1/11/2026', 'M/D/YYYY', 0), '2026-01-11'); eq(parseDate('20261', 'YYYYM1', 0), FAIL); // N18: no digit after a part of open length
eq(parseDate('2026-03-01T10:30:00.25Z', 'YYYY-MM-DDThh:mm:ss.f1Z', 1), FAIL);
// N6: a JSON number fits only when its exponent is within 1,000
for (const [v, k, yes] of [['1e3', 'integer', true], ['1.0', 'integer', true], ['1.5', 'integer', false], ['1e1000', 'decimal', true], ['1e1001', 'decimal', false], ['9007199254740993', 'integer', true]]) { const x = digits(v); eq(x !== FAIL && (k === 'decimal' || !x.includes('.')), yes); }
// N32: an operation that turns an empty value into something supplies it, and the mark stays
const run = (v, ops) => ops.reduce(([x, s], f) => { const y = f(x); return [y, s || ((x === '' || x === null) && y !== '' && y !== null)]; }, [v, false]);
const coalesce = d => x => x === '' || x === null ? d : x;
eq(run('', [coalesce('7'), x => x.trim()]), ['7', true]); eq(run('5', [coalesce('7')]), ['5', false]); eq(run('', [x => replace(x, '^$', 'US')]), ['US', true]); eq(run('-', [x => lookup(x, { '-': null }), coalesce('0')]), ['0', true]);
// adf-to-text
const T = t => ({ type: 'text', text: t }), P = (...c) => ({ type: 'paragraph', content: c });
eq(adf({ type: 'doc', content: [P(T('Hi '), { type: 'mention', attrs: { text: '@Kai' } }, { type: 'hardBreak' }, T('ok')), { type: 'bulletList', content: [{ type: 'listItem', content: [P(T('one'))] }, { type: 'listItem', content: [P(T('two'))] }] }, { type: 'rule' }] }), ['Hi @Kai\nok\none\ntwo', [['rule', '/content/2']]]);
eq(adf('text')[0], FAIL);
// N28
for (const [a, b] of [['9007199254740993', '9007199254740993'], ['1e21', '1000000000000000000000'], ['12.50', '12.5'], ['1.0', '1'], ['-0.0', '0'], ['1e-7', '0.0000001'], ['100', '100']]) eq(digits(a), b);
eq(String(JSON.parse('9007199254740993')), '9007199254740992'); // what RFC 8785 would write
for (const x of ['0.1', '42', '-7.25', '123456.789', '100']) eq(digits(x), String(Number(x))); // unchanged where RFC 8785 is exact
console.log(`${n} checks passed`);

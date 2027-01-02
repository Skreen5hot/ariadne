// Review of the synthetic ERS pair model, never the complete ERS service.
// Use Node 24, Playwright 1.62.1 and its Chromium. No server or external input.
import { readFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { strict as assert } from 'node:assert';
import { pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const file = process.argv[2] ? pathToFileURL(process.argv[2]) :
  new URL('../entity-resolution/check.mjs', import.meta.url);
const source = await readFile(file, 'utf8');
const bytes = 'data:text/javascript;base64,' + Buffer.from(source).toString('base64');
const check = (module) => {
  const orderings = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  const reasons = orderings.map(order => {
    const cases = [{pos:true},{pos:true,neg:true},{hold:true}];
    const flags = order.map(i => ({adm:'ok',complete:true,closure:true,...cases[i]}));
    const {st} = module.states(3, (i,j) => flags[i === 0 ? j-1 : 2]);
    return [st(0,1),st(0,2),st(1,2)];
  });
  const bounds = [246,252,253].map(n => module.lower(n,0));
  return JSON.stringify({report:module.report, reasons, bounds,
                        emptyFinite:Number.isFinite(module.lower(0,0))});
};
const expected = check(await import(file.href));
const browser = await chromium.launch({headless:true});
try {
  const page = await browser.newPage({offline:true});
  const requests = [];
  page.on('request', request => requests.push(request.url().split(':')[0]));
  const observed = await page.evaluate(async ({url, code}) => {
    const model = await import(url);
    return (0,eval)(code)(model);
  }, {url:bytes, code:check.toString()});
  assert.equal(observed, expected);
  assert.ok(requests.every(s => s === 'data'));
  const {reasons,bounds,emptyFinite} = JSON.parse(expected);
  assert.equal(reasons.filter(r => r.includes('U:HELD') && r.includes('U:CONTESTED')).length,6);
  assert.ok(bounds[0] < 0.985 && bounds[1] < 0.985 && bounds[2] >= 0.985 && !emptyFinite);
  console.log(process.version, browser.version(), 'equal report and diagnostics',
              createHash('sha256').update(expected).digest('hex'), 'requests', requests);
} finally {
  await browser.close();
}

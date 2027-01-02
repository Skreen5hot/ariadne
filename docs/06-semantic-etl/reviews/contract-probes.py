"""Reproduce observed integration boundaries without editing a project.
python3 contract-probes.py /path/to/parent-of-six-checkouts
Uses only Python 3 and the pinned projects' Node.js CLIs. No network.
"""
import json
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(sys.argv[1]).resolve()
fixtures = root / 'ariadne/docs/06-semantic-etl/architecture/executor-fixtures'
generate = root / 'cism2nsc/cli/nsc-gen.mjs'
check = root / 'nsc/cli/nsc-validate.mjs'
sdd = root / 'SemanticDataDictionary/src/cli/sdd.mjs'


def run(tool, *args, status=0):
    proc = subprocess.run(['node', tool, *args], text=True, capture_output=True)
    if proc.returncode != status:
        raise RuntimeError((tool.name, proc.returncode, proc.stderr))
    return json.loads(proc.stderr if status else proc.stdout)


def expect(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


with TemporaryDirectory() as tmp:
    csv = Path(tmp) / 'input.csv'
    contract = Path(tmp) / 'source.json'
    options = ['--key', 'id', '--system', 'probes', '--generated-at', '2026-12-01T00:00:00Z']
    text = 'id,live,code,amount\nA, TRUE ,007.5,12.50\nB,FALSE,008.7,12.5\n'
    csv.write_bytes(text.encode())
    original = run(generate, csv, *options)
    fields = original['entities'][0]['attributes']
    expect([(a['name'], a['value']['kind']) for a in fields],
           [('id','string'), ('live','boolean'), ('code','decimal'), ('amount','decimal')])
    expect(original['normalization']['defaultStringOperations'], [{'operation':'trim'}])
    expect([a.get('normalization') for a in fields], [None] * 4)
    contract.write_text(json.dumps(original))
    expect(run(sdd, 'parse', contract)['source']['format'], 'nsc/1.0')
    print('Observed CSV contract', original['contractId'], 'boolean and decimal, trim only')
    for name in ('readings', 'survey'):
        file = fixtures / (name + '.contract.json')
        v = run(check, file)
        expect(v['readiness']['status'], 'ready')
        if json.loads(file.read_text())['contractVersion'] == '1.1':
            expect(run(sdd, 'parse', file, status=2)['code'], 'E-USAGE')
            print(name, 'NSC ready, SDD refused, contract digest', v['computedSha256'])

    for key, value, target in [('headerRows', 0, 'blocked'), ('headerRows', 2, 'blocked'),
                               ('quoteChar', "'", 'ready'), ('delimiter', '||', 'ready'),
                               ('id', 'preserve', 'ready'), ('live', 'no-value', 'ready'),
                               ('live', 'preserve', 'ready')]:
        x = deepcopy(original)
        del x['provenance']['contractSha256']
        if key in ('id', 'live'):
            attr = next(a for a in x['entities'][0]['attributes'] if a['name'] == key)
            attr['absence']['emptyString'] = value
            attr['normalization'] = [{'operation':'coalesce', 'arguments':['true']}]
        else:
            x['source']['artifacts'][0]['dialect'][key] = value
        contract.write_text(json.dumps(x))
        proc = subprocess.run(['node', check, contract], text=True, capture_output=True)
        v = json.loads(proc.stdout)
        expect(v['valid'], True)
        expect(v['readiness']['status'], target)
        print(key, repr(value), target, [d['code'] for d in v['diagnostics']])

    digests = set()
    for data in (text, text.replace('12.50','11.50')):
        csv.write_bytes(data.encode())
        x = run(generate, csv, *options, '--contract-id', 'nsc:stable')
        expect(x['contractId'], 'nsc:stable')
        contract.write_text(json.dumps(x))
        v = run(check, contract)
        expect(v['readiness']['status'], 'ready')
        digests.add(v['computedSha256'])
    expect(len(digests), 2)
    print('Two ready revisions for the same source ID and file name. Digests:', sorted(digests))

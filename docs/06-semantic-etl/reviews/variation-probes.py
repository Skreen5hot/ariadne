"""Exercise the two illustration scripts on disposable data for C7, B6 and A18.
The example model is trusted repository code. Requires Python 3.12 and rdflib.
No edits to the checked-out data. The 'wrong ID' control should be refused.
"""
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory

from rdflib import Dataset, URIRef

base = (Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).resolve().parents[1] / 'architecture')


def subjects(folder):
    graph = json.loads((folder / 'manifest.json').read_bytes())['graph']
    dataset = Dataset()
    dataset.parse(data=(folder / 'graph.nq').read_bytes(), format='nquads')
    return set(dataset.graph(URIRef(graph)).subjects())


def execute(folder, script):
    return subprocess.run([sys.executable, '-I', script, '--write'], cwd=folder, capture_output=True)


with TemporaryDirectory() as tmp:
    work = Path(tmp)
    copytree(base / 'executor-fixtures', work / 'executor-fixtures')
    model = copytree(base / 'projector-example', work / 'projector-example')
    original = subjects(model)
    src = work / 'executor-fixtures' / 'readings.csv'
    raw = src.read_bytes()
    pin = src.with_name('readings.contract.json')
    body = pin.read_bytes()
    for i in range(1, 17):
        changed = raw.replace(b'two\nlines', ('two\nlines-' + str(i)).encode())
        assert changed != raw
        src.write_bytes(changed)
        pin.write_bytes(body.replace(sha256(raw).hexdigest().encode(), sha256(changed).hexdigest().encode()))
        for script in ('project.py','lpg.py'):
            p = execute(model, script)
            if p.returncode:
                raise RuntimeError(p.stderr.decode())
        current = subjects(model)
        ev = json.loads((model / 'evidence.json').read_bytes())
        before = min((e['record'], e['value']) for e in ev
                     if e['property'] == 'value' and e['value'] in ('12.5','12.50'))
        shown = next(n['properties']['value'] for n in json.loads((model / 'nodes.json').read_bytes())
                     if n['properties'].get('reading_id') == 'R-002')
        print('suffix', i, 'subjects before, after, shared', len(original), len(current), len(original & current),
              'B6 by record', before[1], 'shown', shown)
        if before[1] != shown:
            break
    else:
        print('No differing B6 case found')
    f = model / 'mapping.json'
    m = json.loads(f.read_bytes())
    m['contractId'] = 'nsc:wrong'
    f.write_text(json.dumps(m))
    p = execute(model, 'project.py')
    assert p.returncode and b'wrong contract' in p.stderr
    print('Wrong contract ID caught by illustration assertion. No PRJ code tested.')

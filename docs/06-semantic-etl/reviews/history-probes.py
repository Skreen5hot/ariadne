"""Review bridge, not an implementation. Python 3.12, rdflib 7.6, Node 24.
Run from the review directory in a trusted checkout. Reads only synthetic examples.
The caller supplies pair flags, including whether the evidence was admitted.
"""
from datetime import date
import json
from pathlib import Path
from subprocess import check_output
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'relational'))
from pra_semantic_fixtures import Store, mem, E, HR, member_decl, Extract

if not __debug__:
    raise RuntimeError('Enable assertions')

program = """
import {states} from './check.mjs'
const assess = flag => states(2, () => ({
  adm:'ok', complete:true, closure:true, ...flag
})).st(0,1)
console.log(JSON.stringify({
  pending: assess({}), admitted: assess({pos:true}),
  retracted: assess({}), disputed: assess({pos:true,neg:true}),
  excluded: assess({neg:true})
}))
"""
result = check_output(['node', '--input-type=module', '-e', program],
                      cwd=root / 'entity-resolution', text=True)
states = json.loads(result.splitlines()[-1])
assert states == dict(pending='U:INSUFFICIENT', admitted='SAME',
                      retracted='U:INSUFFICIENT', disputed='U:CONTESTED', excluded='DISTINCT')
D = date.fromisoformat
joined = {('agent_91','member_of','team_atlas')}
count = 0
for state, branch, when, expected in [
    ('pending','none','2026-01-03',set()),
    ('admitted','none','2026-01-03',joined),
    ('admitted','omission','2026-02-01',joined),
    ('admitted','same-origin','2026-02-01',set()),
    ('admitted','departure','2026-02-01',set()),
    ('retracted','none','2026-02-01',set()),
    ('disputed','none','2026-02-01',set()),
    ('excluded','none','2026-02-01',set()),
    ('admitted','none','2026-08-01',set())]:
    for reverse in [False, True]:
        pair = [(E('hr_104'), E('agent_91'))]
        decl = member_decl()
        if branch == 'same-origin':
            decl.same_origin = (frozenset({'meeting_note','project_charter'}),)
        store = Store([decl], identity=pair if states[state]=='SAME' else [],
                      distinct=pair if states[state]=='DISTINCT' else [], view=state)
        claims = [mem('a','agent_91','meeting_note','2026-01-01'),
                  mem('b','hr_104','project_charter','2026-01-02')]
        if reverse:
            claims.reverse()
        def immutable():
            return [(a.id,a.s,a.p,a.o,a.source,a.observedAt) for a in claims]
        initial = immutable()
        for a in claims:
            store.add(a)
        if branch == 'omission':
            store.load(Extract('next','project_charter',D(when)), '')
        if branch == 'departure':
            store.load(HR('end',when), 'ex:l a ex:ActOfLeaving ; ex:has_agent ex:agent_91 ; '
                       'ex:leaves ex:team_atlas ; ex:occurred_on "2026-02-01"^^xsd:date .')
        got = store.edges(D(when))
        print(when, states[state], branch, reverse, sorted(got))
        assert immutable() == initial and len(store.A) == 2
        assert got == expected
        count += 1
print('Passed', count, 'pair-state to membership evaluations')

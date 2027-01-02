# Projection example (draft)

One worked example for the [projection standard, draft 4](../projection-standard-draft-4.md), on the invented sensor readings in `../executor-fixtures`.

| File | What it is |
|---|---|
| `mapping.json` | The parts of an accepted SDD that the standard reads |
| `graph.nq`, `trace.json`, `report.json`, `manifest.json` | Part A: the RDF claims, where each came from, and what was withheld and why |
| `nodes.json`, `edges.json`, `evidence.json`, `assertions.json`, `left-out.json`, `view.json` | Part B: the property graph built from `graph.nq`, and what it was built from |
| `project.py`, `lpg.py` | Scripts that write the files. They cover only this example and are not the services |

Run `python3 -I project.py` and `python3 -I lpg.py` to compare; add `--write` to rewrite.

- Updated for draft 4 on 2 January 2027. The claims are the same 188 statements. The graph's name, the manifest and the evidence changed.
- The review's `projection-probes.py` rebuilds draft 3's files. Run it on commit `90370cf`.
- Checked with HermiT, on draft 3's files, against CCO 2.2 and the BFO disjointness axioms: consistent, as-written values included. Two deliberately wrong versions were caught. Dates were given to the reasoner as text.
- One name of each kind was recomputed in Node.js from the standard's text, and matches.
- The note "drift" is mapped as standing for "no value". It is kept as written, apart from the ordinary properties.
- The files are the scripts' own output, so they are an illustration, not an independent expected result.
- There is no Relational view yet. `lpg.py` treats every claimed relation as accepted and current. [`check_handover.py`](../../relational/check_handover.py) gives the same claims to the relational reference evaluator, and gets the same edges.

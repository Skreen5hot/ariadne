# Worked example: from a source file to a property graph

One invented case, carried through every step that has a specification or a draft. The [completeness review](../reviews/08-completeness.md) asked for this first, so that the formats are tested against each other before they are fixed. It follows the review's five stages.

- [`sources/`](sources/) has the source files: a shop in January and March, the same shop with a renamed column, one whose keys include `N/A`, and a company registry.
- [`expected.json`](expected.json) has the expected answer for each of 27 steps, written by hand.
- [`run_chain.py`](run_chain.py) carries the files through and compares. Run `python3 run_chain.py` (needs rdflib, pyoxigraph and jsonschema).
- [`output/`](output/) has every file of the first stage, numbered by step. It shows what each service hands to the next.

| Stage | What it shows |
| --- | --- |
| 1. One source | One relation, traced to its place in the file. An empty answer and a refusal are different |
| 2. Hazards | Buyer and seller keep their places when their labels are equal or swapped. A key that means "no value" stops the run |
| 3. Repeat | Identical bytes are two readings and one witness. A renamed column holds the run. A corrected mapping adds no witness |
| 4. History | February as we could say then, reprocessed, and as known now. Withdrawing one support, both, and undoing one |
| 5. Two sources | A mirror confirms nothing. An independent source does. A graph from another identity view is refused |

## What is real and what stands in

| Step | Here |
| --- | --- |
| Contract | Real. All seven pass the NSC validator, 1.2.0, and are ready |
| Dictionary | **Stand-in.** SDD refuses contracts of version 1.1, so nobody can accept a real one. This file has only the members the projection standard reads |
| Executor | A model of what these files use, with its result in the new layout |
| Projector | The projection standard's example code |
| Relational view | The model beside its draft, with the reference evaluator |
| Identity view | **Stand-in.** A list of pairs. No matching is done |
| Property graph | A small writer for labels, values and edges. It leaves out evidence, conflicts, `view.json` and the spelling of relation names |

**Not run:** a shared target contract (only the graph's name is checked), conflicting units, a split, two issuers of badges, a real match by key, publication, and a browser. Permuted input is checked only for decisions here.

**Not independent.** One author wrote the files, the expected answers and the models. Before any service is accepted, someone else has to work out the expected answers from the texts.

## What it showed

- A retraction tied to one manifest would have ended when a mapping was corrected. RV16 now names the reading instead.
- A first run on real services still stops at the dictionary. That makes SDD's support for version 1.1 the first thing the next piece has to ask for.

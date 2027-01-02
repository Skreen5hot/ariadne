# Example for the Relational view specification

An invented shop has five orders, read on 3 January 2027 and again on 10 January with one date corrected. Both party columns are called "party", so only the mapping says who bought and who sold.

- `declaration.purchased-from.json` is a full declaration. The script accepts it in the name of an invented person.
- `check_example.py` makes the claims with the projection standard's example code, builds the facts graph of RV7 to RV10, and gets statuses from the [reference evaluator](../../relational/pra_reference_evaluator.py). It runs its checks, and checks every file against the [schema](../relational-view.schema.json). Run `python3 check_example.py` (needs rdflib, pyoxigraph and jsonschema).
- The five JSON files are its output with a match, two retractions and one person's statement in use.

It is not the service. It does not show: refusals, `times`, `existence`, bindings by predicate, retracted types, entailed things, rules over current relations, endings and conflicts, lapse, a second system, or the browser. `restsOn` names only the supports. The identity view is a list of pairs and not the file of ERS §4.6, so RV3 is untested. In the manifest, the digests of inputs are taken from the script's own data.

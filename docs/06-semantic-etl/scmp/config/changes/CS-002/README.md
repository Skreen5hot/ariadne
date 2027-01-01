# CS-002: accepted 2027-01-01

Aaron approved it on 2027-01-01 at 16:50 UTC (the approval is in `change-set.jsonld`). The Validator was run again just before acceptance and gave
the same results. The configuration it replaced is `accepted/894f2289689e.manifest.jsonld`.

Registers 13 more specifications and pins ariadne and edge-project-store. It changes no specification and ratifies none.
It also corrects the inventory digest of SemanticDataDictionary in the accepted Manifest. That digest was computed with an
ignored `dist/` folder present. The five `dist/` paths listed as removed were never in the repository.

- `candidate-manifest.jsonld`: the proposed Manifest
- `change-set.jsonld`: every difference from the accepted Manifest, and what is left out and why
- `validation.txt`: 71 PASS, 13 UNKNOWN under listed exceptions, 0 FAIL
- `service-suite.txt`: SDD's own 14 test commands, all pass
- `approval-request.json`: what an approval would cover

To repeat the check: the candidate needs a clean clone of SemanticDataDictionary at aa7b6f9. The base needs a second clone on
which `node src/test/site.mjs` has been run. For ariadne and edge-project-store, the base checkout is an empty folder.

The separate semantic review failed the first version on seven findings. They were corrected, and the second review passed.

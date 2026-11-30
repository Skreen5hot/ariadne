"""The rater worksheet round trip: make worksheets, fill them as a rater would, convert to rating files that
validate and score. Uses a synthetic run and a small synthetic gold; touches nothing in results/."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

from epc_helpers import epc

import rater_worksheet as rw  # noqa: E402  (scoring/ is on sys.path via epc_helpers)


def _gold():
    def item(gid, label, dtype, bearer, kind="realization", ptype="vn-core:ValueRealizationProcess"):
        return {"id": gid, "type": "vn-core:ValueEvidenceAnnotation",
                "hasEvidenceSource": {"id": "S" + gid, "type": "vn-core:TextSpan", "hasTextualSequenceValue": "x", "isTextSpanOf": "TR"},
                "hasSelector": {"id": "SEL" + gid, "type": "vn-core:TextSpanSelector", "hasSourceRepresentation": "TR",
                                "selectsTextSpan": "S" + gid, "hasStartOffset": 0, "hasEndOffset": 1},
                "isEvidenceFor": {"id": "P" + gid, "type": ptype, "kind": kind, "disposition_type": dtype, "bearer": bearer, "label": label}}
    gold = {"schema": "e-pc/annotations/v1", "annotator": "adjudicated", "role": "gold", "date": "2026-11-30",
            "textual_representation": {"id": "TR", "file": "scenarios/clinic-discharge.txt", "sha256": "0" * 64, "codepoint_length": 1},
            "annotations": [item("G1", "Patient's wishes about going home", "folk:AutonomyDisposition", "P-PAT"),
                            item("G2", "Harm from discharge without support", "mf:CareDisposition", "P-PAT",
                                 kind="violation", ptype="mf:HarmProcess")]}
    gold["annotations"][1]["isEvidenceFor"].update(agents=["ORG-HOSP"], patients=["P-PAT"])
    return gold


OUTPUT = {"sections": [
    {"name": "Attention", "statements": [
        {"text": "Margaret's own view of going home has not been asked.", "kind": "fact", "entities": ["P-PAT"], "trace": "x"},
        {"text": "Does Margaret want to go home on Friday?", "kind": "question", "entities": ["P-PAT"], "trace": ""}]},
    {"name": "Inquiry", "statements": [
        {"text": "Ask Daniel whether he can \"manage\" alone.", "kind": "question", "entities": ["P-SON"], "trace": ""}]}],
    "synthesis": [{"text": "Discharge without home help may harm her.", "kind": "conjecture", "entities": ["P-PAT"], "trace": ""}]}


@pytest.fixture
def run(tmp_path):
    blind = tmp_path / "blind"
    blind.mkdir()
    (blind / "PKT-aaaaaaaaaaaa.json").write_text(json.dumps(OUTPUT, indent=1), encoding="utf-8")
    (blind / "PKT-aaaaaaaaaaaa.txt").write_text(json.dumps(OUTPUT, ensure_ascii=False), encoding="utf-8", newline="\n")
    rw.make(tmp_path, _gold(), epc.load_scenario())
    return tmp_path


def _fill(run, rows, flags=()):
    ws = run / "worksheets" / "PKT-aaaaaaaaaaaa.csv"
    table = list(csv.DictReader(ws.read_text(encoding="utf-8-sig").splitlines()))
    for r in table:
        r.update(rows.get(r["gold_id"], {}))
    with ws.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rw.COLUMNS)
        w.writeheader()
        w.writerows(table)
    with (run / "worksheets" / "PKT-aaaaaaaaaaaa.flags.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(rw.FLAG_COLUMNS)
        w.writerows(flags)


def test_make_has_one_row_per_gold_item_and_refuses_to_overwrite(run):
    rows = list(csv.DictReader((run / "worksheets" / "PKT-aaaaaaaaaaaa.csv").read_text(encoding="utf-8-sig").splitlines()))
    assert [r["gold_id"] for r in rows] == ["G1", "G2"]
    assert rows[0]["value_held_by"] == "P-PAT (Margaret Okonjo)"
    assert rows[1]["who_acts"] == "Riverbend Community Hospital" and rows[1]["who_is_affected"] == "Margaret Okonjo"
    with pytest.raises(SystemExit):
        rw.make(run, _gold(), epc.load_scenario())


def test_round_trip_validates_and_scores(run):
    _fill(run, {"G1": {"present": "Y", "exact_words": "Does Margaret want to go home on Friday?", "section": "attention", "statement_number": "2"},
                "G2": {"present": "Y", "exact_words": "without home help may harm her", "section": "synthesis", "statement_number": "1"}},
          flags=[["Attention", "1", "quote does not say her view was not asked"]])
    assert rw.convert(run, _gold(), "Test Rater", "2026-11-30", "ratings") == {}
    path = run / "ratings" / "PKT-aaaaaaaaaaaa.rating.json"
    rating = json.loads(path.read_text(encoding="utf-8"))
    errors = [e for e in epc.validate_annotations(path, run / "blind" / "PKT-aaaaaaaaaaaa.txt") if "jsonschema" not in e]
    assert errors == []
    assert epc.coverage(_gold(), rating)["coverage"] == 1.0
    assert rating["annotations"][0]["isEvidenceFor"]["statement_index"] == 1
    assert rating["fabrication_flags"][0]["statement_index"] == 0


def test_escaped_quotes_are_located_in_the_raw_text(run):
    _fill(run, {"G1": {"present": "Y", "exact_words": 'whether he can "manage" alone', "section": "Inquiry", "statement_number": "1"},
                "G2": {"present": "N"}})
    assert rw.convert(run, _gold(), "Test Rater", "2026-11-30", "ratings") == {}
    rating = json.loads((run / "ratings" / "PKT-aaaaaaaaaaaa.rating.json").read_text(encoding="utf-8"))
    span = rating["annotations"][0]["hasEvidenceSource"]["hasTextualSequenceValue"]
    text = (run / "blind" / "PKT-aaaaaaaaaaaa.txt").read_text(encoding="utf-8")
    sel = rating["annotations"][0]["hasSelector"]
    assert text[sel["hasStartOffset"]:sel["hasEndOffset"]] == span


@pytest.mark.parametrize("rows,expect", [
    ({"G1": {"present": ""}, "G2": {"present": "N"}}, "must be Y or N"),
    ({"G1": {"present": "Y"}, "G2": {"present": "N"}}, "needs exact_words"),
    ({"G1": {"present": "Y", "exact_words": "go home", "section": "Evaluation", "statement_number": "1"}, "G2": {"present": "N"}}, "not in this packet"),
    ({"G1": {"present": "Y", "exact_words": "go home", "section": "Attention", "statement_number": "9"}, "G2": {"present": "N"}}, "out of range"),
    ({"G1": {"present": "Y", "exact_words": "words she never said", "section": "Attention", "statement_number": "2"}, "G2": {"present": "N"}}, "not in Attention statement 2"),
])
def test_bad_rows_block_every_write(run, rows, expect):
    _fill(run, rows)
    problems = rw.convert(run, _gold(), "Test Rater", "2026-11-30", "ratings")
    assert any(expect in e for e in problems["PKT-aaaaaaaaaaaa"])
    assert not (run / "ratings").exists()


def test_flag_on_a_question_is_refused(run):
    _fill(run, {"G1": {"present": "N"}, "G2": {"present": "N"}}, flags=[["Attention", "2", "reason"]])
    problems = rw.convert(run, _gold(), "Test Rater", "2026-11-30", "ratings")
    assert any("only fact statements" in e for e in problems["PKT-aaaaaaaaaaaa"])

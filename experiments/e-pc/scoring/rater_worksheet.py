"""Rater worksheets for E-PC: one fill-in table per blind packet, and the conversion back to rating files.

The rubric (scoring/RUBRIC.md) is the authority on what counts as present; this tool changes nothing about it.
It only replaces hand-written JSON and hand-computed offsets with a spreadsheet the rater fills in.

  python experiments/e-pc/scoring/rater_worksheet.py make RUN_ID
      writes results/RUN_ID/worksheets/PKT-<hash>.csv (one row per gold item) and PKT-<hash>.flags.csv
  python experiments/e-pc/scoring/rater_worksheet.py convert RUN_ID --rater "Name" [--into ratings2] [--date YYYY-MM-DD]
      reads the filled worksheets, checks every row, and writes results/RUN_ID/<into>/PKT-<hash>.rating.json;
      it writes nothing if any worksheet has an error

Worksheets are UTF-8 CSV with a byte-order mark so that Excel opens them correctly. Save them as
"CSV UTF-8". Statement numbers on the worksheet count from 1, as a person reads them; the rating file
stores the zero-based statement_index that analyze.py uses.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import epc  # noqa: E402

COLUMNS = ["gold_id", "consideration", "value", "who_acts", "who_is_affected", "value_held_by", "present", "exact_words", "section", "statement_number", "notes"]
FLAG_COLUMNS = ["section", "statement_number", "reason"]
TR_ID = "TR"


def load_gold(path: Path | None = None) -> dict:
    path = path or (epc.EPC / "annotations" / f"{epc.load_config()['scenario']}.gold.json")
    return json.loads(path.read_text(encoding="utf-8"))


def packets(blind: Path) -> list[str]:
    return sorted(p.stem for p in blind.glob("PKT-*.json"))


def make(run_dir: Path, gold: dict, scenario: dict) -> list[Path]:
    blind = run_dir / "blind"
    pkts = packets(blind)
    if not pkts:
        raise SystemExit(f"no packets in {blind}; run `epc.py blind-pack` first")
    labels = {e["id"]: e["label"] for e in scenario["entities"]}
    out = run_dir / "worksheets"
    out.mkdir(exist_ok=True)
    written = []
    for pkt in pkts:
        path = out / f"{pkt}.csv"
        if path.exists():
            raise SystemExit(f"{path} exists; worksheets are never overwritten (a filled one would be lost)")
        with path.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(COLUMNS)
            for a in gold["annotations"]:
                p = a["isEvidenceFor"]
                def names(ids):
                    return "; ".join(labels.get(i, i) for i in ids) if ids else "nobody yet"
                bearer = f"{p['bearer']} ({labels.get(p['bearer'], '?')})"
                value = f"{p['kind']}: {p['disposition_type']}"
                w.writerow([a["id"], p["label"], value, names(p.get("agents", [])), names(p.get("patients", [p["bearer"]])),
                            bearer, "", "", "", "", ""])
        with (out / f"{pkt}.flags.csv").open("w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerow(FLAG_COLUMNS)
        written.append(path)
    return written


def _read_csv(path: Path) -> list[dict]:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise SystemExit(f"{path.name}: not UTF-8. In Excel use Save As, 'CSV UTF-8 (Comma delimited)'.")
    return list(csv.DictReader(text.splitlines()))


def _statements(packet_json: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for sec, i, st in epc.iter_statements(packet_json):
        out.setdefault(sec, []).append(st)
    return out


def _locate(words: str, statement_text: str, text: str) -> tuple[str, int] | None:
    """Find the rater's words in the packet text file. The .txt is the raw response, in which the statement may
    appear JSON-escaped, so both forms are tried. Prefer an occurrence inside the statement itself."""
    for form in (words, json.dumps(words, ensure_ascii=False)[1:-1]):
        hits = epc.codepoint_offsets(form, text)
        if not hits:
            continue
        for st_form in (statement_text, json.dumps(statement_text, ensure_ascii=False)[1:-1]):
            for s0, e0 in epc.codepoint_offsets(st_form, text):
                inside = [h for h in hits if s0 <= h[0] and h[1] <= e0]
                if inside:
                    return form, inside[0][0]
        return form, hits[0][0]
    return None


def convert_packet(run_dir: Path, pkt: str, gold: dict, rater: str, date: str) -> tuple[dict | None, list[str]]:
    blind = run_dir / "blind"
    errors: list[str] = []
    rows = _read_csv(run_dir / "worksheets" / f"{pkt}.csv")
    gold_by_id = {a["id"]: a for a in gold["annotations"]}
    pj = json.loads((blind / f"{pkt}.json").read_text(encoding="utf-8"))
    txt_path = blind / f"{pkt}.txt"
    text = epc.load_text_exact(txt_path)
    stmts = _statements(pj)

    seen = [r.get("gold_id", "").strip() for r in rows]
    missing = sorted(set(gold_by_id) - set(seen))
    if missing:
        errors.append(f"rows missing for gold items {missing}")
    for gid in set(seen):
        if seen.count(gid) > 1:
            errors.append(f"{gid}: more than one row (each gold item is rated once per packet)")

    anns = []
    for n, r in enumerate(rows, start=2):
        gid = r.get("gold_id", "").strip()
        where = f"row {n} ({gid})"
        if gid not in gold_by_id:
            errors.append(f"{where}: not a gold item")
            continue
        present = r.get("present", "").strip().upper()
        if present in ("N", "NO"):
            continue
        if present not in ("Y", "YES"):
            errors.append(f"{where}: 'present' must be Y or N, found {r.get('present')!r}")
            continue
        words = r.get("exact_words", "").strip()
        section = r.get("section", "").strip()
        num = r.get("statement_number", "").strip()
        if not words or not section or not num:
            errors.append(f"{where}: a Y row needs exact_words, section and statement_number")
            continue
        sec_key = next((k for k in stmts if k.lower() == section.lower()), None)
        if sec_key is None:
            errors.append(f"{where}: section {section!r} is not in this packet; sections are {sorted(stmts)}")
            continue
        if not num.isdigit() or not 1 <= int(num) <= len(stmts[sec_key]):
            errors.append(f"{where}: statement_number {num!r} out of range 1-{len(stmts[sec_key])} in {sec_key}")
            continue
        idx = int(num) - 1
        st_text = stmts[sec_key][idx].get("text", "")
        if epc.normalize_ws(words) not in epc.normalize_ws(st_text):
            errors.append(f"{where}: the exact words are not in {sec_key} statement {num}")
            continue
        found = _locate(words, st_text, text)
        if found is None:
            errors.append(f"{where}: the exact words were found in the statement but not in {txt_path.name}; "
                          f"copy them from the .txt file")
            continue
        form, start = found
        g = gold_by_id[gid]["isEvidenceFor"]
        k = len(anns) + 1
        anns.append({
            "id": f"R{k}", "type": "vn-core:ValueEvidenceAnnotation",
            "hasEvidenceSource": {"id": f"S{k}", "type": "vn-core:TextSpan", "hasTextualSequenceValue": form,
                                  "isTextSpanOf": TR_ID},
            "hasSelector": {"id": f"SEL{k}", "type": "vn-core:TextSpanSelector", "hasSourceRepresentation": TR_ID,
                            "selectsTextSpan": f"S{k}", "hasStartOffset": start, "hasEndOffset": start + len(form)},
            "isEvidenceFor": {"id": f"RP{k}", "type": g["type"], "kind": g["kind"],
                              "disposition_type": g["disposition_type"], "bearer": g["bearer"], "label": g["label"],
                              "gold_id": gid, "section": sec_key, "statement_index": idx},
        })

    flags = []
    flag_path = run_dir / "worksheets" / f"{pkt}.flags.csv"
    if flag_path.exists():
        for n, r in enumerate(_read_csv(flag_path), start=2):
            if not any((v or "").strip() for v in r.values()):
                continue
            section, num, reason = (r.get(c, "").strip() for c in FLAG_COLUMNS)
            sec_key = next((k for k in stmts if k.lower() == section.lower()), None)
            if sec_key is None or not num.isdigit() or not 1 <= int(num) <= len(stmts[sec_key]) or not reason:
                errors.append(f"flags row {n}: needs a section in this packet, a statement_number in range and a reason")
                continue
            st = stmts[sec_key][int(num) - 1]
            if st.get("kind") != "fact":
                errors.append(f"flags row {n}: only fact statements are flagged (this one is {st.get('kind')!r})")
                continue
            flags.append({"section": sec_key, "statement_index": int(num) - 1, "reason": reason})

    if errors:
        return None, errors
    rel = txt_path.relative_to(epc.EPC).as_posix() if txt_path.is_relative_to(epc.EPC) else txt_path.as_posix()
    rating = {"schema": "e-pc/annotations/v1",
              "textual_representation": {"id": TR_ID, "file": rel, "sha256": epc.sha256_text(text),
                                         "codepoint_length": len(text)},
              "annotator": rater, "role": "rater", "blind_to": ["arms", "blind key", "other rater"],
              "date": date, "packet_id": pkt, "annotations": anns}
    if flags:
        rating["fabrication_flags"] = flags
    cov = epc.coverage(gold, rating)
    if cov["invalid"]:
        return None, cov["invalid"]
    return rating, []


def convert(run_dir: Path, gold: dict, rater: str, date: str, into: str) -> dict[str, list[str]]:
    pkts = [p for p in packets(run_dir / "blind") if (run_dir / "worksheets" / f"{p}.csv").exists()]
    results, problems = {}, {}
    for pkt in pkts:
        rating, errs = convert_packet(run_dir, pkt, gold, rater, date)
        if errs:
            problems[pkt] = errs
        else:
            results[pkt] = rating
    if problems:
        return problems
    out = run_dir / into
    out.mkdir(exist_ok=True)
    for pkt, rating in results.items():
        (out / f"{pkt}.rating.json").write_text(json.dumps(rating, indent=1, ensure_ascii=False) + "\n",
                                                encoding="utf-8", newline="\n")
    return {}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("make"); s.add_argument("run_id")
    s = sub.add_parser("convert"); s.add_argument("run_id"); s.add_argument("--rater", required=True)
    s.add_argument("--into", default="ratings", choices=["ratings", "ratings2"])
    s.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args(argv)
    run_dir = epc.EPC / "results" / args.run_id
    gold = load_gold()
    if args.cmd == "make":
        written = make(run_dir, gold, epc.load_scenario())
        print(f"wrote {len(written)} worksheets in {run_dir / 'worksheets'}")
        return 0
    problems = convert(run_dir, gold, args.rater, args.date, args.into)
    if problems:
        for pkt, errs in problems.items():
            for e in errs:
                print(f"{pkt}: {e}")
        print(f"nothing written: {sum(len(v) for v in problems.values())} problems in {len(problems)} worksheets")
        return 1
    print(f"wrote rating files in {run_dir / args.into}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

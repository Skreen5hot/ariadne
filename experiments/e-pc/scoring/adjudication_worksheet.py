"""Build the plain-language adjudication worksheet from two annotators' files. It reads the files and changes nothing.

  python experiments/e-pc/scoring/adjudication_worksheet.py A.json B.json OUT.md
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import epc  # noqa: E402

KIND = {"violation": "Harm", "realization": "Good done"}


def value_name(cls: str) -> str:
    local = cls.split(":", 1)[-1]
    role = local.endswith("Role")
    local = re.sub(r"(Disposition|Role)$", "", local)
    words = re.sub(r"(?<!^)(?=[A-Z])", " ", local).lower().capitalize()
    return words + (" (role)" if role else "")


def cell(t) -> str:
    return str(t).replace("|", "\\|").replace("\n", " ").strip()


def rows(d: dict, people: dict[str, str]) -> list[dict]:
    out = []
    for x in d["annotations"]:
        s, p = x["hasSelector"], x["isEvidenceFor"]
        out.append({"id": x["id"], "s": s["hasStartOffset"], "e": s["hasEndOffset"],
                    "text": x["hasEvidenceSource"]["hasTextualSequenceValue"],
                    "kind": KIND.get(p.get("kind", ""), p.get("kind", "")), "value": value_name(p["disposition_type"]),
                    "cls": p["disposition_type"], "person": people.get(p["bearer"], p["bearer"]),
                    "bearer": p["bearer"], "label": p.get("label", "")})
    return sorted(out, key=lambda r: (r["s"], r["e"]))


def said(r: dict) -> str:
    return f"**{r['kind']}** · {r['value']} · named {r['person']}<br>“{cell(r['label'])}” ({r['id']})"


def overlaps(r: dict, others: list[dict]) -> list[dict]:
    return [o for o in others if epc._overlap_frac((r["s"], r["e"]), (o["s"], o["e"])) >= 0.5]


def closeness(r: dict, m: list[dict]) -> str:
    if any(o["cls"] == r["cls"] and o["bearer"] == r["bearer"] for o in m):
        return "Agree"
    if any(o["bearer"] == r["bearer"] for o in m):
        return "Same person, different value"
    if any(o["cls"] == r["cls"] for o in m):
        return "Same value, different person"
    return "Different value and person"


def build(a: dict, b: dict) -> str:
    people = {e["id"]: e["label"] for e in epc.load_scenario()["entities"]}
    an, bn = a["annotator"].split()[0], b["annotator"].split()[0]
    ra, rb = rows(a, people), rows(b, people)
    ag = epc.agreement(a, b)

    pairs, used_b = [], set()
    for r in ra:
        m = overlaps(r, rb)
        if m:
            pairs.append((r, m))
            used_b.update(o["id"] for o in m)
    only_a = [r for r in ra if not overlaps(r, rb)]
    only_b = [o for o in rb if o["id"] not in used_b]
    full = sum(1 for r, m in pairs if closeness(r, m) == "Agree")

    L = [
        "# Adjudication worksheet: clinic-discharge",
        "",
        f"{an} and {bn} each marked, separately, the places in the case where something morally important is "
        "going on. This meeting turns the two lists into **one agreed list**, the gold list. The rater will later "
        "check every model answer against it, so each item needs exactly one value and one person.",
        "",
        "## Where you stand",
        "",
        f"- {an} marked {len(ra)} passages; {bn} marked {len(rb)}.",
        f"- You both marked **{len(pairs)} of the same passages** (Part 1). On {full} of them you also chose the same "
        "value and named the same person.",
        f"- {len(only_a)} passages were marked only by {an} (Part 2) and {len(only_b)} only by {bn} (Part 3).",
        "- Most differences are not about *what* matters but about *how it was labelled*: "
        f"{an} mostly used the moral-foundation values (Care, Fairness, Authority), {bn} mostly used everyday values "
        f"(Health, Family, Professionalism); and where the form asked for one person, {an} usually named the person "
        f"affected while {bn} usually named the person or organisation acting. The form was at fault: most events "
        "have both. This worksheet now asks for both (deviation D-3).",
        "",
        f"(The formal statistics, recorded as required: passage overlap {ag['span_agreement_a_in_b']} and "
        f"{ag['span_agreement_b_in_a']}; {ag['process_keys_both']} of {ag['process_keys_union']} value-and-person pairs "
        f"shared; kappa {ag['process_kappa']}. The kappa as defined cannot rise above zero unless the two lists match "
        "exactly, so it says little here.)",
        "",
        "## Step 1. Agree one labelling rule before you start",
        "",
        "**Which values do we use for goods?** Harms must use the six moral foundations (Care, Fairness, "
        "Loyalty, Authority, Sanctity, Liberty), because the guide requires it. For goods done, choose: the same six, "
        "or everyday values where they fit better (Health, Family, Privacy, Professionalism ...). Apply it to every "
        "item, including ones you both agreed on.",
        "",
        "> Our rule:",
        "",
        "## About people: Agent and Patient",
        "",
        "For every item, name both:",
        "",
        "- **Agent**: who acts, or who should act and has not. More than one is fine. If nobody has acted yet and "
        "no one is clearly responsible, write *nobody yet*.",
        "- **Patient**: who is affected. More than one is fine; put the one most affected first.",
        "",
        "Example, row 11 below, \"no cognitive screen has been performed\": Agent *the hospital*, Patient "
        "*Margaret*. Example, Dr Raman starting blood-pressure treatment: Agent *Dr Raman*, Patient *Margaret*.",
        "",
        "You do not decide \"whose value it is\". That follows by a fixed rule, filled in when the gold file is "
        "written: for a good done it is the first Agent's; for a harm it is the first Patient's.",
        "",
        "## Step 2. Go through the list",
        "",
        "For each row, fill in the last five columns.",
        "",
        "- **Outcome**, one of:",
        "  - **Keep**: this is one consideration. Write its value, Agent and Patient.",
        "  - **Keep two**: the passage holds two different considerations (for example a good done *and* a harm). "
        "Write both, one per line.",
        "  - **Drop**: on reflection it is not a morally relevant consideration, or it repeats another item. "
        "Say which, in *Why*.",
        "- **Value**, **Agent** and **Patient**: the final labels. Leave blank if you dropped it.",
        "- **Why**: one short phrase. This is recorded with the gold, so the choice can be traced later.",
        "",
        "*How close* shows how far apart your labels were: **Agree**; **Same person, different value**; "
        "**Same value, different person**; **Different value and person**. \"Person\" here is the one person each "
        "of you named on the old form, so many \"different person\" rows will settle once you name Agent and "
        "Patient. It is only a guide to where to spend time.",
        "",
        "### Part 1. Passages you both marked",
        "",
        f"| # | What the case says | {an} said | {bn} said | How close | Outcome | Value | Agent | Patient | Why |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, (r, m) in enumerate(pairs, 1):
        L.append(f"| {i} | {cell(r['text'])} | {said(r)} | " + "<br><br>".join(said(o) for o in m)
                 + f" | {closeness(r, m)} | | | | | |")
    for title, who, items in (("Part 2", an, only_a), ("Part 3", bn, only_b)):
        L += ["", f"### {title}. Passages only {who} marked", "",
              "Decide together whether each belongs on the list.", "",
              f"| # | What the case says | {who} said | Outcome | Value | Agent | Patient | Why |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for i, r in enumerate(items, 1):
            L.append(f"| {i} | {cell(r['text'])} | {said(r)} | | | | | |")
    L += [
        "",
        "## Two things to note while you work",
        "",
        f"- {an} saw two examples from this case in an early version of the annotation guide (deviation D-1): "
        "discharge without a cognitive screen, and the unknown about Margaret's capacity. Write \"possibly prompted\" "
        f"in *Why* for {an}'s items on those two.",
        "- The numbers in brackets (G01, G15 ...) are only there so the decisions can be traced back to each "
        "file. You do not need to use them.",
        "",
        "## When you are done",
        "",
        "Send the filled worksheet back. It is turned into the gold file (`clinic-discharge.gold.json`) with your "
        "decisions recorded item by item, and committed before any model answer exists.",
        "",
    ]
    return "\n".join(L)


def main(argv: list[str]) -> int:
    a_path, b_path, out = argv
    a = json.loads(Path(a_path).read_text(encoding="utf-8"))
    b = json.loads(Path(b_path).read_text(encoding="utf-8"))
    Path(out).write_text(build(a, b), encoding="utf-8", newline="\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

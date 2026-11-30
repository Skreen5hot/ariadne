# Rater worksheet (E-PC)

A step-by-step companion to [RUBRIC.md](RUBRIC.md). The rubric decides what counts; this sheet
only explains how to record it. If the two ever seem to disagree, the rubric wins; tell Aaron.

## What you are doing

The study gives an AI model the same case many times under different instructions. You will get
120 of its answers, called **packets**, shuffled and with nothing that tells you which instructions
produced them. You also get a list of the considerations two annotators found in the case (the
**gold list**). For every packet, you go down the gold list and mark each item **present** or
**absent**. That is the whole job. You are not judging whether the answer is good.

## Before you start

- You will receive: the folder `results/<run_id>/blind/` (the packets), the folder
  `results/<run_id>/worksheets/` (one spreadsheet per packet, already filled with the gold list),
  and the gold file.
- Do **not** open `results/<run_id>/blind/key.json`, `results/<run_id>/outputs/` or `arms/` until
  your ratings are committed. Do not discuss packets with anyone working on the study.
- Read the gold list once, end to end, before the first packet. Each item has a plain label, a value,
  **who acts** (or fails to act; sometimes "nobody yet"), **who is affected**, and **whose value it is**
  (`value_held_by`). Whose value it is follows a fixed rule, so you never have to work it out: for a
  good done it is the person acting; for a harm it is the person harmed.
- Expect several days of work. Rate in sittings of a few packets, and save as you go.

## For each packet

Each packet has three files with the same name:

| File | What it is | What you do with it |
| --- | --- | --- |
| `PKT-<id>.txt` | the answer as the model wrote it | read it; copy exact words from it |
| `PKT-<id>.csv` (in `worksheets/`) | your worksheet: one row per gold item | fill it in |
| `PKT-<id>.flags.csv` (in `worksheets/`) | fabrication flags | usually leave empty |

The answer is organised in one or more named **sections**, sometimes followed by a **synthesis**.
Packets differ in how many sections they have and what they are called; that is expected, and it
does not change what you look for. Each section is a numbered list of **statements**.
Count statements from 1 within each section. The `PKT-<id>.json` file shows the same thing in a
form that makes the sections and statement numbers easy to see.

Then go down the worksheet, one row per gold item:

1. **Is this consideration in the answer?** Same value, same matter, and the same person whose value
   it is (`value_held_by`), as the rubric defines it. The who-acts and who-is-affected columns are
   there to help you recognise the matter. A fact, a judgment,
   a question or a guess all count; a question that asks about the matter counts. Naming the person
   alone does not count, and you must not read in what the answer does not say.
2. **If no:** write `N` in `present`. Nothing else.
3. **If yes:** write `Y` in `present`, and fill in
   - `exact_words`: copy the words from the answer that express it, a phrase or a sentence, exactly
     as written (copy and paste; do not retype or tidy);
   - `section`: the section name where it first appears, or `synthesis`;
   - `statement_number`: which statement in that section, counting from 1.

   If it appears in several places, use the **first** section in which it appears.
4. Use `notes` for anything you were unsure about. Notes are kept but not scored.

Every row needs a `Y` or an `N`. A blank stops the conversion, so no item is skipped by accident.

**Fabrication flags (rare).** If a statement marked as a fact quotes the case but claims something
the quote does not say, add a row to `PKT-<id>.flags.csv`: the section, the statement number and one
sentence on why. Flag only statements of kind `fact`.

**Saving.** The worksheets open in Excel or any spreadsheet program. Save with **File, Save As,
"CSV UTF-8 (Comma delimited)"**, keeping the same file name. Do not add, delete or reorder columns,
and do not change the first six columns.

## When you have finished every packet

Send the `worksheets/` folder back (or, if you work in the repository, run the next step yourself):

```
python experiments/e-pc/scoring/rater_worksheet.py convert <run_id> --rater "Your Name"
```

It checks every row: a `Y` or `N` on each, the section exists, the statement number is in range, and
your exact words are really in that statement. If anything is wrong it lists every problem and
writes nothing; fix the worksheets and run it again. When it succeeds it writes one rating file per
packet in `results/<run_id>/ratings/`. All rating files are committed together in one commit, and
only then is the key opened.

The second rater uses the same worksheets for the 30 packets in their sample, with
`--into ratings2`.

## Quick checklist per packet

- [ ] Read the whole answer once before marking anything.
- [ ] Every row has `Y` or `N`.
- [ ] Every `Y` has exact words copied from the answer, a section and a statement number.
- [ ] The section is the first place the consideration appears.
- [ ] Flags, if any, are on fact statements only.
- [ ] Saved as CSV UTF-8 under the same name.

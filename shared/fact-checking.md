# Check claims against the source

For a single edit, check just that line. For a full resume, check every
summary sentence, title, date, bullet, skill and project. For notes, interview
answers and outreach, apply the same evidence rules without requiring a PDF.

## 1. Match each claim to confirmed evidence

Use entries from `shared/material-library.md`, the user's confirmed account
in chat, or an old resume they still stand behind. Use original excerpts from
the same event. Never create evidence by rephrasing the generated line.
Exclude examples, job requirements, drafts, pending facts and negative lists.
Honor do-not-claim rules separately. Keep all private data outside the skill.

| Resume line | Source ID and exact evidence | Problem or supported | Action |
|---|---|---|---|

Split mixed claims before checking. Keep source IDs, audit notes and placeholders
out of the submitted document. A missing fact is a reason to omit that detail
or clarify it within the remaining question budget.

## 2. Run the local checks automatically when Python and private files are available

Prepare a UTF-8 draft with one complete claim per line in reading order, including
headings. Build the evidence map from the table. Never require the user to write
JSON. Use private working files only with permission. For chat-only sessions or
without local tools, perform the checks below directly and say if automation
was unavailable. Do not upload content to another service.

Fictional example for the input file `draft.txt`:

```text
Experience
Led 12 sites in weekly meetings.
```

Fictional `evidence.json`:

```json
{"sources":{"E1":"Supported 12 site coordinators in regular meetings."},"lines":{"2":["E1"]}}
```

Run from the skill root, substituting the private file paths.

```sh
python3 -I scripts/check_claims.py draft.txt --map evidence.json --strict
```

Line numbers start at 1 and include blanks and headings. Map each substantive
line to the smallest relevant confirmed excerpt. Use several IDs only for a
line genuinely supported by all of them. Keep translations faithful and
retain original-language excerpts for comparison. Rebuild the map after edits.
Never reuse another project's responsibilities, cadence or counts.
The example should flag “Led”, “12 sites” and “weekly”.

Exit 0 means no rule fired. Exit 1 with `--strict` means review the flagged
lines. Exit 2 means invalid input or a failed read. Repair input errors before
claiming a successful run. A silent checker cannot establish that a claim is true.
The older positional file interface pools all sources. Use the mapped command
for per-line decisions.

## 3. Independently reread the evidence before delivery

Review **every** claim, including lines that raised no flags. The helper uses
English and some Chinese patterns. It can miss paraphrases, negation, subtle
role changes or mixed languages and can flag legitimate translations.

- Check actor and responsibility. Supporting, co-leading and leading differ.
  Retain the original audience and setting. Preserve who did the training.
- Check the counted noun, exact number, unit, range, “nearly”, “+” and “up to”.
  A count of people cannot become a count of territories.
- Check cadence and dates. Regular contact supplies no exact weekly schedule.
- Check tool, project and release status. A draft cannot become a launch.
- Separate a purpose from an observed result and a team metric from personal
  output. Verify cause, not just a matching number.

For a mismatch restore the best supported wording, remove the unsupported
detail or ask within budget. Rerun after corrections. Never silently ignore a
flag. If the evidence supports a flagged phrase, document the exact reason in
the private table. Do not block accurate text solely on a pattern match.
Withhold unresolved claims. Keep unrelated supported lines.

## 4. Compare the final document

For a PDF, use `pdftotext` to extract final text. Compare it to the reviewed
draft without reusing line numbers from a wrapped PDF.

```sh
pdftotext resume.pdf extracted.txt
python3 -I scripts/check_claims.py draft.txt --map evidence.json --rendered-text extracted.txt --strict
```

Inspect any text or reading-order differences, including extraction artifacts.
Check names, dates and links visually. Resolve material differences and repeat
after a new export. Without extraction, disclose the limitation. Keep the table
private. Show changed lines with their sources in the existing change table,
plus a brief report of what was checked, corrected and still needs confirmation.
For a single edit, keep the response short. Never guarantee zero hallucinations.

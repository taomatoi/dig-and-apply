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
English and Chinese patterns for common changes. It can miss paraphrases, negation, subtle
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

### 中文逐条复核

- 先拆开不同项目、不同人和不同结果。每条只引用对应的原始材料。核查脚本会提示一些简繁中文风险，包括协助变独立、录制变发布、计划变成果、试点变全量、频率变化和计数单位变化。
- 例如，原文「协助组织培训，约 30 人次参加」只能支持协助组织和估算的参与人次。「独立组织培训，30 人参加」改变了职责、精度和计数口径。应恢复原意。
- 脚本依赖有限词表，不能理解所有否定关系、主语、因果、简繁转换或中英翻译。尤其要复核同一句里的多项成果，检查「发布」指的是哪份材料。数字转写如「三」和「3」可能触发提示。逐项回查原文，保留真实限定词。
- 用用户的语言解释提示和修正。必要时列出「原文、拟写、风险、修正」。禁止将编号、未确认项或核查结果混入投递简历。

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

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

## Before drafting each full resume, account for the interview

Use this step with or without an original CV. For a focused edit restrict
the review to that edit. With no tools or permission to write, do this
comparison directly in chat. Do not require the user to prepare files.

- Reconcile visible interviews, imported records and corrections. Split each
  story into independently checkable facts. Deduplicate exact repeats, keeping
  the additional detail when a story overlaps the CV. Exclude pending, disputed,
  private and forbidden facts entirely. Record missing sources as limitations.
- Before drafting, compare each new fact to the target duties. Privately
  note its source ID, the duty it supports, priority and intended placement.
  For each job freeze the additional confirmed facts in a separate
  `plan.json` outside the skill. Use distinct IDs from the original CV.
  Key each fact to a short source excerpt and either specific words or numbers
  to preserve in the target language (`keep`, all checked), or a concrete
  `omit` reason. Use only the original excerpt as evidence.
- Keep important actions, methods and actual adoption. Cut weaker duplication
  first. A page limit, relevance or user choice can justify an omission.
  Review the reason against the job. Never invent impact, expose a hidden
  detail in the explanation, or include facts merely to clear a warning.
  Do not change the plan to match a draft. Rebuild it for a different job,
  a correction or a changed constraint. Leave the private library intact.

### Private files for a full draft

Create these working files yourself when permitted. Read the actual sources
first. With no tools use the same steps privately in chat. Fictional example:

1. Before filtering for any job, inventory all authorized, confirmed facts
   beyond the original CV in `inventory.json`. Reconcile every entry ID and
   its separate facts with the visible source records. Do not derive this
   file from the shortlist or draft. Reuse it across jobs. Exclude private,
   superseded and forbidden facts and preserve constraints separately.
   Use a stable story ID per event, matching a baseline group ID if it is
   the same event. Reconcile changes before restarting a batch. Valid kinds
   are `action`, `method`, `deliverable`, `adoption`, `outcome`, `context`,
   `collaborator`, `purpose`, `title` and `scope`. Tags are optional search aids.

```json
{
  "E1.a":{"story":"E1","kind":"deliverable","source":"Created 16 onboarding guides with annotated screenshots.","tags":["job aids"]},
  "E1.b":{"story":"E1","kind":"adoption","source":"Two team leads used the guides to train new hires."},
  "E2":{"story":"E2","kind":"action","source":"Booked a venue for a staff party."}
}
```

2. For a target posting use `role.json`. Identify the job and order duties by
   importance. Give each distinct duty concrete search hints, candidates
   considered and selected IDs from the original and inventory together.
   If no evidence supports a duty use an empty selection and a specific
   `gap`. Hints surface overlooked candidates, never establish a qualification.

```json
{"job":"J7","duties":[{"task":"Develop new-hire resources","hints":["job aids","guides"],"candidates":["E1.a","E1.b"],"selected":["E1.a","E1.b"]}]}
```

3. In `plan.json` account for every inventory ID, preserving source text.
   Multiple phrases in `keep` are all required. A nested list allows equivalent
   wording for one idea. Never use an alternative that changes meaning.
   Check exclusions even when the checker accepts the reason.

```json
{
  "E1.a":{"source":"Created 16 onboarding guides with annotated screenshots.","keep":["16","annotated screenshots"]},
  "E1.b":{"source":"Two team leads used the guides to train new hires.","keep":["two team leads",["train new hires","onboard new hires"]]},
  "E2":{"source":"Booked a venue for a staff party.","omit":"Event logistics do not support the onboarding duty."}
}
```

4. The merged line “Created 16 onboarding guides with annotated screenshots
   that two team leads used to train new hires.” cites both facts in
   `evidence.json`. Match the job ID. Never cite tags, duties or generated text.

```json
{"job":"J7","sources":{},"lines":{"1":["E1.a","E1.b"]}}
```

```sh
python3 -I scripts/check_claims.py draft.txt --map evidence.json --inventory inventory.json --plan plan.json --role role.json --edit --strict
```

Add `--baseline original.json` for an existing CV. Without additional facts
omit the inventory and plan together. Without a target JD omit the role
and make no claims about fit. Reuse these inputs after every change and
for each final export, updating the line references. Check cross-story
merges, changed wording and goal/result alerts in context. An inventory
cannot detect records missing from itself. Describe any source limits.

Review uncited facts, excluded facts cited in error, lost numbers and missing
phrases on the cited lines. Check each merged or translated detail against
the actual source. Literal matches can miss a good paraphrase or a change
in meaning. Restore accidental losses, rerun and explain any verified
exceptions outside the resume. A clean check cannot prove the inventory
was complete or that an omission was justified.

## 2. Check existing CVs in both directions

For full edits, including repeated requests to expand, compare the original CV
to each draft as well as each draft to its evidence. Do this manually when
tools or private storage are unavailable. Skip the whole-CV comparison for
a new resume, a standalone line or an isolated section.

1. **Before selecting content**, read every original page. Verify the inventory
   against the user's original, including less prominent roles, projects, dates
   and distinct contributions. Use brief IDs. Exclude private identifiers,
   superseded claims and anything the user has ruled out. Keep only confirmed
   original excerpts in the baseline, one entry per distinct fact or bullet.
   Keep unrelated library facts separate.
2. For every new posting, use that same baseline and a fresh line map. Never
   build the inventory from the draft or drop a source to clear a warning.
   Cite a source only if a specific detail from it survives. A merged line can
   cite multiple IDs. Check each one for lost methods, context and outcomes.
3. Compare each role to the original even if the layout looks full. Restore
   accidental losses. Record justified cuts, merges and translation differences
   in the change table. Resolve alerts against the original and rerun after
   edits. Document remaining intentional reductions as reviewed exceptions.
   Leave out unsupported statements. Never pad to reach a ratio.

### Private files for a full CV edit

Prepare these files yourself. Keep one private `original.json` per source CV
with stable, globally unique item IDs grouped by role, project or section.
Example with fictional data in one group:

```json
{"R1":{"A":"協助籌辦 12 場網上工作坊，負責確認報名及會後跟進。","B":"整理課後意見，交予導師調整下一期教材。"}}
```

For a draft with B on line 1 and A on line 2, use this `evidence.json`.
The checker loads original sources automatically. For additional evidence
include the plan above. Without a plan, extra entries in `sources` are also
checked for omissions. Keep only in-scope excerpts for isolated edits.

```json
{"sources":{},"lines":{"1":["B"],"2":["A"]}}
```

```sh
python3 -I scripts/check_claims.py draft.txt --map evidence.json --baseline original.json --strict
```

For a targeted edit also pass the role and matching job ID. Add the inventory
and plan for additional facts. Repeat with `--rendered-text extracted.txt` for PDF delivery. The checker flags
uncited groups or items, lost recognized quantities or dates and groups losing
over 30% of non-whitespace characters. This last threshold only triggers review.
The length check skips pairs where only one side contains Han characters.
Review translations by meaning, including mixed-language text. False positives
are possible with legitimate shortening or changed number formats. The script
cannot catch missing input pages, incorrect citations or every lost detail.
Without a usable original, disclose that the comparison was unavailable.

## 3. Run the local checks automatically when Python and private files are available

Prepare a UTF-8 draft with one complete claim per line in reading order, including
headings. Build the evidence map from the table. Never require the user to write
JSON. Use private working files only with permission. For chat-only sessions or
without local tools, perform the checks below directly and say if automation
was unavailable. Do not upload content to another service.

For a single claim use the regular map below. For full drafts with additional
facts, also pass the pre-draft plan even when there is no baseline.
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

### Review actions and space

For the same story, keep separate excerpts for the applicant's work and
each collaborator's action or use. Include the other actor and the action
in the planned wording when the handoff matters. Check these as a pair
even if the actor appears elsewhere on the line. A candidate who flagged
duplicates and a supervisor who merged them cannot exchange verbs.
Resolve pronouns, passive voice and implied subjects against the source.
Read edited lines without the notes. If another person could be read as
doing the applicant's next action, put the applicant's verb first or
explicitly name the returning subject. Keep each confirmed contribution.
A comma alone cannot switch the subject. Never infer the timing of two
people's actions from the order of the notes. Use time connectors only if
the source confirms the order. For each “review omitted subject”
flag, compare the proposed reading with the cited evidence. The script only
recognizes some verbs and roles. A clear same-person sequence is fine.
When attribution is uncertain, narrow the claim and keep the uncertainty
outside the resume. Do the same after combining or translating bullets.

For full drafts add `--edit` to the mapped command. Give each bullet a
single text line with its marker for the editing pass. This checks for
bullets over 60 non-space Chinese characters or 30 English words. With
inventory story IDs it can flag three or more bullets for one event.
With duty selections it can also flag a secondary story split across
multiple bullets or using more total space than the strongest selected
story. It compares individual long supporting bullets with direct ones too. These are prompts to review deliberate tradeoffs.
A second bullet can preserve essential attribution or a separate outcome.
Do not change the original evidence or selection plan to silence an alert.
Review meaning and layout manually even without flags. Formatting, similar
roles, synonyms and passive or translated clauses can cause misses or false
positives. These checks never modify the resume.

## 4. Independently reread the evidence before delivery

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

## 5. Compare the final document

For a PDF, use `pdftotext` to extract final text. Compare it to the reviewed
draft without reusing line numbers from a wrapped PDF. For existing CVs
include the same `--baseline original.json` from step 2. Reuse the plan for all
full drafts with extra facts. Repeat for extracted Word text when delivered.
Example for a new resume from an interview:

```sh
pdftotext resume.pdf extracted.txt
python3 -I scripts/check_claims.py draft.txt --map evidence.json --plan plan.json --inventory inventory.json --role role.json --edit --rendered-text extracted.txt --strict
```

Inspect any text or reading-order differences, including extraction artifacts.
When aligned dates move during extraction, also compare `pdftotext -layout`
output and inspect visual order. Report unresolved reading-order differences.
Check names, dates and links visually. Resolve material differences and repeat
after a new export. Without extraction, disclose the limitation. Keep the table
private. Show changed lines with their sources in the existing change table,
plus a brief report of what was checked, corrected and still needs confirmation.
For a single edit, keep the response short. Never guarantee zero hallucinations.

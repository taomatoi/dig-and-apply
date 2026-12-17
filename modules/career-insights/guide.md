# Career Insights

Use the user's language. Select one output. This module can start from a pasted
list of requirements, a resume and JD, or accessible private records. Read only
relevant data. Do not start discovery, an interview, resume generation or outreach.

- **End of a search** · State actual coverage and exclusions. Give the short
  feedback below, including on a zero-shortlist run. Use all distinct reviewed
  jobs in scope, including unseen matches. A display page, selection or resume
  batch never creates additional observations. Update the private ledger
  where allowed. Skip the weekly review.
- **Standalone question** · For “what should I learn?” or “what am I missing?”,
  compare the requested roles with confirmed experience. A single JD supports
  a one-job assessment only. Without job evidence, give a provisional observation
  and ask for a target JD or relevant records. Never invent a market frequency.
- **Weekly review or outcome analysis** · Use the requested dates, tracker and
  available gaps. Report missing evidence before interpreting results. Skip the
  pipeline analysis for a simple learning question.

For a standalone review, use the one practical action from that review in
`references/navigation.md`. When embedded in a search, let Job Search alone
provide the handoff. Never duplicate suggestions or begin the next stage.

## Preferences after a shortlist

For comments on recommended roles use `references/matching.md`. Keep a
dislike, an employer preference or a pay constraint outside skill gaps.
Never interpret a skipped question or an unselected role as a deficit.
Return a brief explanation of what changes in the next search. Start no
new search unless requested.

## Classify before counting

Read the posting's exact wording and verified personal facts. Check accepted
equivalents first. If met, record no missing requirement. Keep one primary
category for each normalized requirement per distinct posting. Where several
explanations are possible, mark the case **needs confirming** and name the
smallest fact that would resolve it. The absence of a resume line proves no deficit.

| Category | Evidence needed | Useful response |
|---|---|---|
| Skill | The user confirms they cannot perform the required task or use the tool. | Propose a small practice project with a testable deliverable. |
| Evidence | The user reports doing the work but a requested artifact, scope or result is unavailable. | Find an existing redacted sample, confirm a fact or build a clearly labeled sample. |
| Resume | The submission or draft omits or obscures a confirmed relevant example already in the library. | Cite the entry and propose one accurate edit. Compare the actual version before labeling it. |
| Experience | A verified shortfall in duration, setting, seniority or responsibility remains after equivalent paths. | Suggest adjacent roles or realistic experience to gain. Never convert coursework into professional years. |
| Market | An explicit language, residency, hiring-country or visa constraint conflicts with a confirmed need or search filter. | Quote it separately and suggest a search adjustment. Exclude it from the learning ranking. |

For example, a role requires LMS administration. “I never used an LMS” suggests
Skill. “I administered one but cannot show the requested report” suggests Evidence.
A confirmed report already in the library but absent from the actual resume suggests
Resume. A verified professional tenure requirement may instead be Experience.
If all you know is that the library is silent, keep it pending.

Unknown sponsorship is pending. A website outage, expired listing, duplicate,
employer silence or rejection alone supplies no evidence of any gap. Do not
attribute a rejection to a gap unless the employer explicitly gave that reason.
Keep direct feedback quoted and separate from hypotheses.

## Maintain the gap ledger

Use the established private sheet, CSV or user-held table. Follow `shared/privacy.md`.
Preserve the earlier fields (requirement, count, postings, first seen, last seen,
status). Add detail in notes or a related table when the existing schema is fixed.
Keep old totals labeled historical if their posting IDs or denominators are unknown.
Do not silently classify old rows or add aggregate totals to deduplicated counts.

- Track normalized requirement, primary category, exact employer wording, required
  vs preferred, accepted equivalents and outcome, evidence reference, dates and
  status (**missing**, **needs confirming**, **closed**). In this ledger “missing”
  means a confirmed unresolved issue in its category, including a resume omission.
- Use verified employer plus requisition ID or canonical job URL per
  `modules/job-search/tracker.md`. Normalize aliases such as Storyline 360 and
  Articulate Storyline. Merge repeated observations, retaining source history.
  If required and preferred describe the same need, count it once as required.
- Preserve the reviewed job set in the run record, including jobs with zero gaps.
  Record market, direction, run membership and scope. Count distinct jobs, never
  city reposts or repeated scans. Record pending and unrelated exclusions separately.
- With permission, update confirmed facts via `shared/material-library.md`. A supported fix closes
  only the matching issue. Keep its history. Distinguish corrected drafts from
  already submitted versions. Remove a do-not-claim restriction only after the
  user confirms actual use and permits the change. Recheck unresolved rows next run.
- If storage is unavailable, return changed rows with IDs and a clear unsaved flag.
  A read-only review must not change the tracker, preferences or library.

## Count and prioritize

Use the same rules for this run and for all distinct jobs on record. Label the
period and the coverage. Report current open issues across those sets. Preserve
past snapshots separately. For a historical review, avoid applying today's fixes
as if they existed on the submission date.

1. **Learning and application improvements** · Use all otherwise relevant,
   reviewed jobs the user would pursue, including jobs blocked by an identified
   learning gap and jobs with no gaps. Exclude unrelated disqualifications, known
   market blocks and unverified listings. Rank confirmed open Skill, Evidence,
   Resume and Experience issues by distinct jobs, breaking ties by required count.
2. **Market constraints** · Use those same relevant jobs plus otherwise relevant
   jobs with a confirmed market block. Report the distinct blocked count once,
   then each reason with that broader denominator. Do not sum overlapping reasons.
   Keep unresolved hard filters outside both denominators and report them separately.
3. Show the top three open issues for this run and overall, with counts, denominators
   and required vs preferred counts. Omit empty rows. If no denominator is available,
   state “insufficient data”. Distinguish a verified zero from missing coverage.
   For country or direction comparisons, recompute within each group and flag small
   samples or different coverage. Never add overlapping groups into global totals.
4. For each top issue give one concrete action, evidence to confirm and rough effort.
   For tenure, state a realistic horizon or adjacent role. Recommend **one next
   action** using mandatory frequency, target relevance, likely benefit and effort.
   Explain why it comes first even if another issue is more frequent. Use observed
   response rates only as context. No invented chances of success or causal scores.
5. Show one underused library example and its missing confirmation when supported.
   If the same hard gate repeatedly blocks a direction or after about 20 applications,
   offer to revisit it with Career Explorer. Never change targets automatically.

### Optional local counting helper

With a shell, use `python3 -I scripts/gap_summary.py` with a minimized JSON object
on standard input. Without it, apply the same counting rules by hand. The helper
only counts preclassified observations. Never send it raw resumes, employer messages,
identifiers of people or whole trackers. The following data are fictional.

```json
{"current":["A","B","C"],"jobs":[
  {"id":"A","scope":"relevant","issues":[{"key":"Storyline","category":"Skill","level":"required","status":"missing"}]},
  {"id":"B","scope":"relevant","issues":[]},
  {"id":"C","scope":"blocked","issues":[{"key":"Residence","category":"Market","level":"required","status":"missing"}]}
]}
```

Supply one latest record per stable job ID across known history, including clean
jobs. Use scope relevant, blocked, pending or excluded. Put each open market
block on a blocked job. Omit unresolved categories from counts and keep them in
notes. Include only current reviewed IDs in current. With this example the skill
gap is 1/2 and the market block is 1/3. If only current records exist, label
the overall result unavailable. If records conflict, reconcile before counting.

## Weekly review (on request)
Read available status records using `modules/job-search/tracker.md`. If no tracker
is available, use a supplied table and clearly bound the comparison to those rows.
- Date range and what data it covers.
- New applications this week (by submission date), and separately: responses,
  invitations, interviews completed, outcomes, including for older applications.
  Upcoming interviews listed separately. Undated changes are not counted as this week.
- Compare directions by application cohort, with counts and denominators.
- For response or interview rates, use distinct applications from the same
  submission window in the denominator and those among them with the stated
  outcome by the cutoff in the numerator. Separate pending and recent submissions.
  An event this week on an older application belongs in the activity summary.
  Keep country, direction and follow-up windows comparable. Mark small samples.
- End with up to three immediate actions and one growth task. Give a concrete
  deliverable, why it matters and the evidence to review next time. A low response rate alone cannot establish a resume problem.

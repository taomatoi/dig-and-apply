# Tracker, dedupe, logging and reviews

Read this when setting up the tracker, before recommending jobs, when the user says they
applied or got news, and for the weekly review in `modules/career-insights/guide.md`.

## Setting up the tracker
Tracker setup is optional. Never require setup to begin discovery.
1. Reuse known details. Ask about an existing tracker only when welcome
   and within budget. If they have one,
   **use theirs** and map its columns; don't move them.
2. If they have none: Google Sheet if Google Drive/Sheets is connected; otherwise a CSV
   in the user's job-search folder (Codex or Claude Code), or a table in chat that goes into the
   end-of-session save block (web app). Never inside the skill's folder.
3. Columns (labels in the user's language):

| company | role | link | date applied | status | next step | notes |
|---|---|---|---|---|---|---|

Optional extra columns if the user wants: location, pay, source, requisition ID,
resume version, contact, follow-up date.
Status values: interested · applied · interviewing · offer · rejected · no response · withdrawn.
Never put ID, visa or bank numbers in the tracker.

## Before recommending (dedupe, NON-NEGOTIABLE)
Check all of these before a job goes on a shortlist:
1. **The tracker.**
2. **Past recommendations** (shown shortlists, run records and earlier application tables). Mark roles
   already recommended and keep them out of the new list unless the posting changed
   materially. A recommendation is not a submission.
3. **Application receipts in email**, when authorized and connected: search by company, role and
   requisition ID for "application received", "thank you for applying", and ATS sender
   domains. Add local receipt phrases such as “Eingangsbestätigung Ihrer Bewerbung”
   where relevant. Confirm the role and submission event from the message. A matching receipt proves a submission even if the tracker has no row.
   *(Lesson: a role was once recommended after the user had applied; the tracker had no
   row but a Workable receipt was in their inbox.)*

Match by **verified employer or ATS tenant + requisition ID**, or by the canonical
job-specific URL. Different employers can reuse the same ID. Preserve query parameters
that identify a particular job. A generic careers URL cannot establish a match.
Resolve confirmed aliases first. Conflicting identifiers, possible agency reposts
and similar titles without a reliable identifier stay pending for review. Compare
duties, location and pay before merging. Keep a distinct opening at the same employer
eligible when its identity is clear.

A confirmed submission or matching receipt takes precedence over a prior recommendation.
Exclude that opening even if it has since been rejected. A prior recommendation alone
stays out of the new list without increasing the application count. Recheck pending
cases once evidence arrives. On a rerun, count a submission only once.

If history is missing, label results **"not deduped yet"**, keep them in a separate pending list and
request history only when questions are welcome and budget remains. Otherwise
state the missing check without a follow-up. Exclude pending items from the application table and PDF batch. Never treat missing history as empty. If email shows no
receipt and the tracker is incomplete, say "no record found in email / needs confirming".

## Returning to a list

Count a recommendation when a verified role is shown on the shortlist. A discovery
record, a provisional example or an unseen match is not a recommendation. Recheck
unseen matches before showing them. Preserve the original display references.
Resolve selections against those references even if a later ranking changed.
A user may select a previously shown row for tailoring without receiving it as
a fresh recommendation. Recheck for subsequent applications and changed postings.
Record selected jobs and delivered document batches separately from submissions.

## Logging
- Log a submission when the user confirms that specific role, or an employer/ATS receipt
  clearly matches company and role. Their word alone is enough.
- "Saved", "viewed", "clicked apply" and unmatched receipts go to "needs confirming",
  not "applied".
- Keep the original application date; never downgrade a later stage; a rejection is
  logged with its own date, never as a new submission.
- One-sentence updates ("applied to this one", "interview next Tuesday", "just finished
  the interview"): resolve which role from context; ask only if ambiguous. Keep
  invitation received, interview scheduled and interview completed distinct. Resolve
  relative dates in the user's time zone.
- If the tracker is read-only to you, return import-ready rows marked "to sync".
- On write conflicts, re-read and merge.
- Keep the job description copy and the exact resume version submitted linked to the
  row; interview prep uses both.

## Follow-ups
- Set a follow-up ~7 days after applying only when there is a named contact.
- Each run, surface at most 3 follow-ups due today or earlier, plus hard deadlines
  within 10 days.
- After 21 days with no reply, suggest "no response" and ask before changing the status.

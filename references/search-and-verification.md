# Search, verification and screening

Job Search uses the entire guide. Career Explorer uses sources, safety and the
light check. Resume Tailor uses verification on a supplied job without discovery
or application-history access.

Read `references/regional-search.md` for the user's target countries. Track each market
separately while sharing a single job history and LinkedIn usage counter.

## 0. Run record (save as you go)
Keep a private run record the next run can read (a file, a sheet tab, or the tracker's
notes): run date, sources checked and their last successful check time, sources
unavailable, job IDs and URLs seen, decisions and reasons. Distinguish verified
but unseen, shown, pending, excluded, selected, resume delivered and applied.
Preserve the display reference, stable job identity and next page or query.
A shown job may later be selected. A duplicate appearance never starts a new job.
- On start, read the latest record and continue unfinished work.
- For each country, source and query scope, start with the past 7 days unless
  requested otherwise. Later runs resume with overlap from its last successful
  check. Record unvisited markets and the next search to run.
- Blocked or partial checks keep their old timestamp. Report them separately from zero matches.

## 1. Collect

For every market, distinguish a reachable homepage, searchable listings and
verified vacancies. If a board requires login, a security check or an app,
record where access stopped. Never bypass a restriction, initiate recruiter
chat or send a resume. Continue with direct employer sources and accessible
boards. A user-supplied screenshot or pasted JD can support screening only.
Keep unverified roles outside recommendations. Report coverage by market.
Use the profile and current additions to choose sources. Record which ones
you actually checked and which you couldn't reach. Use local boards and public employment services
alongside employer sites. Pair titles in English and the local language, then
check duties and seniority in the original posting.

### Additional sources (choose by market and field)
1. **Employer career pages and public ATS boards** via web search, e.g.
   `site:job-boards.greenhouse.io`, `site:jobs.lever.co`, `site:jobs.ashbyhq.com`,
   `site:myworkdayjobs.com`, `site:jobs.smartrecruiters.com`, `site:apply.workable.com`,
   iCIMS. Search engines index Workday poorly: for a target employer on Workday, open
   its careers site directly.
2. **LinkedIn job search**, only within the safety limits below. Also check the
   personalized "Top job picks" page and, if Gmail access is authorized and connected, the past 7 days of
   LinkedIn job-alert emails (take title, company and job ID, then open the posting).
3. **Indeed and ZipRecruiter.** Search engines barely index their job pages; they need
   a browser (the user's own, at human pace) or their job-alert emails. Treat every
   result as a lead and find the employer's posting.
4. **Built In** (builtin.com and its city sites). Pages can be stored copies weeks old
   and often show no employer link: always find the employer's own posting. Check the
   job's real location; a city site can list jobs from other cities.
5. **Startup boards:** YC Work at a Startup, Wellfound. Read the location rules in full
   (some "remote" roles hire only in one country). Follow the lead to the employer's
   careers page.
6. **Hiring posts:** content search for "hiring" plus target titles, past week. Only
   take a post that names a concrete role; then find the actual posting.
7. **Job-search connectors** the environment has (any tool that searches job listings):
   use as leads only. Coverage can be thin for some roles and places; say so.

### Field sources (picked per person)
Trial sources in the target country first. Several examples below primarily serve the US.
- **Higher education and student services:** HigherEdJobs, Inside Higher Ed careers,
  Chronicle jobs, and the careers sites of universities in their area (posting dates
  and close dates are often blank: record "date not shown").
- **New grads:** Handshake and their school's career portal.
- **Design (graphic, UX, product):** Dribbble jobs, AIGA's job board, UX-specific boards.
- **Learning and development / training:** ATD's job bank.
- **Nonprofit:** Idealist.
- **Software engineering:** Hacker News monthly "Who is hiring?" thread, Levels.fyi jobs,
  Welcome to the Jungle, Dice; for new grads, community-kept GitHub lists of new-grad
  roles (e.g. SimplifyJobs).
- **Quant / trading:** mostly the firms' own careers pages, so build a target-firm list
  and check each; plus eFinancialCareers and OpenQuant. Campus hiring opens early
  (often the autumn a year before start): tell the user the timing.
- **Government:** the official government jobs site for their country, state or city.

### Picking sources (once, in Career Explorer or the first Job Search run)
1. If unknown and useful, ask “Where do people in your field look for jobs?”
2. Search for the field: "best job boards for <role>", "where do <role>s find jobs".
3. Check professional associations for the field; many run job boards.
4. List target employers and note which ATS each uses; check them directly.
5. Try each candidate once: does it show recent postings for this role and place? Does
   it link to the employer's posting? Does it need a login? Keep inaccessible sources separate from irrelevant ones.
6. Keep relevant local and field sources that passed and a target-employer list
   for the requested scope. Save only confirmed long-term choices in the profile
   under "Accounts and sources".
7. Track what each source adds. In the run record, note how many new postings each
   source found that no other source had. If a run takes too long, check the busiest
   sources every run and rotate the rest. Suggest dropping a source that brings nothing
   new for 3 runs in a row. Each run, state which sources were checked and which
   weren't, so the user never thinks it searched everywhere.

Search in market priority order. Split large requests into batches and state which markets remain.
Use grouped OR searches, single-title queries and task phrases. Rotate through
each requested direction and its title variants. Continue while there are relevant
new results in scope and access permits. No fixed total or page limit applies to
discovery itself. Respect source safety limits, tool availability and user bounds.
If interrupted or presenting an initial page, log the remaining sources and next
query or page. Reaching a display target does not establish complete coverage.
Report observed counts only, separating checked and unavailable sources, distinct
postings, already applied, previously recommended, reviewed, verified unseen,
shown, pending and skipped by main reason.

## LinkedIn safety limits (NON-NEGOTIABLE: protects the user's account)
- Only through the user's own signed-in browser, at human pace (a few seconds between
  clicks). No guest/backend endpoints, no direct API requests, no bulk scraping.
- At most **2 LinkedIn sessions a day** and **40 full job descriptions read per
  session**, counting all countries, manual and scheduled runs together. Record counts in the run record.
- Open a posting only when its card suggests relevant duties and history doesn't already
  show an application.
- The only write allowed: clicking **Save** on shortlisted jobs, if the user wants that.
  Never apply, Easy Apply, message, connect, follow, like or comment. Open a person's
  profile only for the 1–3 contacts per job in outreach.
- **Stop immediately** at any CAPTCHA, security check, "unusual activity" warning or
  HTTP 429. Tell the user. Don't retry that day.
- No signed-in browser? Continue with public postings, startup boards and alert emails.

## 2. Verify every lead (before it can be shortlisted)
- **Still open:** open the posting; there's an apply button and no "closed" notice.
  Search results include old and closed posts. An undated post that can't be opened
  goes to "needs verification", not the shortlist. For official hiring notices
  with no web form, check the current employer vacancy list, named role or
  post code, active submission instructions and unexpired deadline instead.
  Keep conflicting or incomplete evidence pending.
- **On the employer's current list:** every lead, including LinkedIn, counts as open only if the
  same requisition ID (or canonical posting, or a verified title + location match) is on
  the employer's own current job list. A job URL that loads the whole board, or a page
  that loads but is missing from the list, means closed. If the list can't be checked,
  mark "needs verification".
- **Lists loaded by script:** many careers pages embed the ATS list with JavaScript, so
  a fetch shows no jobs. With a shell, you can try the ATS's public job list:
  Greenhouse `https://boards-api.greenhouse.io/v1/boards/<board>/jobs`, Lever
  `https://api.lever.co/v0/postings/<company>?mode=json`, Ashby
  `https://api.ashbyhq.com/posting-api/job-board/<board>` (the board name is in the
  posting's URL). Some networks block these; if the request fails, don't retry other
  addresses: mark "needs verification".
- **Date of the check:** if the fetch tool says it returned a stored copy, record the
  copy's date. A copy more than a few days old counts as "needs verification" before
  tailoring.
- **Career Explorer is lighter:** when showing postings only to learn what the user likes, the
  page being open is enough; label it "not fully verified". Run the full checks before
  tailoring a resume.
- **Aggregator and agency reposts:** find the employer's original posting and check it
  is open before making a resume. If none is found, list as "needs verification" with the link.
- **Duplicates:** two agencies (or an agency and the employer) can post the same role
  almost word for word, and one role can be posted in many cities. Flag likely
  duplicates so the user applies once.
- **Location rule:** check permitted hiring countries and residence by the required
  date, including any confirmed relocation plan. Skip a confirmed mismatch.
  If unclear, keep the role pending. Time zone overlap alone proves nothing.
- **How to apply:** note the route (direct ATS form, employer apply page, posting page
  with an Apply button, Easy Apply, email to a named address). The application table needs it.
- **AI-use rules:** if the employer states limits on AI use or asks for disclosure in
  applications, quote it to the user.

## 3. Screen each posting read
Use titles to prioritize. For unclear titles, read the first three real duties, then the
full posting for deliverables, direct reports, required experience and travel. Open roles
whose duties match the user's directions even when the title has a word that sounds off
(the profile lists such signals).

Record working language evidence and any required proficiency. Distinguish mandatory,
preferred and unknown. Hold unresolved hard requirements outside both delivery tables.
For cross-border searches use the three checks in `references/regional-search.md`. Report
English sufficiency, acceptance of applications from abroad and employer visa
support separately in the notes, without adding columns to the application table.
Preserve original salary currency, period and basis in Pay. Keep quotes in screening notes.

Skip, with the reason, when:
- Minimum years exceed the user's range (profile). One step above can be a **stretch**,
  labeled with the gap.
- A hard requirement the user can't truthfully meet (a license, a specific degree with no
  equivalent path, a specific domain experience).
- Any deal-breaker in the profile (travel above their limit, quota sales, etc.).
- A residency rule they don't meet.

Apply explicit "or equivalent experience" paths. Ignore platform match scores.

## 4. Work authorization and sponsorship (when relevant to the request or profile)
- For each hiring country, compare the exact wording to separately confirmed needs **now** and **in the future**.
  An explicit conflict at either time goes in the separate authorization exclusions
  with the quote and reason. For example, “no sponsorship now or in the future”
  conflicts with confirmed future need even when the user can work today.
- A restriction limited to the start date does not resolve future eligibility.
  With ambiguous wording or silence, flag the unknown period for follow-up. Never
  infer eligibility, rejection or sponsorship from silence. “May sponsor” is
  conditional. Apply the user's stated filters and do not guess immigration status.
- If the user declined to disclose, show employer wording only. Do not filter on
  sponsorship. Do not infer a citizenship rule from a security check alone.
- Note sponsorship wording and relevant facts (e.g. E-Verify participation, if the user
  said it matters) in screening notes outside the application table.
- At application time: quote the exact question, separate current authorization from
  future sponsorship, use only the user's own stated facts, flag ambiguous wording.
  **Never preset a Yes/No answer.**

## 5. Dedupe against history
See `modules/job-search/tracker.md` ("Before recommending"). Never treat missing history as empty.
Merge one employer requisition advertised in multiple countries, retaining all
eligible locations and their respective pay bands. Check distinct requisition IDs
separately even when titles match.

## 6. Shortlist
Keep verified roles with matching core duties that passed screening and history
checks, best fit first, stretches labeled. Summarize skips with reasons, work
authorization exclusions and pending cases with links separately. Follow
`modules/job-search/guide.md` for the first page and subsequent selections.

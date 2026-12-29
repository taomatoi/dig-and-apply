# Changelog

## v0.15.2-beta · Resume attribution checks · Chat Version 1.3.2

- Shorten repeated instructions while keeping all five workflows and DA/1
  compatibility. When condensing a resume, preserve the scope of each
  person's work and distinguish a confirmed outcome from a planned action.
- The optional local checker recognizes more ways to describe selecting
  and booking venues in English, Simplified Chinese and Traditional Chinese.
  It can flag an unclear switch from a colleague to the applicant for review.
- Add regression tests for omitted subjects, completed work versus handoffs,
  package contents and release links.

## v0.15.1-beta · Clear roles in resume bullets · Chat Version 1.3.1

- Check changes of subject after editing and translation in English,
  Simplified Chinese and Traditional Chinese. Keep single-actor bullets concise.
- Review ambiguous returns to the applicant in the local claim checker.
  A prompt to review wording is separate from a conflicting attribution.
- Existing DA/1 experience libraries remain compatible.

## v0.15.0-beta · Focused resumes · Chat Version 1.3

- Give the strongest evidence room. Combine steps of one task and trim
  secondary context before cutting methods, numbers or evidence of actual use.
- Recheck each action against its owner in English, Simplified Chinese and
  Traditional Chinese. Check again after merging, translating or shortening.
- The optional local checker flags common changes in who did what. Its editing
  review can highlight long bullets, repeated stories and misplaced emphasis.
  All flags require judgment. Existing DA/1 records remain compatible.

## v0.14.0-beta · Resume Quality · Chat Version 1.2

- Keep personal actions, collaborators, outputs, actual use, goals and verified
  outcomes distinct. Read existing DA/1 records without forcing a new interview.
- Review the whole inventory before choosing evidence per job. Compare the
  strongest unused alternative with the weakest selected example.
- Read the draft against the posting, verify claims and edit repetitions.
  The installed checker accepts `--inventory` and `--role` alongside existing
  inputs. It can flag missing decisions, skipped candidates, wrong job IDs
  and some changed relationships. It cannot establish semantic fit or certify a CV.

## v0.13.0-beta and Chat Version 1.1 · Carry interview details into the resume

- Compare confirmed interview and library facts with each job before writing.
  Check methods and actual use separately, including for first resumes.
  Recover accidental omissions and explain important cuts outside the resume.
- The installed checker accepts a private per-job `--plan` with source excerpts,
  phrases to check and reasons for exclusions. Mapped checks also flag unused
  additional sources and lost quantities without a plan. Review paraphrases
  manually. Pooled positional input remains a claims-only check.
- The standalone TXT uses the same selection and review steps in chat.
  Existing DA/1 records still work. Reattach them if you move to a new chat.

## v0.12.0-beta · Preserve detail when tailoring existing CVs

- Reuse the original for every role, keep its length by default and handle
  requests to restore detail. Follow explicit page limits and explain cuts.
- Check original contributions against each draft with a private baseline.
  Flag omissions, lost quantities and substantial shortening for review.
  Older claim-only commands still work.
- Support variable-length lists and multi-page entries. Use black text and
  right-aligned dates in the Chinese template. Include a fictional
  two-page Traditional Chinese example in the release.

## v0.11.0-beta · Chinese resume writing and claim checks

- Add a single-column A4 template and local writing guidance for Simplified
  and Traditional Chinese resumes. Support campus and experienced applicants.
- Check Chinese release status, ownership, scope, cadence, measured outcomes,
  named tools, number qualifiers and units against cited evidence.
- Add bilingual regression examples and checks for CJK text wrapping in PDFs.
  These rules flag possible mismatches and still need source review.

## v0.10.0-beta · Guided next steps and a fictional demo

- Show the five entry points at an open-ended start and on demand. Handle
  specific tasks directly, with stable menu numbers across languages.
- After a normal interview, explain how to use the library, what was saved
  and what to try next. Add short, contextual guidance across all modules.
- Support progress and continuation from available records. Respect early
  exits, narrow requests and the user's choice of roles.
- Add a self-contained fictional demo that needs no CV or account access.

## v0.9.0-beta · Optional interviews and broader matching

- Explain the faster route and time commitment upfront. Users can skip
  one question, get results now, pause or cancel in their own words.
- Search straight from a CV. Choose broad exploration by default, precise
  matching or career change. Include transferable and cross-industry work.
- Separate verified matches from pending leads. Use role-specific feedback
  for later searches and offer practical queries when access is limited.

## v0.8.0-beta · Search coverage and experience library exports

- Aim for at least 5 independent sources per search and 5–10 relevant titles
  per direction. Search employers directly and switch queries and sources
  when results are thin. Keep narrower user requests and hard constraints.
- Report checked and blocked sources, duplicates, exclusions, pending results,
  recommendations and remaining roles. Add an optional offline counting helper.
- Introduce the library in Chinese or English, then deliver consolidated
  Markdown and PDF copies where available. Provide a chat fallback. Generate
  STAR interview answers only when requested.

## v0.7.0-beta · Resume fact checks and regional search

- Flag possible changes in personal responsibility, counted subjects and frequency.
  Compare individual lines with cited excerpts and compare the approved draft
  with text extracted from the PDF. Retain the original file-based interface.
- Add Hong Kong sources and examples for functional titles, language requirements
  and eligibility for recent graduates.
- Add mainland China as a separate hiring market with employer, campus, internship
  and general recruitment channels. Mark blocked sources and unverified leads.

## v0.6.0-beta · Broader discovery and user-selected resumes

- Introduce the experience library before the first interview question and offer optional device dictation.
- Explore 8–15 evidence-backed directions by default, with multiple related job
  titles per direction. Add industries, companies and roles at any time.
- Search without a fixed total cap. Show 15–20 verified new roles initially by
  default, report shortfalls and retain unseen matches separately from prior recommendations.
- Wait for job selection before tailoring. Default to 5 resumes per batch, adjustable
  up or down for one request or as a saved preference.
- Apply the same shortlist rules to scheduled discovery. Keep market screening,
  account limits, evidence checks and application tracking intact.

## v0.5.1-beta · Finland

- Expand Finland into a detailed profile. Coverage remains 40 markets.
- Add Work in Finland, Duunitori, Jobly and Jobs in Helsinki alongside Job Market
  Finland, EURES and employer pages.
- Check Finnish and Swedish requirements separately, distinguish remote work
  within Finland from applying abroad, and preserve posted pay periods.

## v0.5.0-beta · Five modules in one install

- Route requests to Dig My Experience, Career Explorer, Resume Tailor, Job Search
  or Career Insights. Keep one entry point and one private set of user records.
- Share evidence, profile, correction and privacy rules. Quick Mode retains its
  two-question limit across handoffs. Standalone edits skip search and tracking.
- Separate skill, evidence, resume, experience and market findings. Count distinct
  postings, report pending evidence separately and prioritize one practical action.
- Add an optional local counting helper and move weekly reviews to Career Insights.
- Replace the complete package when upgrading. Existing private records stay in place.


## v0.4.0-beta · Japan, South Korea, Australia and New Zealand

- Add four market profiles with local sources, job titles, salary terms and document guidance.
- Check English sufficiency, applications from abroad and employer visa support independently.
- Separate hard filters from preferences and keep unresolved hard filters pending.

## v0.3.0-beta · Regional search profiles

- Add local sourcing and screening for Hong Kong, Singapore, the US, Canada,
  the UK, Ireland, the Netherlands and Germany, plus 28 European directory entries.
- Respect country limits, separate required and preferred languages and record
  remote restrictions, pay periods and sponsorship needs for each hiring market.
- Track partial searches by country, source and query. Share history and LinkedIn
  limits across countries. Apply local document defaults to full resumes.

## v0.2.0-beta · Quick Mode and Deep Dive Mode

- Route daily work notes, bullet edits and supplied jobs to Quick Mode. Reuse
  existing evidence and ask at most two questions across an interactive request.
- Explore experience or direction in Deep Dive Mode. Retain the same facts on switches.
- Merge confirmed updates into a matching entry. Distinguish verified saves from
  copyable notes and keep pending outcomes out of resumes.
- Preserve source checks and existing full-resume deliverables in both modes.

## v0.1.0-beta · Installation guide

- Added a ready-to-upload skill ZIP, Chinese quick start, and setup paths for Codex, Claude Code and Claude.

## 2026-12-13 · First simulation round

- [Walked through six fictional scenarios](docs/simulation-round-1.md).
- Added standalone line edits, provisional exploration with sparse evidence,
  guidance on preserving the original audience, and time-specific sponsorship checks.
- Scoped requisition IDs by employer and clarified how to handle uncertain matches.
- Extended the text helper for audience, deliverable, line-initial tools, signed
  values and potential publication changes. Ownership still needs source review.

## v0.1.0-beta · 2026-12-13

- Start with the requested task and reuse saved preferences.
- Check existing evidence before asking one focused question. Produce a confirmed
  library entry, resume bullet and short interview story from a dedicated interview.
- Document Columbia CCE writing sources, rank evidence within each role and check
  employer restrictions on AI assistance.
- Compare whole quantities, units and date ranges. Keep human review mandatory.
- Specify optional host scheduling, partial runs and how to handle missing history.
- Add a fictional walkthrough, a beta test guide and regression tests.
  Run `python3 -IB -m unittest discover -s tests -v` from the repository root.

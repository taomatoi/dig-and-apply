# Dig and Apply · v0.1.0-beta

**Dig up your experience first, then find your direction, then apply to the right jobs.**
先挖经历，再找方向，最后投对的岗位。

A Claude skill that runs your job search with you: it interviews you to find the
experience your resume leaves out, helps you pick a direction by showing you real
postings, tailors a one-page resume to each verified job, and keeps your search running
with a tracker and a list of skill gaps. It never applies or sends anything for you.

![Illustrative example showing a vague onboarding line, a focused question and the resulting bullet](docs/demo.gif)

[Follow the fictional example from first question to application table](examples/walkthrough.md) · [Six fictional test cases](docs/simulation-round-1.md) · [Beta test guide](docs/beta-test.md) · [Changes](CHANGELOG.md)

## What it does

| Stage | What happens | What you get |
|---|---|---|
| 1. Dig up experience | An interview, one question at a time, grounded in your own material. Voice input welcome. | A material library of your real stories, with a resume bullet and interview answer for each confirmed story |
| 2. Choose a direction | Your interests → what your evidence supports → real, current postings you react to | 1–3 target directions and the search terms for them |
| 3. Tailor resumes | One resume per real job posting, only from your material library | One-page PDFs, keyword and change tables |
| 4. Run the search | Collect, verify the posting is really open, dedupe against what you already applied to, tailor, track | An application table: apply link + matching resume per row, plus a gap ledger |

**Key features**
- **Interview, not a form.** Built on the Cognitive Interview, Critical Incident
  Technique, Behavioral Event Interview, The Mom Test and OARS.
- **Show, don't ask.** You choose directions and resume tone by reacting to real
  postings and real drafts.
- **No fabrication.** Every resume line is matched to its source in your material
  library before the PDF is made, and an optional Python helper flags possible quantity, date and name mismatches for human review.
  Gaps are marked TO FILL.
- **Verified postings only.** Checks the employer's own job list, catches agency
  reposts, duplicates and "remote" roles with residency rules.
- **Duplicate checks.** Reviews the tracker, past recommendations and authorized
  email receipts. Missing history leaves a lead pending.
- **LinkedIn limits.** Uses the signed-in browser only and stops at any CAPTCHA or rate limit.
- **Works where you are.** Claude web/app or Claude Code. It checks which tools you have
  and tells you how to do the rest by hand.

## Install

While this repository is private, you need repository access or a copy from its owner.
A link alone does not grant a chat assistant access.

- **Claude web or desktop** — If custom skills are available, upload a ZIP containing
  one folder named `dig-and-apply` with `SKILL.md` directly inside. Rename the extracted
  GitHub folder if needed and zip it again. Keep the references, scripts and assets.
- **Claude Code** — With GitHub access, clone into the personal skills directory if
  the destination is unused.

```sh
git clone https://github.com/taomatoi/dig-and-apply ~/.claude/skills/dig-and-apply
```

- **Codex** — In a project with local skill discovery, place the folder at
  `.agents/skills/dig-and-apply/` and start a new session. Keep private job data outside it.
- **ChatGPT** — If file uploads are available, attach `SKILL.md` and the relevant
  reference files and ask the chat to follow them. This uses the files in that chat.
  Persistent installation, connected accounts and PDF rendering depend on the host.

## Usage

Start with any of these:
- "I don't know what jobs to apply for." → starts with the interview
- "Help me rewrite my resume for this job: <paste the posting>" → tailors one resume
- "Run my job search." → collects, verifies, dedupes and delivers the application table
- "I applied to the Acme one." / "Interview next Tuesday." → updates your tracker
- "What should I learn next?" → reads your gap ledger
- "Weekly review." → what happened this week and the next 3 actions

Start with the task you have in mind. If it is unclear, the skill offers three
starting points and asks one relevant question at a time. Existing preferences carry
over when your private profile is available.

Search runs are manual by default. Recurring runs require an explicit request,
a host scheduler, access to private state and confirmation that the task is active.
The skill itself has no background process.

## Philosophy

1. **Most resume problems are unmined experience, not bad writing.** People forget what
   they did. Check the evidence first.
2. **Apply to fewer jobs rather than invent a single word.**
3. **AI runs the process; you make the judgment calls.** You choose, you approve facts,
   you click Submit.
4. **Show, don't ask.** Reacting to a real posting tells you more than answering "what
   are you good at?".
5. **Every failure becomes a rule.** When something goes wrong, it's written into your
   profile so it doesn't happen again.

## Files

```
SKILL.md                              the workflow and hard rules
profile-template.md                   your preferences, directions, do-not-claim list
references/onboarding.md             first task and profile preferences
references/scheduling.md             optional host-managed searches
references/experience-mining.md       Stage 1 interview guide
references/choosing-direction.md      Stage 2
references/resume-writing.md          Stage 3 tailoring, self-check, PDF
references/search-and-verification.md Stage 4 sources, LinkedIn limits, verification
references/tracker.md                 tracker, dedupe, logging, weekly review
references/outreach.md                drafts for people to contact (on request)
references/gap-ledger.md              skill gaps → learning plan
assets/resume-template.html           three resume layouts
scripts/check_claims.py               flags possible discrepancies for manual review
```

## Privacy

- **Where your data is stored:** wherever you run the skill, never inside the skill's
  own folder. In Claude Code: a folder you choose (e.g. `~/job-search/`). In Claude
  web/app: your own Google Drive (a Doc and a Sheet) if connected, a Claude Project's
  files, or a "save block" of text the skill gives you at the end of each session to
  keep and paste back next time. This repository contains no personal data and the skill sends nothing
  to the author.
- **Who sees it:** you, and the AI tools you connect (subject to their own privacy
  policies). With your permission Gmail is searched for job alerts and application
  receipts. Keep only the relevant status, role and date. Remove sensitive information
  before sharing files. Check the privacy settings of each host and connected tool.
- **How to delete it:** cancel any scheduled task and delete the profile, material library, tracker, gap ledger, resumes and run record
  files (or sheets), and the conversations they're in.
- **Never stored:** ID, passport, visa, social security, bank or card numbers. The skill
  refuses to save them even if you paste them.
- The skill never submits applications or sends messages for you.

## Found a mistake?

When the skill gets something wrong, it fixes that output, finds the step that let it
through and saves a rule to your profile so it doesn't repeat. If the mistake could
happen to anyone, please open an issue at
https://github.com/taomatoi/dig-and-apply/issues (leave out personal details) so
the rule can go into the skill itself.

## Credits

- Resume writing and responsible AI use draw on Columbia University Center for Career Education (CCE) — [Resumes & CVs](https://www.careereducation.columbia.edu/topics/resumes-cvs-home), [Resumes with Impact: Creating Strong Bullet Points](https://www.careereducation.columbia.edu/resources/resumes-impact-creating-strong-bullet-points) and [AI Guidance](https://www.careereducation.columbia.edu/career-resources/ai-guidance). These resources inform the writing approach. The workflow, bullet ranking and delivery format are project choices.

- Structure inspired by Zara Zhang's [frontend-slides](https://github.com/zarazhangrui/frontend-slides)
  skill (show-don't-ask and the support-file table).
- Interview methods: Cognitive Interview (Fisher & Geiselman), Critical Incident
  Technique (Flanagan), Behavioral Event Interview (McClelland), *The Mom Test*
  (Rob Fitzpatrick), OARS from Motivational Interviewing (Miller & Rollnick).
- Built and tested on a real job search by [@taomatoi](https://github.com/taomatoi).

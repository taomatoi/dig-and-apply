# dig-and-apply

**Dig up your experience first, then find your direction, then apply to the right jobs.**
先挖经历，再找方向，最后投对的岗位。

A Claude skill that runs your job search with you: it interviews you to find the
experience your resume leaves out, helps you pick a direction by showing you real
postings, tailors a one-page resume to each verified job, and keeps your search running
with a tracker and a list of skill gaps. It never applies or sends anything for you.

<!-- DEMO: add a GIF or screenshots here: an interview turn, the application table, and a
     before/after resume. -->
![Demo](docs/demo.gif)

## What it does

| Stage | What happens | What you get |
|---|---|---|
| 1. Dig up experience | An interview, one question at a time, using proven interview methods. Voice input welcome. | A material library of your real stories, with numbers you confirmed |
| 2. Choose a direction | Your interests → what your evidence supports → real, current postings you react to | 1–3 target directions and the search terms for them |
| 3. Tailor resumes | One resume per real job posting, only from your material library | One-page PDFs, keyword and change tables |
| 4. Run the search | Collect, verify the posting is really open, dedupe against what you already applied to, tailor, track | An application table: apply link + matching resume per row, plus a gap ledger |

**Key features**
- **Interview, not a form.** Built on the Cognitive Interview, Critical Incident
  Technique, Behavioral Event Interview, The Mom Test and OARS.
- **Show, don't ask.** You choose directions and resume tone by reacting to real
  postings and real drafts.
- **No fabrication.** Every resume line is matched to its source in your material
  library before the PDF is made, and a script flags any number or name it can't find.
  Gaps are marked TO FILL.
- **Verified postings only.** Checks the employer's own job list, catches agency
  reposts, duplicates and "remote" roles with residency rules.
- **No duplicate applications.** Checks your tracker, past recommendations and
  application receipts in your email.
- **Account-safe.** Strict LinkedIn limits; stops at any CAPTCHA or rate limit.
- **Works where you are.** Claude web/app or Claude Code. It checks which tools you have
  and tells you how to do the rest by hand.

## Install

**1. Easiest: send this link to your AI.**
Paste this into Claude (or another agent that supports skills):
```
Use the skill at https://github.com/taomatoi/dig-and-apply to help me with my job search.
```

**2. Claude web / desktop app.**
Download this repository as a ZIP, then upload it as a custom skill in Claude's
settings (the Skills section).

**3. Claude Code.**
```
git clone https://github.com/taomatoi/dig-and-apply ~/.claude/skills/dig-and-apply
```

## Usage

Start with any of these:
- "I don't know what jobs to apply for." → starts with the interview
- "Help me rewrite my resume for this job: <paste the posting>" → tailors one resume
- "Run my job search." → collects, verifies, dedupes and delivers the application table
- "I applied to the Acme one." / "Interview next Tuesday." → updates your tracker
- "What should I learn next?" → reads your gap ledger
- "Weekly review." → what happened this week and the next 3 actions

The first time, it asks a few setup questions in one go (where you are in your search,
locations, work-authorization limits, old resume, tracker, resume language).

## Philosophy

1. **Most resume problems are unmined experience, not bad writing.** People forget what
   they did. Interview first.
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
references/experience-mining.md       Stage 1 interview guide
references/choosing-direction.md      Stage 2
references/resume-writing.md          Stage 3 tailoring, self-check, PDF
references/search-and-verification.md Stage 4 sources, LinkedIn limits, verification
references/tracker.md                 tracker, dedupe, logging, weekly review
references/outreach.md                drafts for people to contact (on request)
references/gap-ledger.md              skill gaps → learning plan
assets/resume-template.html           three resume layouts
scripts/check_claims.py               flags resume numbers and names not in your library
```

## Privacy

- **Where your data is stored:** wherever you run the skill, never inside the skill's
  own folder. In Claude Code: a folder you choose (e.g. `~/job-search/`). In Claude
  web/app: your own Google Drive (a Doc and a Sheet) if connected, a Claude Project's
  files, or a "save block" of text the skill gives you at the end of each session to
  keep and paste back next time. This repository contains no personal data and the skill sends nothing
  to the author.
- **Who sees it:** you, and the AI tools you connect (subject to their own privacy
  policies). Connected tools like Gmail are only read to find job alerts and application
  receipts.
- **How to delete it:** delete the profile, material library, tracker and run record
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

- Structure inspired by Zara Zhang's [frontend-slides](https://github.com/zarazhangrui/frontend-slides)
  skill (show-don't-ask, one-round questions, support-file table).
- Interview methods: Cognitive Interview (Fisher & Geiselman), Critical Incident
  Technique (Flanagan), Behavioral Event Interview (McClelland), *The Mom Test*
  (Rob Fitzpatrick), OARS from Motivational Interviewing (Miller & Rollnick).
- Built and tested on a real job search by [@taomatoi](https://github.com/taomatoi).

## License

MIT

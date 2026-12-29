# Dig and Apply

**English** · [中文使用指南](README.zh-CN.md)　|　[Chat Version · TXT](#chat-version) · [Try it](#try-it) · [Design decisions](#design-decisions-and-testing) · [Install](#install) · [Download the skill ZIP](https://github.com/taomatoi/dig-and-apply/releases/download/v0.15.2-beta/dig-and-apply.zip)

**Turn everyday work into evidence for your next job.** Dig and Apply works in chats that read text files and as an installable skill for Codex, Claude Code and Claude. It helps you explore career paths, find openings, tailor resumes and decide what to learn next.

I built this for my own job search. A one-page resume leaves out details that might matter for the next role. Dig and Apply keeps those details in a private **experience library**. Each draft draws on the facts you confirm.

## Chat Version

**[Open Chat Version 1.3.2 (TXT)](docs/Dig-and-Apply-Chat-v1.3.2.txt)** and click **Download raw file** (↓). Use this one file in Gemini, ChatGPT or another chat that reads TXT attachments, especially if the assistant can’t open GitHub links. It covers all five tasks. For a persistent skill in a supported app, use the [ZIP installation instructions](#install).

| When | What to do |
|---|---|
| First time | Attach the TXT and say “Use Dig and Apply in English. Show the menu.” Or attach your CV and job description and ask for an editable Word resume. |
| Your records are in an old chat | Attach the TXT **in that chat** and say “Check what you can still read and export both.” Save `Experience_Library.md` and `Job_Preferences.md` privately. To update just one, say “export experience” or “export preferences”. |
| New chat, different assistant or new version | Attach the latest TXT and either or both private files. Say “Read my records, tell me what’s missing and continue.” If the old chat is inaccessible, bring a saved backup or your original CV. |

The TXT contains instructions only. Keep personal files off GitHub. For application tracking, request a separate `Search_History.md` export. Live search and downloads depend on the chat. If it returns text, save each record separately.

## What does “assisted with onboarding” mean?

![Fictional example. Alex starts with “Assisted with onboarding.” A follow-up question uncovers a checklist that two shift leads used to train new hires.](docs/demo.gif)

In this fictional example, Alex wrote the checklist and two shift leads taught the new hires. Here’s how that distinction affects three job requirements.

| What the employer needs | How the skill uses the evidence |
|---|---|
| Write training materials | “Created a one-page checklist with screenshots of the returns process that two shift leads used to train new hires.” |
| Lead training sessions | Describe how Alex supported the trainers. The story gives no evidence that Alex led a session. |
| Report on course completion | Check an earlier report for Alex's contribution before claiming this skill or recommending a course. |

[Follow Alex from interview to application table](examples/walkthrough.md) · [See the gap analysis](examples/walkthrough.md#career-insights)

## Try it

If your assistant can read public GitHub files, paste this into a chat. Otherwise, attach the [Chat Version](#chat-version) and ask for the demo.

> Use https://github.com/taomatoi/dig-and-apply. Read SKILL.md and references/demo.md. Show me the five options, then walk me through the fictional demo in English without accessing my accounts or personal files.

For your own search, say **“guide me”** or start with any task below. You can bring an existing resume, a job posting or just one story.

| # | Task | Try saying |
|---|---|---|
| 1 | [Dig My Experience](modules/experience/guide.md) | “I helped with onboarding. Ask me one question at a time to find out what I actually contributed.” |
| 2 | [Career Explorer](modules/career-explorer/guide.md) | “I like writing instructions. What jobs outside retail use that skill?” |
| 3 | [Job Search](modules/job-search/guide.md) | “Find customer education jobs in London. Show me the requirements and original links.” |
| 4 | [Resume Tailor](modules/resume-tailor/guide.md) | “Tailor my resume to this posting. Show me what changed and the evidence for each edit.” |
| 5 | [Career Insights](modules/career-insights/guide.md) | “Compare these three postings with my experience. What should I learn or document first?” |

Say **“menu”** to see the choices, **“progress”** to check what was saved, **“next step”** for a suggestion or **“resume where we left off”** to continue from available records.

**Quick Mode** handles a focused request with up to two follow-up questions. **Deep Dive Mode** explores one story at a time. Say “skip this question” to change topics or “show results now” to finish early. You can also skip the interview entirely.

<details>
<summary><strong>What you get at each step</strong></summary>

- **An experience library.** Type or dictate a story. After an interview, review confirmed facts, draft bullets and open questions separately. Where file export is available, take away Markdown and PDF copies.
- **A career map.** Explore 8–15 directions by default, with several job titles per direction. Ask for a narrower list or add a company, field or location at any time.
- **A shortlist.** A broad search aims to show 15–20 verified new openings initially. If fewer qualify, you see the actual count, the sources checked and the gaps. Ask for more or select a role by ID, such as “Tailor J07.”
- **Application materials.** For selected jobs, the table pairs each application link with its tailored resume. Each resume comes with a keyword review and a record of edits. The default batch is five resumes and you can change it. You decide what to submit.
- **A next step.** A gap review separates missing skills, missing proof, resume omissions, experience requirements and market restrictions. Ask for a weekly review to look across applications.

</details>

<details>
<summary><strong>Searching across markets</strong></summary>

The [market directory](references/regional-search.md) covers 41 markets, with 14 detailed profiles and local starting points for 27 more. State your work location, language requirements and any need for sponsorship separately.

> Find learning design roles in Germany where I can work in English. Include roles where German is preferred. Check whether I can apply from abroad and whether the employer offers visa support.

A broad search aims to check at least five independent sources, try 5–10 titles per direction and visit employer sites. A narrower request takes priority. The [coverage report](references/search-and-verification.md#coverage-report) lists duplicates, exclusions and pending checks. Access depends on the tools you authorize. LinkedIn requires an authorized signed-in browser and the search stops at a CAPTCHA or rate limit.

</details>

<details>
<summary><strong>Working in English and Chinese</strong></summary>

Both versions give the most space to evidence for the target role, combine steps of the same task and recheck who did what after editing. For example, if you checked records and your supervisor merged them, the resume should preserve that handoff. Existing experience libraries still work.

You can describe your work in one language and request a resume in another. For Chinese resumes, the [writing guide](references/resume-zh.md) covers campus recruiting and experienced hires, with a [single-column A4 template](assets/resume-zh.html). PDF creation requires a compatible host and fonts. Both samples use fictional information.

[Mainland China sample (PDF)](https://github.com/taomatoi/dig-and-apply/releases/download/v0.12.0-beta/example-zh-CN.pdf) · [Two-page Hong Kong sample (PDF)](https://github.com/taomatoi/dig-and-apply/releases/download/v0.12.0-beta/example-zh-HK.pdf)

</details>

## How does the review work?

Try the same experience library with two job descriptions. Ask “Which example did you lead with for each job, and why?”

Both versions first collect the available facts. They search by tasks and outcomes, compare the best unused alternative, then read each draft from the employer’s perspective. The assistant checks who did what and edits out repetition before delivery. These are separate passes by the assistant. No outside reviewer receives your files. Search tags help locate evidence and never prove a skill.

## Where did my interview details go?

> Tailor my resume to this job. Show me where you used what we discussed and explain any important cuts.

Both versions now compare the finished resume with the confirmed details from your interview, even if you started without a CV. If you changed chats, bring your saved experience library. The TXT guides the assistant through the comparison. The installable version also [checks for omissions](shared/fact-checking.md) when Python and private files are available. Review the wording, especially after translation.

## Tailoring an existing CV

> Here is my full CV and two job descriptions. Start both versions from the original. Keep the level of detail and explain any cuts.

A two-page CV can stay two pages. Quick Mode limits questions only. Say “too short” to recover relevant details from the original. A user request or employer limit can change the length. For a full edit the assistant [checks for omissions](shared/fact-checking.md) as well as unsupported claims. Automated checks require Python, private files and a complete inventory. Review the results before submitting.

## Design decisions and testing

I changed the workflow after early users described where they got stuck.

| User feedback | What I changed |
|---|---|
| Details from the interview disappeared in the resume. | Compare each new fact with the final wording and explain important cuts, even without a starting CV. |
| An existing CV kept coming back too short. | Added a comparison with the original for each job, including lost responsibilities and numbers. |
| Recommendations stayed too close to the roles on the resume. | [Broadened discovery](references/matching.md) to include transferable skills. Someone who coordinated online events can explore on-site coordination while keeping their actual experience clear. |
| A full interview took too long for a quick search. | [Added an early exit](https://github.com/taomatoi/dig-and-apply/commit/d1ffebdf002e1d634dbc828dc968062100516788) and a direct route from an existing resume to job search. |
| A user finished the library and missed the other features. | [Added a five-choice menu and a suggested next step](https://github.com/taomatoi/dig-and-apply/commit/515ac8711b42676ff343d44c96b24586c100aec0) after the interview. |

[SKILL.md](SKILL.md) routes each request to one of five guides. They share [private records](shared/privacy.md) and [evidence checks](shared/fact-checking.md). Three optional Python scripts [flag changes in resume claims](scripts/check_claims.py), [count search results](scripts/search_coverage.py) and [summarize gaps](scripts/gap_summary.py). The checks can miss a change in meaning, so review each claim against its source.

Run the offline tests from the repository root with `python3 -IB -m unittest discover -s tests`. The suite checks the written rules and Python helpers. Live job access and conversation quality depend on the host.

[Six fictional test cases](docs/simulation-round-1.md) · [First-use test guide](docs/beta-test.md) · [Changelog](CHANGELOG.md)

## Install

For the installable skill, review the [instructions](SKILL.md) and [claim checker](scripts/check_claims.py) before installing. Download **[dig-and-apply.zip](https://github.com/taomatoi/dig-and-apply/releases/download/v0.15.2-beta/dig-and-apply.zip)** from the [v0.15.2-beta release](https://github.com/taomatoi/dig-and-apply/releases/tag/v0.15.2-beta). GitHub's automatic source archives include development files and use a different folder structure.

| Platform | Setup |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) with local skill discovery | Extract the whole folder into `~/.agents/skills/`. Check for `~/.agents/skills/dig-and-apply/SKILL.md`. For a single project, use its `.agents/skills/` directory. Open a new session and type `$dig-and-apply`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Extract the whole folder to `~/.claude/skills/dig-and-apply/`. Start a session and type `/dig-and-apply`. |
| [Claude web or desktop](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload the intact ZIP under **Plugins → Add → Upload plugin**. In the Customize layout, use **Skills → + → Create skill → Upload a skill**. Availability depends on account settings and code execution permissions. |
| Gemini, ChatGPT or another chat with TXT support | Follow the [Chat Version steps](#chat-version). Skip the ZIP. |

**Check the setup.** Ask “Use Dig and Apply. Show me the menu.” You should see five choices and an invitation to try the demo.

**Updating the installed skill?** Replace the entire skill folder or re-upload the new ZIP. Keep your private records separately. In a new session, give the assistant access to them or paste your last saved entry.

## Privacy

Keep personal records outside the skill and any shared repository. The skill has no hosted account or reporting service. Your AI provider and connected tools have their own data policies. Use redacted examples when [reporting an issue](https://github.com/taomatoi/dig-and-apply/issues).

Keep identity documents, bank details and other sensitive information out of chat. Email checks require permission. Scheduled searches require an explicit request and a compatible scheduler. The skill never sends messages or submits applications. To remove saved data, cancel scheduled tasks and delete private files and conversations from the services you used. See [storage and corrections](shared/privacy.md).

## Credits

Built by [@taomatoi](https://github.com/taomatoi). Resume guidance draws on Columbia University's Center for Career Education resources on [resumes](https://www.careereducation.columbia.edu/topics/resumes-cvs-home), [writing strong bullets](https://www.careereducation.columbia.edu/resources/resumes-impact-creating-strong-bullet-points) and [responsible AI use](https://www.careereducation.columbia.edu/career-resources/ai-guidance).

The interview draws on the Cognitive Interview, Critical Incident Technique, Behavioral Event Interview, *The Mom Test* and OARS. The [Agent Skills](https://agentskills.io/) structure also takes inspiration from Zara Zhang's [frontend-slides](https://github.com/zarazhangrui/frontend-slides).

[中文使用指南](README.zh-CN.md) · [Back to top](#dig-and-apply)

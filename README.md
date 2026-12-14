# Dig and Apply · v0.4.0-beta

**Dig up your experience first, then find your direction, then apply to the right jobs.**
先挖经历，再找方向，最后投对的岗位。

**An AI agent skill for Codex, Claude Code and Claude.** Start with one line from
your resume. Dig and Apply records daily wins, turns confirmed details
into a reusable experience library and helps tailor applications to verified jobs.
You review the facts and submit each application yourself.

**[Download the skill ZIP · 下载安装包](https://github.com/taomatoi/dig-and-apply/releases/download/v0.4.0-beta/dig-and-apply.zip)** · [Install](#install) · [Release notes](https://github.com/taomatoi/dig-and-apply/releases/tag/v0.4.0-beta)

## 一句话开始 · Start with one request

> 请使用 https://github.com/taomatoi/dig-and-apply 里的技能。先读取 SKILL.md 和相关参考文件。请用 Quick Mode 帮我记录今天完成的一件事。先问我做了什么。如果不能保存，给我一条可以复制的记录。

支持读取仓库的助手可以先在当前对话里试用。若无法读取文件或想持续使用，请按下方步骤安装。

| 模式 | 你可以这样说 | 会得到什么 |
|---|---|---|
| **Quick Mode · 快速模式** | “帮我记一下今天的项目”“只改这条 bullet”“按这个 JD 改简历” | 已有信息够用就直接做，整次请求最多追问两次。没法写入时会给你可复制的记录。 |
| **Deep Dive Mode · 深度模式** | “我不知道实习有什么值得写”“我不知道适合什么岗位” | 一次问一个问题。梳理经历时生成素材条目、简历要点和面试故事，探索方向时结合真实岗位。 |

按需求自动选择，随时可以说“先记下来”或“继续深挖”。两种模式共用一份私人素材库，并执行相同的事实核查。换对话时请确保助手能读取你的素材库，或贴回上次的记录。

## 中文快速上手

1. 下载上方的 `dig-and-apply.zip`。安装前可在本仓库查看技能说明和脚本。
2. **Claude 网页版或桌面版** 直接上传 ZIP。进入 Plugins → Add → Upload plugin。旧界面可用 Customize → Skills → + → Create skill → Upload a skill。找不到入口时，检查是否开启了代码执行和文件创建，以及所在组织是否允许上传。
3. **Codex 或 Claude Code** 解压一次。把整个 `dig-and-apply` 文件夹放进对应的技能目录，具体路径见下方 [Install](#install)。任选一种平台即可。
4. 新开对话，试试这句话。

> 请用 dig-and-apply 帮我梳理一段经历，每次只问一个问题。等我确认事实后，帮我写一条英文简历 bullet，标出依据，不要补编数字。

第一轮可以只说一件做过的小事，不需要连接邮箱。请先隐去个人联系方式和公司机密。请勿把简历、邮箱截图或投递记录发到公开的 GitHub Issues。

![Illustrative example showing a vague onboarding line, a focused question and the resulting bullet](docs/demo.gif)

[Follow the fictional example from first question to application table](examples/walkthrough.md) · [Six fictional test cases](docs/simulation-round-1.md) · [Beta test guide](docs/beta-test.md) · [Changes](CHANGELOG.md)

## 按地区找工作 · Regional search

[地区指南 · Market directory](references/regional-search.md) 收录 40 个市场，包括日本、韩国、澳大利亚、新西兰、香港、新加坡、美国、加拿大和 32 个欧洲市场。可以只搜一个城市，也可以分批跨国搜。实际能查哪些网站取决于助手的联网和登录权限。

> 帮我找欧洲用英语工作的 Instructional Designer 岗位。先查英国、爱尔兰、荷兰，再查德国和其他欧洲国家。当地语言只是加分的可以保留，要求不明确的单独列出。告诉我哪些国家还没查。

> 帮我找日本和韩国的 Learning Designer 岗位。我只用英语工作，目前人在海外。请分别核实是否只用英语就能工作、是否接受海外申请、是否支持首次办理工作签证。三项都必须满足，证据不足的单独列出。

> 搜澳大利亚和新西兰的培训协调岗位。保留薪资原币种，标明雇主退休金缴款是否已包含在报价里。

> 只看香港的 Training Officer 和培訓主任。分开标明粤语、普通话和书面中文要求。保留原薪资和计薪周期。

> Find English-speaking customer education roles in Germany. Include roles where German is a plus. Flag unclear language requirements and check which countries remote hires can work from.

The guide provides 12 detailed profiles and local starting points for 28 more markets.
In Japan, South Korea, Australia, New Zealand and other cross-border searches,
set separate requirements for working in English, applying from abroad and employer
visa support. Unknowns on required filters stay out of the application table.
For a broad English-language search in Europe, the default order starts with the UK,
Ireland and the Netherlands, then Germany. Your chosen locations take priority.
The assistant records coverage, checks language and work restrictions against the
posting and keeps pay in the original currency and period. It cannot determine
immigration eligibility or guarantee access to a job board.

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
- **Tool availability.** Search, email, file creation and scheduling depend on
  the host and permissions. Start with a single interview without connecting accounts.

## Install

The [Agent Skills](https://agentskills.io/) package has one folder named
`dig-and-apply`. It contains `SKILL.md`, the profile template, references,
the resume template and a Python helper. Review the files before installing.
Use the **dig-and-apply.zip** release asset. GitHub's automatically generated
source archives include development files and a different folder name.

| Platform | How to install |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) with local skill discovery | Extract the ZIP. Put the folder in `~/.agents/skills/` for personal use or `.agents/skills/` inside a project for that project. Check for `dig-and-apply/SKILL.md` inside the chosen directory. Open a new session and invoke `$dig-and-apply`. |
| Claude Code | Extract the ZIP. Put the folder in `~/.claude/skills/` and start a session with `/dig-and-apply`. |
| [Claude web or desktop](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload the intact ZIP in Plugins → Add → Upload plugin. On the Customize layout, use Skills → + → Create skill → Upload a skill. Enable file creation and code execution if needed. Organization settings may restrict uploads. |
| File-based chat, including ChatGPT | Attach the extracted `SKILL.md` and relevant references, then ask the assistant to follow them in the current chat. Check that the host can read the files before relying on them. |

Try “Use dig-and-apply to interview me about a project. Ask one question at a time.”
Keep personal files outside the skill and any shared repository.

## Usage

You can start without choosing a mode. Switch at any time by saying “just save
this” or “dig deeper.” Both modes share one private library and the same rules
for checking facts. To resume across sessions, provide access to that library
or paste the previous entry.

- **Quick Mode** — “Log the onboarding guide I wrote today.” Save a work note,
  update an existing entry, edit one bullet or tailor a resume to a specific job.
  With enough evidence, expect zero questions. Otherwise expect at most two across
  the request. A full resume keeps the source checks and change log.
- **Deep Dive Mode** — “I can't tell which experiences matter.” Explore one
  story at a time. Turn confirmed stories into a library entry, a resume bullet
  and an interview answer, or explore possible directions with current postings.

If storage is unavailable, copy the unsaved entry somewhere private. The skill
does not provide a hosted account or guarantee cross-chat memory.

Start with any of these:
- "I don't know what jobs to apply for." → starts with the interview
- "Help me rewrite my resume for this job: <paste the posting>" → tailors one resume
- "Run my job search." → collects, verifies, dedupes and delivers the application table
- "I applied to the Acme one." / "Interview next Tuesday." → updates your tracker
- "What should I learn next?" → reads your gap ledger
- "Weekly review." → what happened this week and the next 3 actions

When the task is unclear, the skill asks one clarifying question. It reuses preferences from your available private profile.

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
references/regional-search.md        local sources, language, work rights and pay
references/search-and-verification.md Stage 4 sources, LinkedIn limits, verification
references/tracker.md                 tracker, dedupe, logging, weekly review
references/outreach.md                drafts for people to contact (on request)
references/gap-ledger.md              skill gaps → learning plan
assets/resume-template.html           three resume layouts
scripts/check_claims.py               flags possible discrepancies for manual review
```

## Privacy

- **Where your data is stored:** wherever you run the skill, never inside the skill's
  own folder. In Codex or Claude Code, choose a private folder outside a shared checkout.
  In a web app, use your own Google Drive if connected, private project
  files, or a "save block" of text the skill gives you at the end of each session to
  keep and paste back next time. The release contains a blank profile. The skill has no reporting service.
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

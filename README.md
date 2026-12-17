# Dig and Apply · v0.11.0-beta

**One skill, five ways to start.** Record a win, explore a career direction,
search for jobs, tailor a resume or review what is holding you back.
Use plain language in Codex, Claude Code or Claude. You review the facts
and submit every application yourself.

**只装一次，直接说你现在想做什么。** 五个模块共用你授权读取的私人素材和求职记录，可以从任一项开始。

**[Download the skill ZIP · 下载安装包](https://github.com/taomatoi/dig-and-apply/releases/download/v0.11.0-beta/dig-and-apply.zip)** · [Install](#install) · [Release notes](https://github.com/taomatoi/dig-and-apply/releases/tag/v0.11.0-beta)

## 第一次用 · Start here

**复制这句发给 AI**

> 请使用 https://github.com/taomatoi/dig-and-apply 里的求职技能，先读取 SKILL.md 和相关指南。请展示五个功能，让我选从哪一步开始。每完成一个阶段，结合我的情况推荐下一步。

想先看效果，回复 **「体验一下」**，不用上传简历或连接账号。也可以直接[查看虚构演示](references/demo.md)。

- **带我走一遍**　从你最需要的地方开始。完成一个阶段后，助手会说明已完成的内容、保存状态和建议的下一步。
- **只做一件事**　直接说「帮我找香港的运营工作」或「只改这一条简历」。随时可以跳过采访。
- **菜单** 显示全部功能。**查看进度** 回顾已有成果。**下一步** 只给建议。**继续** 从能读取的上次记录恢复。换对话后如果没有记录，可以贴回上次的内容。

Say **menu** for all five options, **demo** for a fictional walkthrough or **guide me** for personalized guidance. Use **progress**, **next step** or **resume where we left off** when needed. You can also go straight to any task.

## 选一句直接试 · Start anywhere

| 模块 | 你可以这样说 | 会得到什么 |
|---|---|---|
| 1 [Dig My Experience](modules/experience/guide.md) | 我今天做了一份入职指南，先帮我记下来。 | 一条有来源的素材和保存状态 |
| 2 [Career Explorer](modules/career-explorer/guide.md) | 我喜欢写教程，有哪些岗位适合我？ | 默认探索 8–15 个有依据的方向，每个方向提供多个相关职位名称，可以继续扩展 |
| 3 [Job Search](modules/job-search/guide.md) | 帮我搜日本和韩国的英语岗位。 | 初步推荐默认展示 15–20 个核实去重后的岗位，选定后再做简历 |
| 4 [Resume Tailor](modules/resume-tailor/guide.md) | 只改这条 bullet，保留我实际负责的范围。 | 单条修改，或按要求为已核实的职位定制整份简历 |
| 5 [Career Insights](modules/career-insights/guide.md) | 看这几份 JD 和我的简历，最值得先补什么？ | 按证据归类的问题、影响范围和一个优先行动 |

**已整理完素材库？** 可以直接说「用这份素材帮我找工作」或「这是 JD，帮我定制简历」。菜单里的数字只在显示对应选项后用于选择功能。选具体岗位时说「给 J02 做简历」。

支持读取仓库的助手可以先在当前对话里试用。若无法读取文件或想持续使用，请按下方步骤安装。

| 模式 | 你可以这样说 | 会得到什么 |
|---|---|---|
| **Quick Mode · 快速模式** | “帮我记一下今天的项目”“只改这条 bullet”“按这个 JD 改简历” | 已有信息够用就直接做，整次请求最多追问两次。没法写入时会给你可复制的记录。 |
| **Deep Dive Mode · 深度模式** | “我不知道实习有什么值得写”“我不知道适合什么岗位” | 一次问一个问题。访谈结束后给你素材库、简历要点和待补充清单，按需准备 STAR 面试回答，探索方向时结合真实岗位。 |

按需求自动选择，随时可以说“先记下来”或“继续深挖”。两种模式共用一份私人素材库，并执行相同的事实核查。换对话时请确保助手能读取你的素材库，或贴回上次的记录。

**想快一点？** 可以直接发简历找工作，不用先接受采访。深聊可能会花点时间，开始前助手会说明选择。说「跳过这题」可以换个话题，说「跳过」或「不想说了」随时结束提问，直接用已有信息整理结果。「先暂停」留到下次继续，「全部取消」会停止整个任务。

## 中文快速上手

1. 下载上方的 `dig-and-apply.zip`。安装前可在本仓库查看技能说明和脚本。
2. **Claude 网页版或桌面版** 直接上传 ZIP。进入 Plugins → Add → Upload plugin。旧界面可用 Customize → Skills → + → Create skill → Upload a skill。找不到入口时，检查是否开启了代码执行和文件创建，以及所在组织是否允许上传。
3. **Codex 或 Claude Code** 解压一次。把整个 `dig-and-apply` 文件夹放进对应的技能目录，具体路径见下方 [Install](#install)。任选一种平台即可。
4. 新开对话，试试这句话。

> 请用 dig-and-apply 帮我梳理一段经历，每次只问一个问题。等我确认事实后，帮我写一条英文简历 bullet，标出依据，不要补编数字。

开始建素材库时，可以打字，也可以用手机或电脑的语音输入。像聊天一样讲一件做过的小事就行，助手会整理出以后改简历能用的细节。第一轮不需要连接邮箱。请先隐去个人联系方式和公司机密。请勿把简历、邮箱截图或投递记录发到公开的 GitHub Issues。

**访谈结束后能带走什么？** 支持文件导出时，你会收到可继续编辑的 `Experience_Library.md` 和方便阅读的 `Experience_Library.pdf`。只能聊天时，会在对话里给你可复制的素材库。有旧素材但本次读不到时，会注明只包含本次访谈。已确认事实、待核实信息和简历草稿会分开标记。

![Illustrative example showing a vague onboarding line, a focused question and the resulting bullet](docs/demo.gif)

[Follow the fictional example from first question to application table](examples/walkthrough.md) · [Six fictional test cases](docs/simulation-round-1.md) · [Beta test guide](docs/beta-test.md) · [Changes](CHANGELOG.md)

## 先挑岗位，再做简历 · Choose jobs first

默认用**广泛探索**，也可以说「精准匹配」或「转行探索」。助手会结合做过的事、可迁移技能、跨行业机会和兴趣来找方向。比如做过线上活动排期、对接合作伙伴，也可以探索线下活动协调。没有确认的现场执行经验不会写进简历。

你可以说「J03 我喜欢跟客户沟通的部分，J05 只是工资低」。下一轮会参考具体原因。只表示喜欢不会触发简历制作。网站访问受限时，助手会提供可复制的关键词和搜索渠道。[查看匹配规则](references/matching.md)

职业方向按实际工作内容区分。同一个岗位的不同叫法放在一起，避免用近义词凑数。你随时可以补充行业、公司和职位。真实岗位搜索不设固定总数上限，首次展示数量和简历批量可以分开设置。符合条件的岗位不够时，会列出实际数量和未查完的范围。

常规搜索每轮尽量查 **至少 5 个独立来源**，每个职业方向尝试 **5–10 个相关职位名称**，并直接查目标公司的招聘页。结果偏少时，继续用当地叫法、职责关键词和其他渠道查找。只想看一家公司的职位时，仍然只查你指定的范围。

每轮附[搜索覆盖报告](references/search-and-verification.md#coverage-report)，列出实际查到的来源、受限网站、去重、排除、待核实和剩余岗位数。只打开首页或遇到登录验证的来源会单独说明。平台显示的估算总数不会算入实际结果。

| 你可以这样说 | 会发生什么 |
|---|---|
| “再加教育科技行业、Adobe 和 Customer Education Specialist。” | 保留原来的方向和筛选条件，补充新目标。 |
| “再看一批岗位。” | 接着查尚未展示的岗位，沿用之前的编号，不自动生成简历。 |
| “我选 J02、J06、J11，帮我做简历。” | 只为选中的岗位复核并定制，投递表里附对应文件。 |
| “选前 8 个，这次 8 份放一批。” | 这次按 8 份交付，原来的设置不变。 |
| “以后每批 10 份。” | 有保存权限时更新个人偏好。只改设置不会开始做简历。 |

Career Explorer starts with 8–15 supported directions and several job titles per
direction. Expand or narrow the list at any time. Job Search has no fixed total
cap. Aim for 5 or more independent sources and 5–10 relevant titles per
direction. Check employer sites directly, try alternate queries when results
are scarce and report actual coverage and gaps. The first shortlist defaults to 15–20 verified new roles, or fewer if that
is all that qualifies. Source limits and verification still apply. Choose rows
before tailoring. The default is 5 resumes per batch. Ask for any positive batch
size once or set a lasting preference. A direct request to tailor a specific JD
already identifies the job.

## 按地区找工作 · Regional search

[地区指南 · Market directory](references/regional-search.md) 收录 41 个市场，包括中国大陆、香港、日本、韩国、澳大利亚、新西兰、新加坡、美国、加拿大和 32 个欧洲市场。可以只搜一个城市，也可以分批跨国搜。实际能查哪些网站取决于助手的联网和登录权限。

> 帮我找欧洲用英语工作的 Instructional Designer 岗位。先查英国、爱尔兰、荷兰，再查德国和其他欧洲国家。当地语言只是加分的可以保留，要求不明确的单独列出。告诉我哪些国家还没查。

> 帮我找芬兰用英语工作的 Learning Designer 岗位，芬兰语或瑞典语只是加分的可以保留。请分别标出能否从海外申请、是否需要在芬兰居住，以及雇主是否协助办理工作居留许可。

> 帮我找日本和韩国的 Learning Designer 岗位。我只用英语工作，目前人在海外。请分别核实是否只用英语就能工作、是否接受海外申请、是否支持首次办理工作签证。三项都必须满足，证据不足的单独列出。

> 搜澳大利亚和新西兰的培训协调岗位。保留薪资原币种，标明雇主退休金缴款是否已包含在报价里。

> 帮我找上海和深圳的培训专员、学习发展和课程研发岗位，校招、社招分开列。保留原始薪资区间和薪数，写明哪些网站需要登录才能继续核实。

> 只看香港的 Training Officer 和培訓主任。分开标明粤语、普通话和书面中文要求。保留原薪资和计薪周期。

> Find English-speaking customer education roles in Germany. Include roles where German is a plus. Flag unclear language requirements and check which countries remote hires can work from.

香港增加 cpjobs、JobMarket 和高校官网，筛选时核对职级和应届生例外。中国大陆支持 BOSS 直聘、前程无忧、猎聘、智联招聘、实习僧、国家大学生就业服务平台等渠道。部分平台需要登录或客户端，能访问首页不代表已核实岗位。

The guide provides 14 detailed profiles and local starting points for 27 more markets.
Hong Kong and mainland China use separate sources, eligibility and salary checks.
When a board is restricted, the assistant reports the gap and checks direct employer sources.
In Japan, South Korea, Australia, New Zealand and other cross-border searches,
set separate requirements for working in English, applying from abroad and employer
visa support. Unknowns on required filters stay out of the shortlist and application table.
For [Finland](references/regional-search.md#fi--finland--芬兰), use Work in Finland,
Job Market Finland, Duunitori and Jobly. Add Jobs in Helsinki for the capital area.
For a broad English-language search in Europe, the default order starts with the UK,
Ireland and the Netherlands, then Germany. Your chosen locations take priority.
The assistant records coverage, checks language and work restrictions against the
posting and keeps pay in the original currency and period. It cannot determine
immigration eligibility or guarantee access to a job board.

## What it does

Choose any task in plain language. The skill loads the relevant guide. Quick Mode
and Deep Dive Mode control how many questions you want, across all five modules.
A full search can use several modules. A single edit stops after the edit.

Interviews are optional and can take a while. Say “skip this question”
to move on or “skip” to get results from what you have shared so far.
Search directly with a resume. Broad exploration is the default. You can
ask for precise matching or a career change. Explain what you liked about
a role to guide the next search without selecting it for a resume.

### 中文简历 · Chinese resumes

支持简体和繁体中文。可用中文聊经历，按雇主要求输出中文或英文简历。新建中文简历时提供 A4 单栏模板。校招突出教育、实习和项目，社招优先展示工作成果。用户或雇主有指定格式时优先沿用。

> 用简体中文帮我申请这份校招岗位，突出实习和课程项目。保留「协助」和「约」等限定词。

> 請用香港繁體中文改這份履歷，把相關工作經驗放在教育背景之前。

[中文写作指南](references/resume-zh.md) · [HTML 模板](assets/resume-zh.html) · [简体校招示例 PDF](https://github.com/taomatoi/dig-and-apply/releases/download/v0.11.0-beta/example-zh-CN.pdf) · [香港繁体社招示例 PDF](https://github.com/taomatoi/dig-and-apply/releases/download/v0.11.0-beta/example-zh-HK.pdf)

示例为虚构资料。PDF 导出取决于平台的文件生成能力及可用中文字体。没有可用的 PDF 工具时，助手会提供可编辑文本并说明待检查事项。

### Resume Tailor · 简历事实核查

助手会把每条简历内容和你确认过的原始素材逐条对照。有 Python 和私有文件权限时，助手会自动运行[本地核查脚本](scripts/check_claims.py)，再比对导出的 PDF 文字。你不需要自己准备核查文件。

例如，素材写“定期协助 12 位区域负责人”，简历误写“每周主管 12 个区域”。助手会分别检查职责、数字指向的对象和频率，修正或删去缺乏依据的表述。未确认的内容不会写进投递文件。

中文核查覆盖部分常见的职责、范围、频率、单位、工具、成果和发布状态变化。例如「录制了视频，尚未发布」改成「发布视频」，或把「80 人次」写成「80 人」。脚本只能提示风险，翻译、主语和因果关系仍需逐条核对。

The [claim review guide](shared/fact-checking.md) includes a runnable example,
the source map format and exit codes. The helper checks common English patterns
and Simplified and Traditional Chinese wording. It can miss subtle changes or flag supported wording.
The assistant still reviews each claim. Without local execution, it checks the
evidence directly and identifies which automated checks were unavailable.

### Career Insights · 求职复盘

每轮搜索结束会分别列出本轮和累计最常见的三项缺口，标注分母、硬要求和加分项。你也可以单独提供一份 JD 或投递表请求复盘。缺少历史数据时，只分析手上能核实的部分。

| Type | 需要确认的区别 | Action |
|---|---|---|
| Skill | 确认还不会用岗位要求的工具 | Practice a specific task |
| Evidence | 做过，但缺少岗位要求的作品或证明 | Find a redacted example |
| Resume | 素材已有，投递版本没写清楚 | Revise the relevant line |
| Experience | 缺实际年限或特定场景经验 | Explore adjacent roles |
| Market | 签证、居住地或语言硬要求与个人条件冲突 | Adjust the search separately |

**虚构示例**　3 个相关岗位中，1 个要求当地居住，另外 2 个中有 1 个要求你确认还不会的工具。报告会分别写“居住地限制 1/3”和“工具缺口 1/2”。素材里没提到的能力会标为待确认。仅凭拒信或没有回复，无法判断简历出了什么问题。

Ask for a weekly review to compare application cohorts, separate this week's
events from older submissions and choose one concrete growth task. The skill
distinguishes employer feedback from possible explanations. See the
[worked example](examples/walkthrough.md#career-insights).

**Key features**
- **Guided interviews.** Built on the Cognitive Interview, Critical Incident
  Technique, Behavioral Event Interview, The Mom Test and OARS.
- **Show, don't ask.** You choose directions and resume tone by reacting to real
  postings and real drafts.
- **Evidence checks.** Each line is compared to its cited source. Keep missing
  facts marked TO FILL in your private notes only.
- **Verified postings only.** Checks the employer's own job list, catches agency
  reposts, duplicates and "remote" roles with residency rules.
- **Duplicate checks.** Reviews the tracker, past recommendations and authorized
  email receipts. Missing history leaves a lead pending.
- **LinkedIn limits.** Uses the signed-in browser only and stops at any CAPTCHA or rate limit.
- **Tool availability.** Search, email, file creation and scheduling depend on
  the host and permissions. Start with a single interview without connecting accounts.

## Install

The [Agent Skills](https://agentskills.io/) package has one folder named
`dig-and-apply`. It contains one `SKILL.md`, five module guides, shared rules,
references, a resume template and two optional local Python helpers. Review the files before installing.
Use the **dig-and-apply.zip** release asset. GitHub's automatically generated
source archives include development files and a different folder name.

| Platform | How to install |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) with local skill discovery | Extract the ZIP. Put the folder in `~/.agents/skills/` for personal use or `.agents/skills/` inside a project for that project. Check for `dig-and-apply/SKILL.md` inside the chosen directory. Open a new session and invoke `$dig-and-apply`. |
| Claude Code | Extract the ZIP. Put the folder in `~/.claude/skills/` and start a session with `/dig-and-apply`. |
| [Claude web or desktop](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload the intact ZIP in Plugins → Add → Upload plugin. On the Customize layout, use Skills → + → Create skill → Upload a skill. Enable file creation and code execution if needed. Organization settings may restrict uploads. |
| File-based chat, including ChatGPT | Attach the extracted `SKILL.md`, the requested module guide and any needed support files, then ask the assistant to follow them in the current chat. Check that the host can read the files before relying on them. |

**Updating an earlier version** · Replace the whole skill folder or re-upload the
new ZIP. Keep private records outside the skill. Continue using
the existing profile, library, tracker and gap ledger. No migration is required.
旧版用户请整体更新技能包，原有私人素材、投递表和缺口记录继续使用。历史统计缺少岗位明细时会单独标注。

Try “Use dig-and-apply. Show the five things I can do and how to see a demo.”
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
  story at a time. Get a consolidated library, reusable bullets and open questions.
  Where supported, download Markdown and PDF copies. Ask for a STAR answer
  when you want to practice. You can also explore directions with current postings.

If storage is unavailable, copy the unsaved entry somewhere private. The skill
does not provide a hosted account or guarantee cross-chat memory.

Start with any of these:
- "I don't know what jobs to apply for." → compares interests with available evidence
- "Help me rewrite my resume for this job: <paste the posting>" → tailors one resume
- "Run my job search." → verifies, deduplicates and shows a shortlist for selection
- "Tailor J02 and J08." → rechecks the chosen roles and delivers the application table
- "I applied to the Acme one." / "Interview next Tuesday." → updates your tracker
- "What should I learn next?" → reads your gap ledger
- "Weekly review." → weekly events, up to 3 actions and one growth task

An open-ended start shows the menu. For an ambiguous task the skill may ask one clarifying question when welcome. It reuses preferences from your available private profile.

Search runs are manual by default. Recurring runs require an explicit request,
a host scheduler, access to private state and confirmation that the task is active.
The skill itself has no background process.

## Files

```
SKILL.md                          single entry point, task selection and hard rules
modules/experience/               work notes and interviews
modules/career-explorer/          evidence, directions and example jobs
modules/job-search/               search, tracking, scheduling and outreach drafts
modules/resume-tailor/            bullet edits and application documents
modules/career-insights/          gap analysis and weekly reviews
shared/                           private profile template, library, fact checks and privacy
references/                       navigation, demo, matching, markets and job verification
assets/resume-template.html       three general resume layouts
assets/resume-zh.html             Chinese resume layout for campus and experienced hires
scripts/check_claims.py           local checks of source-linked claims and PDF text
scripts/search_coverage.py        local counts for an observed search run
scripts/gap_summary.py            optional counts from classified job records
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

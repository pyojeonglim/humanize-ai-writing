**English** · [한국어](README.ko.md)

<h1 align="center">humanize-ai-writing</h1>

<p align="center">
  <strong>AI drafts in Korean and English all wear the same costume: "결론적으로", "중요한 역할을 합니다", "delve", "tapestry", "game-changer".<br />This skill strips the costume — and keeps every fact.</strong><br />
  <sub>An agent skill (Claude Code · Codex · Cursor · OpenClaw) with 37 Korean + 21 English + 5 structural rules, 6 tone presets, and a zero-dependency Python linter that scores AI slop 0–100.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/humanize-ai-writing/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/humanize-ai-writing?style=flat&color=171512&label=Stars&logo=github&logoColor=white" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Python-3.8%2B%20%C2%B7%20stdlib%20only-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.8+ stdlib only" />
  <img src="https://img.shields.io/badge/Languages-KO%20%C2%B7%20EN-0E6B63?style=flat" alt="Languages: Korean, English" />
  <img src="https://img.shields.io/badge/Rules-63%20(37%20KO%20%C2%B7%2021%20EN%20%C2%B7%205%20S)-C4502A?style=flat" alt="63 rules" />
  <img src="https://img.shields.io/badge/Presets-6-3182F6?style=flat" alt="6 tone presets" />
  <img src="https://img.shields.io/badge/Compatible-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20OpenClaw-6B4EE6?style=flat" alt="Compatible: Claude Code, Codex, Cursor, OpenClaw" />
  <a href="commits/main"><img src="https://img.shields.io/github/last-commit/pyojeonglim/humanize-ai-writing?label=Last%20Update&style=flat&color=171512" alt="Last Update" /></a>
</p>

Most "humanizer" skills are English-only and stop at a list of banned words.
**`humanize-ai-writing` is an opinionated Korean + English writing editor for agents** — it knows
Korean translationese (피동 chains, `~에 대해`, `~에 대한 이해가 중요합니다`, `~뿐만 아니라 ~하기도 합니다`),
English AI slop (`delve`, `tapestry`, `landscape`, `not just X, but Y`, em-dash stacks, forced triads),
and the formats people actually publish in: X hooks, blogs/newsletters, business email, reports,
Instagram, and LinkedIn.

**Core rule: 내용·사실은 왜곡하지 않고, AI가 붙인 거품·문투만 걷어낸다.** Numbers, names, dates,
quotes, links, code, and your conclusion stay exactly as they are. Only the costume changes.

```bash
npx skills add pyojeonglim/humanize-ai-writing
```

```bash
python3 scripts/ai_slop_lint.py examples/01-x-post-ko.before.md   # 64/100 HIGH
python3 scripts/ai_slop_lint.py examples/01-x-post-ko.after.md    # 0/100 PASS
```

One command installs the skill into your agent. No terminal? Copy the prompt below, or see
[Install per agent](#install-per-agent).

---

## Try it in 3 seconds

Paste this into any agent after installing the skill:

```text
Humanize this. Keep every fact, number, and name — only strip the AI padding:
[paste your draft here]
```

Korean one-liner:

```text
한국어 AI 티 없애줘. 사실·숫자·이름은 그대로 두고 문체만 다듬어. X 게시물 톤으로.
[초안 붙여넣기]
```

No install at all: open [`SKILL.md`](SKILL.md), copy the whole file into your chat, and paste your
draft underneath.

---

## Before → After at a glance

| | Before (AI draft) | After (human) | Score |
|---|---|---|---|
| **KO · X post** (`x-hook`) | 🚀 오늘은 여러분께 정말 혁신적인 소식을 전해드리고자 합니다! … 이 스킬은 체계적인 규칙과 효율적인 프리셋을 제공함으로써 글쓰기 품질 향상에 중요한 역할을 합니다. ✅ … ✅ … | AI 티 나는 한국어 글, 이제 린터로 걸러냅니다. GitHub에 humanize-ai-writing 스킬을 공개했어요. … 설치: npx skills add pyojeonglim/humanize-ai-writing | 64 HIGH → **0 PASS** |
| **KO · Blog / newsletter** | 안녕하세요, 여러분! 오늘은 … 에 대해 자세히 알아보도록 하겠습니다. 첫째, … 둘째, … 셋째, … 결론적으로, … 큰 도움이 되셨기를 바랍니다. | 지난주 우리 팀은 AI로 보고서 초안 12개를 썼고, 그중 3개가 "AI가 쓴 것 같다"는 말과 함께 돌아왔습니다. 내용이 틀린 건 아니었어요. … | 65 HIGH → **0 PASS** |
| **KO · Business email** | 제목: [긴급] 프로젝트 일정 관련하여 협조 요청드립니다. 먼저 바쁘신 와중에도 … 단순한 일정 변경을 넘어 … 불가피한 결정이라고 할 수 있습니다. … 양해해 주시기 바라며 … | 제목: 1차 검수 일정 변경 요청 (12/24 → 12/29). 1차 검수 일정을 12월 24일에서 12월 29일로 닷새 미루고자 메일드립니다. … 회신은 12월 22일(화)까지 부탁드립니다. | 61 HIGH → **0 PASS** |
| **EN · LinkedIn / Product Hunt** (`linkedin-ph`) | I'm thrilled to announce the launch of humanize-ai-writing — a game-changer! In today's fast-paced world, AI text has become a tapestry of clichés. Let's dive in! … | I built a linter that catches AI-sounding writing in Korean and English, and I'm sharing it as a free, open-source skill… It scores a draft from 0 to 100. My first draft scored 100 (HIGH); after three rewrites it scored 8 (PASS). | 84 HIGH → **0 PASS** |

Six full pairs live in [`examples/`](examples/): Korean X post, blog/newsletter, business email, English
LinkedIn/Product Hunt launch, Korean Instagram/community caption, and a Korean report/proposal.

More same-fact rewrites:

| AI draft | Human rewrite |
|---|---|
| 많은 관심과 기대 부탁드립니다! 🙏 | *(stop at the link, date, or fact — no anticipation request)* |
| 이는 단순히 도구의 문제가 아니라 신뢰의 문제입니다. | 읽는 사람은 내용보다 문체를 먼저 봅니다. |
| We're excited to announce an intelligent, scalable, and seamless workflow that plays a pivotal role in elevating your productivity. | You can now pause your membership for up to three months. |
| 결론적으로, 체계적인 검수 체계를 구축하는 것이 중요하다고 할 수 있습니다. | 29일까지 검수본을 넘기고, 2차 일정은 그대로 둡니다. |
| It's important to note that the tool is free. Ultimately, the future of writing is bright. | The tool is free and open source. |

---

## Linter preview — `scripts/ai_slop_lint.py`

Zero dependencies. Python 3.8+ standard library only. Scores any Korean or English text file (or
stdin) against the same 63 rules the skill teaches.

```text
$ python3 scripts/ai_slop_lint.py examples/01-x-post-ko.before.md examples/01-x-post-ko.after.md

ai_slop_lint v1.0.0 · 2 file(s)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 examples/01-x-post-ko.before.md
  lang ko    · 309 chars · 12 sentences · 0 dash(es) · 5 emoji · 0% bullets
  AI-Slop Index: 64/100  [HIGH]  █████████████░░░░░░░

  Line   Rule   Wt    Match                         Fix
  ----------------------------------------------------------------------
  1      K06    +4    "혁신적인"                     형용사를 빼고 무엇이/얼마나 좋아지는지 팩트로.
  1      K18    +3    "여러분"                      독자를 부르지 말고 바로 말한다.
  1      S02    +2    "🚀"                         Keep at most one emoji, or none.
  1      S05    +3    "🚀 오"                       Drop the emoji prefix from headings.
  3      K08    +5    "주목받고 있습니다"             왜 중요한지 한 문장으로 바로 말한다.
  3      K20    +5    "단순한 글쓰기 보조를 넘어"       부정 절반을 지우고 실제 주장만 남긴다.
  5      K04    +6    "중요한 역할을 합니다"           무엇이 어떻게 중요해지는지 구체적 행동·결과로.
  … +3 more hit(s) (use --format json for all)

  Rule totals: K06 +12 (4x), S02 +10 (5x), K05 +8 (2x), K04 +6 (1x), K08 +5 (1x), K20 +5 (1x)
  → Rewrite before publishing. Run the SKILL.md rewrite pass, then re-lint.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 examples/01-x-post-ko.after.md
  lang ko    · 190 chars · 5 sentences · 0 dash(es) · 0 emoji · 0% bullets
  AI-Slop Index: 0/100  [PASS]  ░░░░░░░░░░░░░░░░░░░░
  no AI-writing patterns found — looks human.
```

```bash
python3 scripts/ai_slop_lint.py draft.md                    # table, colored in a TTY
python3 scripts/ai_slop_lint.py --lang en post.md           # force English rules
python3 scripts/ai_slop_lint.py --lang ko draft.md          # force Korean rules
cat draft.txt | python3 scripts/ai_slop_lint.py -           # stdin
python3 scripts/ai_slop_lint.py --format json examples/*.md # machine-readable
```

| Score | Grade | Meaning |
|---|---|---|
| 0–14 | `PASS` | Reads human. Publish. |
| 15–34 | `MILD` | A few tells — light touch on the top rules. |
| 35–59 | `WARN` | Clearly AI-flavored — rewrite before publishing. |
| 60–100 | `HIGH` | Heavy slop — rewrite from the first line. |

Exit code is `0` when every file is below `--threshold` (default 35) and `1` otherwise, so it drops
straight into CI or a pre-publish hook. Every example pair passes: **6 Before files score 61–84
HIGH; 6 After files score 0–2 PASS** (see [`examples/sample-lint-output.txt`](examples/sample-lint-output.txt)).

---

## What it catches

### Korean — 번역투 · GPT/Claude 문투 (37 rules)

| Group | Examples (rule IDs in `SKILL.md`) |
|---|---|
| Openers & closers | `오늘은 ~에 대해 알아보겠습니다` · `결론적으로` · `마무리하며` · `큰 도움이 될 것입니다` · `~해보시는 것은 어떨까요` · `많은 관심과 기대 부탁드립니다` · `보고 싶습니다/기대됩니다` · `지금 바로 확인해보세요` |
| Hollow clichés | `중요한 역할을 합니다` · `주목할 필요가 있습니다` · `가능성을 열어줍니다` · `~에 대한 이해가 중요합니다` · `시사점을 제공합니다` · `선택이 아닌 필수` · `살펴봐야 합니다` · `~할 수 있도록 도와줍니다` |
| Translationese & passive | `~에 대해/대한` 남발 · `체계적인/혁신적인/효율적인` · `되어지고` · `이루어지고 있습니다` · `~라고 할 수 있습니다` · `~을 통해/함으로써` · `이를 통해` · `~와 관련하여` · `단순한 ~을 넘어` · `~뿐만 아니라 ~하기도 합니다` |
| Hype, voice & filler | `여러분` · `매우/굉장히` · `게임 체인저` · `~의 시대가 도래` · `첫째·둘째·셋째` · `또한/아울러` · `다양한 측면에서` · `~의 세계로 초대/여정` · `질문형 훅` |

### English — AI slop tells (21 rules)

| Group | Examples |
|---|---|
| Stock vocabulary & hype | `delve`, `unleash`, `harness`, `leverage`, `utilize`, `elevate`, `tapestry`, `testament`, `realm`, `landscape`, `seamless`, `robust`, `pivotal`, `game-changer`, `cutting-edge`, `transformative`, `state-of-the-art` |
| Openers, closers & structure | `In today's fast-paced world`, `In a world where…`, `It's not just X, it's Y`, `more than just`, `It's important to note`, `Notably,`, `That said,`, `In conclusion`, `Ultimately,`, `Let's dive in`, `Key takeaways`, `Here's what`, `Here's the thing`, `Whether you're a X or a Y` |
| Chatbot & abstraction | `Great question!`, `I'd be happy to help`, `Hope this helps`, `Let me know if you need anything else!`, `the intersection of`, `the landscape of`, `unlock the potential`, `reimagine`, `redefine`, `a catalyst for`, `stands as a testament`, `the future is bright`, `this changes everything` |

### Structural — both languages (5 checks)

Em-dash / en-dash overuse (`—`, `–`) · decorative emoji (`🚀✨✅🔥🙏`) · bullet-list dump (≥ 8 bullets
or ≥ 50% bullet lines) · bold-label bullets (`- **Label:** …` ×2+) · emoji-prefixed headings (`### 🚀 …`).

> The linter is a ruler, not a writer. It can't see irony, genre, or a quoted phrase you have to
> keep. When a hit is intentional, leave it and say why.

---

## 6 tone presets

| # | Preset | Use for | Shape |
|---|---|---|---|
| 1 | `x-hook` | X / Threads post or thread opener | 1–3 lines, one usable fact, 0–1 hashtag, no CTA |
| 2 | `blog-newsletter` | Blog, newsletter, long-form | Takeaway title → scene/number → 2–4 statement headings → next step |
| 3 | `business-email` | Email, Slack / Teams DM | Subject = ask + date → ask in line 1 → numbered proposals → deadline |
| 4 | `report-proposal` | Report, proposal, one-pager | Action title with number → 현황 → 운영 → 목표 → 요청/일정 |
| 5 | `instagram-community` | Instagram caption, community post | Friendly 해요체, 2–5 lines, 3–6 hashtags below, caption + first comment split |
| 6 | `linkedin-ph` | LinkedIn, Product Hunt, English X | First 2 lines = hook with a number, 60–200 words, link line at the end |

Preset details, hard bans, and micro before/after for each are in [`SKILL.md`](SKILL.md#tone-presets).

---

## Install per agent

<details>
<summary><b>Any agent — Skills CLI (recommended)</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing
# global for every project:
npx skills add pyojeonglim/humanize-ai-writing --global
# a single agent:
npx skills add pyojeonglim/humanize-ai-writing --global --agent claude-code   # or codex / cursor
```

The CLI reads the root [`SKILL.md`](SKILL.md) (or `skills/humanize-ai-writing/SKILL.md`, an identical
copy) and installs it into your agent's skills folder.
</details>

<details>
<summary><b>Claude Code</b></summary>

Plugin marketplace:

```text
/plugin marketplace add pyojeonglim/humanize-ai-writing
/plugin install humanize-ai-writing@humanize-ai-writing
```

Or copy the skill folder:

```bash
git clone https://github.com/pyojeonglim/humanize-ai-writing.git /tmp/haiw
mkdir -p ~/.claude/skills
cp -r /tmp/haiw/skills/humanize-ai-writing ~/.claude/skills/
```

Then ask Claude Code: `Humanize docs/draft.md and show me the before/after score.`
</details>

<details>
<summary><b>Cursor</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing --global --agent cursor
```

Or copy `skills/humanize-ai-writing/` into `.cursor/skills/` (project) or `~/.cursor/skills/` (global).
</details>

<details>
<summary><b>Codex</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing --global --agent codex
```

Or copy `skills/humanize-ai-writing/` into `~/.codex/skills/` (or your project's skills directory).
</details>

<details>
<summary><b>OpenClaw</b></summary>

```bash
openclaw skills install git:pyojeonglim/humanize-ai-writing
```

Or manually:

```bash
mkdir -p ~/.openclaw/skills/humanize-ai-writing
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/humanize-ai-writing/main/skills/humanize-ai-writing/SKILL.md \
  -o ~/.openclaw/skills/humanize-ai-writing/SKILL.md
```

`SKILL.md` sits at the repo root and in `skills/humanize-ai-writing/`, so either layout loads.
Restart the gateway or start a new session, then check with `openclaw skills list`.
</details>

<details>
<summary><b>No terminal — chat only</b></summary>

Open [`SKILL.md`](SKILL.md), copy the whole file, paste it into the chat, then paste your draft below
it with `Humanize this:`. Works in ChatGPT, Claude, Gemini, and any chat window.
</details>

<details>
<summary><b>Use the linter standalone (no agent)</b></summary>

```bash
git clone https://github.com/pyojeonglim/humanize-ai-writing.git
cd humanize-ai-writing
python3 scripts/ai_slop_lint.py my-draft.md
```

No `pip install`, no virtualenv — standard library only.
</details>

---

## SKILL.md spec compliance

- **Format:** [Agent Skills](https://agentskills.io) `SKILL.md` — YAML frontmatter plus a Markdown body.
- **Frontmatter:** `name: humanize-ai-writing` (lowercase, hyphenated, matches the skill directory),
  a keyword-rich `description` stating *what* it does and *when* to use it, `license: MIT`, and
  `metadata` (`version`, `languages`, `presets`, `rules`).
- **Two canonical locations:** root [`SKILL.md`](SKILL.md) (for skills CLIs and OpenClaw root installs)
  and [`skills/humanize-ai-writing/SKILL.md`](skills/humanize-ai-writing/SKILL.md) (identical copy,
  checked by the test suite).
- **Plugin manifests** for Claude Code, Cursor, Codex, and the `.agents` marketplace are included so
  marketplace-based installs work.
- **Progress disclosure:** the body says when to use the skill, what never to change (facts, quotes,
  code, conclusions), the workflow step by step, the rule bank with IDs, the 6 presets, linter usage,
  and return formats.
- **Self-validating:** `python3 -m unittest discover -s tests -v` checks rule counts, every
  Before/After example pair (HIGH → PASS), CLI exit codes, JSON output, mirror parity, and manifests.

---

## Repo layout

```text
humanize-ai-writing/
├── SKILL.md                       # Agent Skills spec entry point (English + Korean rules)
├── skills/humanize-ai-writing/SKILL.md   # identical copy for skills-folder discovery
├── scripts/ai_slop_lint.py        # AI-Slop Index CLI (stdlib only, 63 rules)
├── examples/                      # 6 Before → After pairs + sample-lint-output.txt
├── tests/test_ai_slop_lint.py     # stdlib unittest suite
├── .claude-plugin/ .cursor-plugin/ .codex-plugin/ .agents/plugins/
├── .github/workflows/validate.yml # CI: tests + linter gate
├── README.md · README.ko.md · LICENSE (MIT)
```

---

## Why this exists

`blader/humanizer` and similar repos proved people want an agent skill that strips AI writing tells —
but almost all of them stop at English vocabulary. Korean AI drafts have their own fingerprint:
`~에 대해`, `~라고 할 수 있습니다`, `중요한 역할을 합니다`, `결론적으로`, `첫째·둘째·셋째`,
`많은 관심과 기대 부탁드립니다`. And writers need output shaped for the place it goes — an X hook is
not a report, and an Instagram caption is not a LinkedIn post.

This repo takes the ideas of the popular humanizer skills (protect facts, cut inflated claims, kill
chatbot wrappers, delete tidy conclusions) and adds what they don't have: Korean translationese
rules, 6 format presets, and a scoring linter that makes progress measurable.

## License

MIT — see [LICENSE](LICENSE). Built by [@pyojeonglim](https://github.com/pyojeonglim).

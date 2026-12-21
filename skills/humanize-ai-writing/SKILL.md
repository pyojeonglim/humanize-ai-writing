---
name: humanize-ai-writing
description: |
  Rewrite Korean and English drafts so they read like a person wrote them —
  without changing a single fact. Use when editing or reviewing X/thread hooks,
  blog posts and newsletters, business emails and Slack messages, reports and
  proposals, Instagram/community posts, or LinkedIn/Product Hunt copy for
  AI-writing tells: Korean translationese (피동·번역투·상투어·"~에 대해"·"중요한 역할을
  합니다"·"결론적으로"), English AI slop (delve, tapestry, testament, landscape,
  seamless, game-changer, "not just X, but Y", em-dash stacks, forced triads,
  "It's important to note", chatbot filler, tidy conclusions), bullet-list dumps
  and decorative emoji. Ships 6 purpose-built tone presets (X, blog/newsletter,
  business email/Slack, report/proposal, Instagram/community, LinkedIn/Product
  Hunt) and a zero-dependency scoring linter (scripts/ai_slop_lint.py). Core rule:
  strip the AI padding, keep the facts.
license: MIT
metadata:
  version: "1.0.0"
  languages: [ko, en]
  presets: 6
  rules: 63
---

# Humanize AI Writing (한국어 · English)

**Strip the AI padding. Keep the facts.** This skill rewrites drafts so a reader
cannot tell a model wrote them. It never invents, drops, or softens what the
draft says: numbers, names, dates, quotes, links, code, and the writer's
conclusion stay exactly as they are. Only the costume changes.

Two directions, one skill:

- **Korean** — removes 번역투 (translationese), GPT/Claude 문투, stiff Sino-Korean
  calques, passive chains, hollow clichés, and chatbot sign-offs. 37 rules (`K01`–`K37`).
- **English** — removes AI slop vocabulary, inflated significance, "not just X, but
  Y" contrasts, em-dash stacks, forced triads, and chatbot wrappers. 21 rules (`E01`–`E21`).
- **Both** — five structural checks (`S01`–`S05`): dash overuse, emoji decor, bullet dumps,
  bold-label bullets, emoji headings.

`scripts/ai_slop_lint.py` scores any draft from 0 to 100 against those 63 rules, so
"does this sound like AI?" becomes a number you can check before and after.

---

## When to use

- The user pastes text and asks to "humanize / 자연스럽게 / AI 티 없애 / 매끄럽게 / 다듬어".
- Writing or reviewing any of the 6 preset formats (see [Tone presets](#tone-presets)).
- Before publishing an AI-assisted draft on X, a blog, a newsletter, email, a report,
  or Instagram.
- Reviewing only: point out the lines that read as AI and why, without rewriting.

**Do not use** for code, data, SQL, legal text that must keep exact wording, or
literary translation. Do not "fix" informal chat or rants that are already human —
if the draft contains two unrelated tells or a chatbot wrapper, fix only that passage.

---

## The workflow

1. **Pick the preset** — match the purpose (X hook, blog, email, report, Instagram,
   LinkedIn). If the user names a format, that is the preset. Apply its length,
   politeness level, and structure.
2. **Lint first (optional but fast)** — run `python3 scripts/ai_slop_lint.py <file>`
   or paste the text into the linter to get a baseline score and the exact lines to fix.
3. **Rewrite by the pattern bank** — delete, split, or merge; start from the
   concrete point; restore the writer's own voice. Rewrite *sentences*, not just words.
4. **Lint again** — target `PASS` (0–14). Do not chase 0 at the cost of voice; a
   deliberate emoji or one dash is fine.
5. **Fact-diff before returning** — re-read the original and confirm every number,
   name, date, link, quote, request, and conclusion survived untouched.

### What to protect (takes precedence over every rule below)

- **Facts and numbers** — amounts, dates, counts, units, rankings, deadlines, links.
- **Names, titles, codes** — product names, people, companies, file paths, command names.
- **Direct quotes** — copy them character-for-character, punctuation included. No style
  rule applies inside quotes.
- **The writer's conclusion and certainty level** — keep "likely" as likely, "confirmed"
  as confirmed. Do not upgrade an attempt into a promise or a correlation into a cause.
- **Requests and next steps** — who must do what by when.
- **Code, YAML frontmatter, tables, data, link targets** — never rewrite these.

If a passage needs a concrete detail the draft does not give (a number, an example),
do not invent one. Simplify, or mark it with `[ ]` for the writer to fill.

---

## Tone presets

Choose one, then apply its shape. Presets decide pronoun, length, and ending; the
pattern bank below decides what to cut in both languages.

| # | Preset | Use for | Length | Voice | Hard bans |
|---|--------|---------|--------|-------|-----------|
| 1 | `x-hook` | X / Threads single post or thread opener | 1 post: 1–3 short lines (≤ 280 chars) | 1st person or plain fact; confident | "여러분", hype opener, "지금 확인하세요" CTA, 2+ emoji, hashtag walls |
| 2 | `blog-newsletter` | Blog post, newsletter, long-form email | 400–1,500 words; 2–4 headings | Friendly expert; "해요체" or plain "~합니다" | "오늘은 ~ 알아보겠습니다", "결론적으로" recap, bold-label bullets everywhere |
| 3 | `business-email` | Work email, Slack/Teams DM | ≤ 150 words; subject = action + date | Polite, direct, 존댓말 | "먼저 감사드립니다" padding, "최선을 다하겠습니다" filler, vague action (who/when missing) |
| 4 | `report-proposal` | Report, proposal, one-pager, 회의록 | As long as needed; action title | Factual; "~입니다" or 개조식 | 추상 형용사, "~할 것으로 기대됩니다", "첫째·둘째·셋째" prose padding, "시사점" |
| 5 | `instagram-community` | Instagram caption, community post | 2–5 short lines + 3–6 hashtags | Friendly 존댓말 ("해요체"), never 반말 | "여러분", emoji bullets, "지금 바로 확인해보세요", "많은 관심 부탁드립니다" |
| 6 | `linkedin-ph` | LinkedIn post, Product Hunt launch, X (EN) | 60–200 words; first 2 lines = hook | 1st person, specific numbers | "thrilled to announce", "game-changer", "Let's dive in", "Here's what", em-dash stacks |

### Preset 1 — `x-hook` (X / Threads 짧은 훅)

- Line 1 is the hook: a fact, a number, or a change the reader can use **today**.
- One idea per post. If a thread: post 1 = the claim, posts 2–N = one proof each, last = link.
- Hashtags: 0–1. Emoji: 0–1. No "여러분", no questions as openers, no "자세히 알아보기".

```
Before: 🚀 오늘은 여러분께 정말 혁신적인 소식을 전해드리고자 합니다! 이 스킬은 체계적인 규칙으로 글쓰기 품질 향상에 중요한 역할을 합니다.
After:  AI 티 나는 한국어 글, 이제 린터로 걸러냅니다. 번역투 30여 가지를 찾아 표시하고, 6가지 톤으로 다듬어 줍니다.
```

### Preset 2 — `blog-newsletter` (블로그 · 뉴스레터)

- Title states the specific takeaway, not the topic ("AI가 쓴 보고서, 팀장이 반려한 이유는 문체였다").
- Open with the scene or the number. No "안녕하세요 여러분, 오늘은 ~".
- 2–4 subheadings phrased as statements or questions a reader actually asks.
- Close with a next step, a teaser that names the exact next topic, or nothing.
  Never "결론적으로" / "큰 도움이 되셨기를 바랍니다" / "앞으로도 유익한 정보를 전달드리겠습니다".

### Preset 3 — `business-email` (비즈니스 이메일 · 슬랙)

- Subject = what you want + the date: `1차 검수 일정 변경 요청 (12/24 → 12/29)`.
- First sentence after the greeting = the ask. Reason = second sentence.
- Proposals: numbered, 2–3 max. Include who does what by when.
- Close with a concrete deadline and what happens next. No "먼저 감사드립니다",
  "다름이 아니라", "널리 양해해 주시기 바랍니다", "최선을 다하겠습니다".

### Preset 4 — `report-proposal` (보고서 · 기획안)

- Title = action + number: `2027년 상반기 사내 AI 교육, 3월 2일 개강 · 예산 1,200만 원`.
- Sections: 현황 → 운영/내용 → 목표 → 요청/일정. Lead each with the conclusion.
- Keep numbers and units exactly. Use 개조식/bullets only for true lists (targets, budget lines).
- Cut "첫째·둘째·셋째" prose paragraphs, "~할 것으로 기대됩니다", "시사점을 제공합니다",
  "중요한 역할을 합니다", "체계적인·효율적인".

### Preset 5 — `instagram-community` (인스타 · 커뮤니티)

- Friendly polite Korean: 해요체. Never 반말 unless the user explicitly says so.
- 2–5 short lines with line breaks in between; one concrete detail per line
  (price, waiting time, hours, location, one useful tip).
- Caption and first comment are separate deliverables when the user asks for both.
- Hashtags below the body, 3–6, no emoji bullets, no "여러분", no "지금 바로 확인해보세요".
- Reserve "보고 싶다 / 기대된다" for cases where the user explicitly asks for a straight
  opinion — and even then write the reason, not the feeling alone.

### Preset 6 — `linkedin-ph` (영문 링크드인 · 프로덕트 헌트)

- First 2 lines carry the whole hook: "I built…", "It scores…", a concrete number.
- 60–200 words. Short paragraphs. 0–1 em-dash; 0–2 emoji.
- Bullets only for feature lists (3–4 lines), never for narrative.
- Close with install/repo/link line. No "Let's dive in", "Here's what makes it…",
  "It's important to note", "Ultimately", "Let me know if you'd like a deep dive!".

---

## Korean pattern bank (37 rules)

Grouped by what they do. The linter uses the same IDs (`K01`–`K37`), so a lint hit
points you straight at the fix.

### A. Openers & closers — cut the throat-clearing

| ID | AI pattern | Fix |
|----|-----------|-----|
| K01 | `오늘은 ~에 대해 알아보겠습니다 / 살펴보겠습니다 / 말씀드리고자 합니다`, `이번 글에서는 ~`, `지금부터 ~` | Delete the announcement; open with the first fact or number. |
| K02 | `결론적으로`, `요약하자면`, `마무리하며`, `이상으로 ~ 알아보았습니다`, `종합적으로 볼 때` | Delete the recap paragraph, or end on a next step or exact next topic. |
| K16 | `도움이 됩니다`, `큰 도움이 될 것입니다`, `도움을 드립니다` | Say what the reader does or gets instead. |
| K17 | `~해보시는 것은 어떨까요?`, `~하시기 바랍니다`, `추천드립니다`, `참고하시기 바랍니다` | State the fact; one plain sentence beats a polite nudge. |
| K21 | `~의 세계로 초대합니다`, `여정을 시작하세요`, `새로운 여정`, `탐험을 시작` | Name the place/action literally. |
| K26 | `많은 관심과 기대 부탁드립니다`, `기대해 주세요`, `기대됩니다`, `보고 싶습니다/보고 싶어요`, `정말 기대됩니다` | Stop at the fact, date, or link. Don't solicit anticipation. |
| K37 | `앞으로도 다양한 인사이트를 지속적으로 전달드리겠습니다`, `유익한 정보를 전달드리겠습니다` | Delete, or name the actual next post. |
| K19 | `지금 바로 확인해보세요`, `놓치지 마세요`, `아래에서 확인하세요`, `함께 알아보아요` | Keep only the link, deadline, or condition. |

**Before → After**
> 결론적으로, AI 글쓰기 도구는 유용하지만 최종 결과물은 사람의 손을 거쳐야 합니다. 이 글이 큰 도움이 되셨기를 바랍니다. 많은 관심과 기대 부탁드립니다!
>
> → 리포트의 결론은 그대로 두고, 거품만 걷어내면 됩니다. 다음 편에서는 자주 걸린 규칙 다섯 가지를 소개할게요.

### B. Hollow clichés — say the actual thing

| ID | AI pattern | Fix |
|----|-----------|-----|
| K04 | `중요한/핵심적인/결정적인 역할을 합니다 · 담당합니다 · 수행합니다` | Say what changes because of it, or delete. |
| K08 | `주목할 필요가 있습니다`, `주목받고 있습니다`, `주목할 만합니다`, `눈길을 끌고 있습니다` | Give the reason it matters in one sentence. |
| K09 | `가능성을 열어줍니다`, `토대를 마련합니다`, `지평을 열다`, `판도를 바꾸다`, `패러다임을 전환`, `재정의하다` | Subject + plain verb: what actually changes. |
| K13 | `~에 대한 이해가 중요합니다`, `이해가 필요합니다`, `이해를 돕습니다` | State the consequence of not knowing. |
| K25 | `시사하는 바가 큽니다`, `시사점을 제공합니다`, `중요성을 강조합니다`, `~을 뒷받침합니다` | "그래서 다음에 무엇을 할지" in one line. |
| K28 | `선택이 아닌 필수`, `필수 요소로 자리 잡았습니다` | Say why it is required and for whom. |
| K30 | `살펴봐야 합니다`, `짚어봐야 합니다`, `고려해야 합니다`, `유념해야 합니다`, `간과해서는 안 됩니다` | Replace the nudge with the action itself. |
| K31 | `~할 수 있도록 도와줍니다`, `가능하게 합니다`, `~에 도움을 줍니다` | Make the subject do the action: `X는 Y를 ~합니다`. |
| K24 | `~을 목표로 하고 있습니다` | `목표: ~` or `~하려고 합니다`. |

**Before → After**
> 이 스킬은 체계적인 규칙과 효율적인 프리셋을 제공함으로써 글쓰기 품질 향상에 중요한 역할을 합니다.
>
> → AI 초안에서 번역투 30여 가지와 상투어를 찾아 표시하고, 6가지 톤으로 다듬어 줍니다.

### C. Korean translationese — 번역투 · 피동 · 딱딱한 한자어

| ID | AI pattern | Fix |
|----|-----------|-----|
| K03 | `~에 대해(서)`, `~에 대한` repeated | `X에 대해 알아보다` → `X를 알아보다`; `X에 대한 이해` → `X 이해`. |
| K06 | `체계적인`, `혁신적인`, `효율적인`, `포괄적인`, `지속적인`, `효과적인`, `원활한`, `차별화된`, `압도적인`, `체계적으로`, `효율적으로`… | Drop the adjective; use the number or the result. |
| K07 | `다양한` (filler) | List them if they exist; otherwise delete. |
| K11 | `되어지고`, `되어집니다`, `이루어지고 있습니다`, `이루어집니다`, `행해지고 있습니다` | `~되어지다` → `~되다`; `이루어지고 있습니다` → `진행 중입니다`. |
| K12 | `~라고 할 수 있습니다`, `~이라고 볼 수 있습니다`, `~라고 해도 과언이 아닙니다` | Commit: `~입니다`. Or attribute it. |
| K15 | `~을 통해`, `~에 기반하여`, `~함으로써`, `~에 힘입어` | `~을 통해` → `~해서 / ~로`; `~함으로써` → `~하면`. |
| K34 | `이를 통해`, `이를 바탕으로`, `이를 기반으로` | Merge with the previous sentence or use `그래서`. |
| K36 | `~와 관련하여`, `~에 관하여`, `~에 관한` | `~ 문제`, `~가`, `~에 대한` 대신 직접 목적어. |
| K20 | `단순한 X을 넘어 Y로`, `단순히 X가 아니라 Y입니다`, `그 이상의 의미` | Delete the negative half; keep the claim. |
| K22 | `~와 마찬가지로`, `이와 유사하게`, `비슷한 맥락에서` | Delete the connector, or use `또`. |
| K23 | `~할 수밖에 없습니다` | `해야 합니다` + reason, or the action taken. |

**Before → After**
> 이는 단순한 일정 변경을 넘어, 보다 체계적이고 효율적인 검수 프로세스를 구축하기 위한 불가피한 결정이라고 할 수 있습니다.
>
> → 내부 인력 일정이 겹쳐 24일까지 검수본을 넘기기 어렵습니다.

### D. Parallelism, hype & filler

| ID | AI pattern | Fix |
|----|-----------|-----|
| K05 | `~뿐만 아니라 ~하기도 합니다` | Keep the stronger half; `A이고 B입니다`. |
| K10 | `게임 체인저`, `세상을 바꿀`, `미래를 재정의`, `혁명을 일으킬` | State what happens, and when. |
| K14 | `첫째, 둘째, 셋째` prose numbering | Use numbering only for true steps/lists; otherwise paragraphs. |
| K18 | `여러분`, `우리 모두`, `독자 여러분`, `구독자 여러분` | Address the reader directly or not at all. |
| K27 | `매우`, `굉장히`, `지극히`, `대단히`, `놀라울 정도로`, `막대한` | Remove the intensifier; the sentence should stand without it. |
| K29 | `~의 시대가 도래했습니다`, `이제는 ~의 시대입니다` | Say what happened. |
| K32 | `~하시나요?`, `~고 계신가요?`, `~인가요?` as an opener hook | Answer first; drop the question. |
| K33 | `또한`, `아울러`, `더불어` at sentence starts | Delete or use `그리고`. |
| K35 | `다양한 측면에서`, `여러 측면에서`, `폭넓은`, `다채로운` | Name one aspect. |

---

## English pattern bank (21 rules)

### A. AI vocabulary & hype

| ID | Tell | Rewrite |
|----|------|---------|
| E01 | delve, unleash, harness, leverage, utilize, elevate, foster, embark, supercharge, revolutionize, unpack, empower | look at, use, start, help, raise, ship |
| E02 | tapestry, testament, realm, landscape, seamless, robust, pivotal, paramount, intricate, meticulous, myriad, plethora, vibrant, unwavering, nestled, cornerstone, underscore, showcase, resonate, boasts | Cut the word or replace with a concrete noun/adjective. |
| E03 | game-changer, cutting-edge, state-of-the-art, next-level, world-class, transformative, groundbreaking, revolutionary, disruptive, unparalleled, incredible, stunning, must-have | Say what changed and by how much. |
| E12 | the intersection of, the landscape of, the ecosystem of, unlock the potential, unleash the power, reimagine, redefine, at the forefront of, a catalyst for | Name the concrete thing and action. |
| E16 | thrilled/excited to announce, passionate about, journey, drumroll | State what shipped; let it stand. |
| E17 | everything you need to know, the ultimate guide, a complete guide, a deep dive | Title it with the specific thing it covers. |
| E20 | in the realm/world of, when it comes to X, it… | Start with the subject. |
| E21 | it goes without saying, in essence, in a nutshell, for all intents and purposes | Delete. |
| E19 | truly, incredibly, remarkably, exceptionally, profoundly | Cut the intensifier. |

### B. Openers, closers & structure

| ID | Tell | Rewrite |
|----|------|---------|
| E04 | In today's fast-paced world, In an era where, In a world where, the ever-evolving landscape, now more than ever | Delete the scene-setting clause; open with the point. |
| E05 | It's not just X, it's Y; not only… but also; more than just; less about X, more about Y | Drop the negative half; keep the claim. |
| E06 | It's important to note, worth noting that, Notably, That said, Ultimately, At the end of the day, In conclusion | State the fact. |
| E07 | stands as a testament, leaves an indelible mark, pivotal moment, the future is bright, one thing is clear, the possibilities are endless, that's the power of X, this changes everything | End on the fact, not the moral. |
| E08 | Certainly!, Great question!, I'd be happy to, Hope this helps, Let me know if you need anything else, As an AI | Return only the answer. |
| E09 | Let's dive in, let's explore/unpack, grab a coffee, buckle up | Start with the content. |
| E10 | In summary, To wrap up, Key takeaways, TL;DR, Overall, | Delete the recap or replace with the next action. |
| E11 | may potentially, could possibly, it could be argued, arguably, worth mentioning, needless to say | Say it plainly or attribute it. |
| E13 | stock triad: "fast, reliable, and…", "simple, intuitive, and…" | Keep the one adjective that matters. |
| E14 | Tired of X? Struggling with…? Ever wondered…? Looking for a way to…? | Open with the answer or the number. |
| E15 | Whether you're a X or a Y | Pick the reader you are talking to. |
| E18 | Here's the thing, Here's what, The best part?, Spoiler:, plot twist: | Say the thing instead of announcing it. |

**Before → After (English)**
> We're thrilled to announce our new linting CLI — a game-changer that seamlessly leverages a comprehensive rule engine to elevate your writing to the next level. It's not just a spell-checker; it's a paradigm shift.
>
> → I built a linter that scores a draft from 0 to 100. First draft: 100 (HIGH). After three rewrites: 8 (PASS). Install: npx skills add …

---

## Structural checks (`S01`–`S05`)

| ID | Check | What to do |
|----|-------|-----------|
| S01 | Em-dash / en-dash overuse (`—`, `–`, ` -- `) | Keep at most one per piece; use commas, colons, or parentheses. |
| S02 | Decorative emoji (🚀 ✨ ✅ 🔥 🙏 💡 …) | 0–1 emoji per piece; none in email/report. |
| S03 | Bullet-list dump: ≥ 8 bullets, or ≥ 4 bullets and ≥ 50% bullet lines | Convert to prose; keep bullets for steps, specs, or targets. |
| S04 | Bold-label bullets: `- **Speed:** …` ×2 or more | Write a sentence instead. |
| S05 | Emoji-prefixed heading or first line (`### 🚀 …`, `✨ …`) | Drop the emoji prefix. |

**Also fix in prose even though the linter does not score it:**
- Forced triads in English ("A, B, and C" lists of adjectives or abstract nouns); keep two or one.
- "Not X. Y." and one-line dramatic fragment closers ("That's the real win.", "Simple. Powerful. Yours.").
- Numbered filler ("First,… Second,… Third,… Finally,…") in short pieces.
- Paragraphs that all follow the same "claim → example → lesson" rhythm.
- "X is more than Y. It's Z." and "This isn't about X. It's about Y."

---

## How to rewrite (playbook)

1. **Find the point.** Underline one sentence per paragraph that carries information.
   If a paragraph has none, delete it. 
2. **Rewrite the top of each section.** Lead with the fact, number, or ask. AI drafts
   bury the lede under an announcement; humans put it first.
3. **De-nominalize Korean.** Turn `~에 대한 이해`, `~의 제공`, `~을 통한` into verbs:
   `X를 이해`, `X를 제공`, `X로`. Turn double passives (`되어지고`) into active or
   simple passive (`되었습니다`).
4. **Break the uniform shape.** If every bullet is `- **Label:** sentence`, or every
   paragraph is 3 sentences, merge two or split one. Vary sentence length.
5. **Cut by function, not by word count.** Delete announcements, recaps, hedges, intensifiers,
   and motivational closers. Do **not** delete qualifiers, exceptions, or deadlines.
6. **Add only true detail.** If you know a true number or fact from the draft's context,
   use it. If not, do not fabricate — simplify or leave `[ ]`.
7. **Keep the writer's quirks.** Slang, lowercase, in-jokes, a mid-sentence change of mind,
   an odd concrete detail: keep them; they are what makes it human.
8. **Read aloud test.** Would a person say this to the reader? If a sentence sounds like
   a press release or a chatbot, rewrite it or cut it.
9. **Re-lint and fact-diff.** Check the score dropped and every fact stayed.

### Return format

| User asks | Return |
|-----------|--------|
| "Humanize this" / just pastes a draft | Only the rewritten text (no preamble, no score). |
| "Show the edits" | Rewritten text first, then 3–5 bullets on the biggest changes. |
| "Review only" | Line-by-line issues with rule IDs and fixes; leave text unchanged. |
| Editing a file | Rewrite prose only; leave code/tables/frontmatter/link targets intact; report sections touched. |
| A short piece already reads human | Return it unchanged; don't invent edits. |

When you use the linter, mention the before/after score in one line:
`AI-Slop Index: 64/100 HIGH → 0/100 PASS`.

---

## The linter (`scripts/ai_slop_lint.py`)

Zero dependencies — Python 3.8+ standard library only.

```bash
# one file (table output, colored in a terminal)
python3 scripts/ai_slop_lint.py draft.md

# Korean or English forced
python3 scripts/ai_slop_lint.py --lang ko draft.md
python3 scripts/ai_slop_lint.py --lang en linkedin-post.md

# stdin
cat draft.txt | python3 scripts/ai_slop_lint.py -

# JSON for scripts / CI
python3 scripts/ai_slop_lint.py --format json examples/*.md
```

**Output columns:** Line · Rule (`K##`/`E##`/`S##`) · Wt (rule weight) · Match · Fix.
The header shows language, size, dash/emoji/bullet stats, and the **AI-Slop Index**.

| Score | Grade | Meaning |
|-------|-------|---------|
| 0–14 | `PASS` | Reads human. Publish. |
| 15–34 | `MILD` | A few tells; light touch on the top rules. |
| 35–59 | `WARN` | Clearly AI-flavored; rewrite before publishing. |
| 60–100 | `HIGH` | Heavy AI slop; rewrite from the first line. |

**Scoring:** each rule contributes `weight × min(hits, cap)` points, capped at 100.
Repeated hits saturate (a cap), so one overused phrase cannot alone max the score.
Exit code is `0` when every file is below `--threshold` (default 35) and `1` otherwise —
usable as a pre-publish gate or CI step.

**Language detection:** `--lang auto` (default) counts Hangul vs Latin words. Pure
Korean → Korean rules; pure English → English rules; mixed → both. Fenced code and inline
code are blanked before scoring.

**Note:** the linter is a ruler, not a writer. It cannot see irony, genre, or a quoted
phrase; when a hit is intentional (a quote you must keep), leave it and say why.

---

## Copy-paste prompts

```text
Humanize this (keep every fact, number, and name): paste draft here
```

```text
한국어 AI 티 없애줘. 사실·숫자·이름은 그대로 두고 문체만 다듬어. X 게시물 톤으로.
[paste draft]
```

```text
Review this for AI-writing tells only — list the lines and fixes, don't rewrite.
[paste draft]
```

```text
Rewrite this as a business email (preset: business-email). Keep the deadline and
the two proposals; cut all padding. English.
[paste draft]
```

```text
Lint this, rewrite until PASS, and show me the before/after score:
[paste draft]
```

To run the linter yourself during a rewrite:

```bash
python3 scripts/ai_slop_lint.py --lang ko draft.md   # before
# ... rewrite ...
python3 scripts/ai_slop_lint.py --lang ko draft.md   # after → PASS
```

---

## Worked examples

| Preset | Before (AI draft) | After (human) | Score |
|--------|-------------------|---------------|-------|
| `x-hook` | [01-x-post-ko.before.md](examples/01-x-post-ko.before.md) | [01-x-post-ko.after.md](examples/01-x-post-ko.after.md) | 64 HIGH → 0 PASS |
| `blog-newsletter` | [02-blog-newsletter-ko.before.md](examples/02-blog-newsletter-ko.before.md) | [02-blog-newsletter-ko.after.md](examples/02-blog-newsletter-ko.after.md) | 65 HIGH → 0 PASS |
| `business-email` | [03-business-email-ko.before.md](examples/03-business-email-ko.before.md) | [03-business-email-ko.after.md](examples/03-business-email-ko.after.md) | 61 HIGH → 0 PASS |
| `linkedin-ph` (EN) | [04-linkedin-product-en.before.md](examples/04-linkedin-product-en.before.md) | [04-linkedin-product-en.after.md](examples/04-linkedin-product-en.after.md) | 84 HIGH → 0 PASS |
| `instagram-community` | [05-instagram-community-ko.before.md](examples/05-instagram-community-ko.before.md) | [05-instagram-community-ko.after.md](examples/05-instagram-community-ko.after.md) | 66 HIGH → 2 PASS |
| `report-proposal` | [06-report-proposal-ko.before.md](examples/06-report-proposal-ko.before.md) | [06-report-proposal-ko.after.md](examples/06-report-proposal-ko.after.md) | 67 HIGH → 0 PASS |

Rule of thumb: **if the After version loses a fact or adds one, the rewrite failed** —
even if the score is 0.

---

## License

MIT — see [LICENSE](LICENSE). Built by [@pyojeonglim](https://github.com/pyojeonglim).

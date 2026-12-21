[English](README.md) · **한국어**

<h1 align="center">humanize-ai-writing</h1>

<p align="center">
  <strong>AI가 쓴 한국어·영어 초안은 다 똑같은 옷을 입습니다. "결론적으로", "중요한 역할을 합니다", "delve", "tapestry", "game-changer".<br />이 스킬은 그 옷만 벗기고, 사실은 하나도 건드리지 않습니다.</strong><br />
  <sub>Claude Code · Codex · Cursor · OpenClaw용 에이전트 스킬 · 한국어 37 + 영어 21 + 구조 5 = 63개 규칙 · 목적별 톤 프리셋 6종 · AI 티를 0~100점으로 채점하는 무의존성 Python 린터.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/humanize-ai-writing/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/humanize-ai-writing?style=flat&color=171512&label=Stars&logo=github&logoColor=white" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Python-3.8%2B%20%C2%B7%20%ED%91%9C%EC%A4%80%EB%9D%BC%EC%9D%B4%EB%B8%8C%EB%9F%AC%EB%A6%AC%EB%A7%8C-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.8+ 표준 라이브러리만" />
  <img src="https://img.shields.io/badge/%EC%96%B8%EC%96%B4-%ED%95%9C%EA%B5%AD%EC%96%B4%20%C2%B7%20%EC%98%81%EC%96%B4-0E6B63?style=flat" alt="언어: 한국어, 영어" />
  <img src="https://img.shields.io/badge/%EA%B7%9C%EC%B9%99-63%EA%B0%9C%20(KO%2037%20%C2%B7%20EN%2021%20%C2%B7%20S%205)-C4502A?style=flat" alt="규칙 63개" />
  <img src="https://img.shields.io/badge/%ED%94%84%EB%A6%AC%EC%85%8B-6%EC%A2%85-3182F6?style=flat" alt="톤 프리셋 6종" />
  <img src="https://img.shields.io/badge/%ED%98%B8%ED%99%98-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20OpenClaw-6B4EE6?style=flat" alt="호환: Claude Code, Codex, Cursor, OpenClaw" />
  <a href="commits/main"><img src="https://img.shields.io/github/last-commit/pyojeonglim/humanize-ai-writing?label=Last%20Update&style=flat&color=171512" alt="Last Update" /></a>
</p>

기존 "휴머나이저" 스킬은 대부분 영어 전용이고, 금지 단어 목록에서 끝납니다.
**`humanize-ai-writing`은 한국어+영어를 함께 다루는 에이전트용 글쓰기 교정기**입니다. 피동·번역투
(`~에 대해`, `~에 대한 이해가 중요합니다`, `~뿐만 아니라 ~하기도 합니다`), 영어 AI 슬롭(`delve`,
`tapestry`, `landscape`, `not just X, but Y`, em-dash 남발, 3단 병렬), 그리고 사람들이 실제로 올리는
형식(X 훅, 블로그·뉴스레터, 비즈니스 이메일, 보고서·기획안, 인스타·커뮤니티, LinkedIn·Product Hunt)을 압니다.

**핵심 원칙: 내용·사실은 왜곡하지 않고, AI가 붙인 거품·문투만 걷어낸다.** 숫자, 이름, 날짜, 인용, 링크,
코드, 그리고 글쓴이의 결론은 그대로 둡니다. 바뀌는 건 옷뿐입니다.

```bash
npx skills add pyojeonglim/humanize-ai-writing
```

```bash
python3 scripts/ai_slop_lint.py examples/01-x-post-ko.before.md   # 64/100 HIGH
python3 scripts/ai_slop_lint.py examples/01-x-post-ko.after.md    # 0/100 PASS
```

한 줄이면 에이전트에 스킬이 설치됩니다. 터미널 없이도 됩니다 — 아래 프롬프트를 복사하거나
[에이전트별 설치법](#에이전트별-설치)을 보세요.

---

## 3초 만에 써보기

스킬을 설치한 뒤 아무 에이전트에나 붙여넣으세요.

```text
AI 티 없애줘. 사실·숫자·이름은 그대로 두고 문체만 다듬어:
[초안 붙여넣기]
```

영어 초안은:

```text
Humanize this. Keep every fact, number, and name — only strip the AI padding:
[paste your draft here]
```

설치 없이 쓰려면 [`SKILL.md`](SKILL.md) 전체를 복사해 채팅에 붙이고, 그 아래에 초안을 붙이면 됩니다.

---

## Before → After 한눈에

| | Before (AI 초안) | After (사람 글) | 점수 |
|---|---|---|---|
| **한국어 · X 게시물** (`x-hook`) | 🚀 오늘은 여러분께 정말 혁신적인 소식을 전해드리고자 합니다! … 이 스킬은 체계적인 규칙과 효율적인 프리셋을 제공함으로써 글쓰기 품질 향상에 중요한 역할을 합니다. ✅ … ✅ … | AI 티 나는 한국어 글, 이제 린터로 걸러냅니다. GitHub에 humanize-ai-writing 스킬을 공개했어요. … 설치: npx skills add pyojeonglim/humanize-ai-writing | 64 HIGH → **0 PASS** |
| **한국어 · 블로그/뉴스레터** | 안녕하세요, 여러분! 오늘은 … 에 대해 자세히 알아보도록 하겠습니다. 첫째, … 둘째, … 셋째, … 결론적으로, … 큰 도움이 되셨기를 바랍니다. | 지난주 우리 팀은 AI로 보고서 초안 12개를 썼고, 그중 3개가 "AI가 쓴 것 같다"는 말과 함께 돌아왔습니다. 내용이 틀린 건 아니었어요. … | 65 HIGH → **0 PASS** |
| **한국어 · 비즈니스 이메일** | 제목: [긴급] 프로젝트 일정 관련하여 협조 요청드립니다. 먼저 바쁘신 와중에도 … 단순한 일정 변경을 넘어 … 불가피한 결정이라고 할 수 있습니다. … 양해해 주시기 바라며 … | 제목: 1차 검수 일정 변경 요청 (12/24 → 12/29). 1차 검수 일정을 12월 24일에서 12월 29일로 닷새 미루고자 메일드립니다. … 회신은 12월 22일(화)까지 부탁드립니다. | 61 HIGH → **0 PASS** |
| **영어 · LinkedIn/Product Hunt** (`linkedin-ph`) | I'm thrilled to announce the launch of humanize-ai-writing — a game-changer! In today's fast-paced world, AI text has become a tapestry of clichés. Let's dive in! … | I built a linter that catches AI-sounding writing in Korean and English… It scores a draft from 0 to 100. My first draft scored 100 (HIGH); after three rewrites it scored 8 (PASS). | 84 HIGH → **0 PASS** |

전체 6쌍은 [`examples/`](examples/)에 있습니다: 한국어 X 게시물, 블로그/뉴스레터, 비즈니스 이메일,
영어 LinkedIn·Product Hunt 런칭 글, 한국어 인스타·커뮤니티 캡션, 한국어 보고서·기획안.
(한국어 인스타는 66 HIGH → 2 PASS, 한국어 보고서는 67 HIGH → 0 PASS.)

같은 사실을 살리고 문장만 바꾼 예:

| AI 초안 | 사람 글 |
|---|---|
| 많은 관심과 기대 부탁드립니다! 🙏 | *(링크·날짜·사실에서 끝 — 기대를 구하지 않음)* |
| 이는 단순히 도구의 문제가 아니라 신뢰의 문제입니다. | 읽는 사람은 내용보다 문체를 먼저 봅니다. |
| We're excited to announce an intelligent, scalable, and seamless workflow that plays a pivotal role in elevating your productivity. | You can now pause your membership for up to three months. |
| 결론적으로, 체계적인 검수 체계를 구축하는 것이 중요하다고 할 수 있습니다. | 29일까지 검수본을 넘기고, 2차 일정은 그대로 둡니다. |
| It's important to note that the tool is free. Ultimately, the future of writing is bright. | The tool is free and open source. |

---

## 린터 미리보기 — `scripts/ai_slop_lint.py`

외부 패키지 설치는 필요 없습니다. Python 3.8+ 표준 라이브러리만 씁니다. 한국어·영어 텍스트 파일이나
표준입력(stdin)을 받아, 스킬이 가르치는 그 63개 규칙으로 채점합니다.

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
python3 scripts/ai_slop_lint.py draft.md                    # 표(터미널에서는 색상)
python3 scripts/ai_slop_lint.py --lang ko draft.md          # 한국어 규칙 강제
python3 scripts/ai_slop_lint.py --lang en post.md           # 영어 규칙 강제
cat draft.txt | python3 scripts/ai_slop_lint.py -           # 표준입력
python3 scripts/ai_slop_lint.py --format json examples/*.md # JSON 출력
```

| 점수 | 등급 | 의미 |
|---|---|---|
| 0–14 | `PASS` | 사람 글로 읽힌다. 바로 발행. |
| 15–34 | `MILD` | AI 티가 조금 있다. 상위 규칙만 가볍게 손보면 됨. |
| 35–59 | `WARN` | AI 냄새가 뚜렷하다. 발행 전 재작성. |
| 60–100 | `HIGH` | AI 슬롭이 짙다. 첫 줄부터 다시 쓸 것. |

모든 파일이 `--threshold`(기본 35) 미만이면 종료 코드 `0`, 하나라도 넘으면 `1`이라 CI나 발행 전
체크에 그대로 걸 수 있습니다. 예시 6쌍은 **Before 6개 모두 61~84 HIGH, After 6개 모두 0~2 PASS**로
실행 검증했습니다([`examples/sample-lint-output.txt`](examples/sample-lint-output.txt)).

---

## 무엇을 잡아내나

### 한국어 — 번역투 · GPT/클로드 문투 (37개 규칙)

| 묶음 | 예시 (규칙 ID는 `SKILL.md`) |
|---|---|
| 도입·마무리 | `오늘은 ~에 대해 알아보겠습니다` · `결론적으로` · `마무리하며` · `큰 도움이 될 것입니다` · `~해보시는 것은 어떨까요` · `많은 관심과 기대 부탁드립니다` · `보고 싶습니다/기대됩니다` · `지금 바로 확인해보세요` |
| 공허한 상투어 | `중요한 역할을 합니다` · `주목할 필요가 있습니다` · `가능성을 열어줍니다` · `~에 대한 이해가 중요합니다` · `시사점을 제공합니다` · `선택이 아닌 필수` · `살펴봐야 합니다` · `~할 수 있도록 도와줍니다` |
| 번역투·피동 | `~에 대해/대한` 남발 · `체계적인/혁신적인/효율적인` · `되어지고` · `이루어지고 있습니다` · `~라고 할 수 있습니다` · `~을 통해/함으로써` · `이를 통해` · `~와 관련하여` · `단순한 ~을 넘어` · `~뿐만 아니라 ~하기도 합니다` |
| 과장·호명·군더더기 | `여러분` · `매우/굉장히` · `게임 체인저` · `~의 시대가 도래` · `첫째·둘째·셋째` · `또한/아울러` · `다양한 측면에서` · `~의 세계로 초대/여정` · 질문형 훅 |

### 영어 — AI 슬롭 (21개 규칙)

| 묶음 | 예시 |
|---|---|
| 상투 어휘·과장 | `delve`, `unleash`, `harness`, `leverage`, `utilize`, `elevate`, `tapestry`, `testament`, `realm`, `landscape`, `seamless`, `robust`, `pivotal`, `game-changer`, `cutting-edge`, `transformative`, `state-of-the-art` |
| 도입·마무리·구조 | `In today's fast-paced world`, `In a world where…`, `It's not just X, it's Y`, `more than just`, `It's important to note`, `Notably,`, `That said,`, `In conclusion`, `Ultimately,`, `Let's dive in`, `Key takeaways`, `Here's what`, `Here's the thing`, `Whether you're a X or a Y` |
| 챗봇·추상화 | `Great question!`, `I'd be happy to help`, `Hope this helps`, `Let me know if you need anything else!`, `the intersection of`, `the landscape of`, `unlock the potential`, `reimagine`, `redefine`, `a catalyst for`, `stands as a testament`, `the future is bright`, `this changes everything` |

### 구조 — 한국어·영어 공통 (5개 검사)

em-dash / en-dash 남발(`—`, `–`) · 장식용 이모지(`🚀✨✅🔥🙏`) · 불릿 나열(불릿 8개 이상 또는 전체 줄의
50% 이상) · 굵은 라벨 불릿(`- **Label:** …` 2개 이상) · 이모지로 시작하는 제목(`### 🚀 …`).

> 린터는 자가 아니라 펜입니다. 반어법, 장르, 꼭 지켜야 하는 인용문은 알아보지 못합니다. 의도한 적발이면
> 그대로 두고 이유를 밝히세요.

---

## 목적별 톤 프리셋 6종

| # | 프리셋 | 쓰는 곳 | 형태 |
|---|---|---|---|
| 1 | `x-hook` | X / 스레드 게시물·스레드 첫 글 | 1~3줄, 바로 쓸 수 있는 사실 하나, 해시태그 0~1, CTA 금지 |
| 2 | `blog-newsletter` | 블로그, 뉴스레터, 롱폼 | 결론 제목 → 장면/숫자 → 2~4개 진술형 소제목 → 다음 행동 |
| 3 | `business-email` | 이메일, 슬랙·팀즈 DM | 제목=요청+날짜 → 첫 줄에 요청 → 제안 2~3개 번호 → 마감일 |
| 4 | `report-proposal` | 보고서, 기획안, 원페이퍼 | 숫자 들어간 행동 제목 → 현황 → 운영 → 목표 → 요청/일정 |
| 5 | `instagram-community` | 인스타 캡션, 커뮤니티 글 | 친근한 해요체, 2~5줄, 해시태그는 본문 아래 3~6개, 캡션·첫 댓글 분리 |
| 6 | `linkedin-ph` | LinkedIn, Product Hunt, 영어 X | 첫 2줄이 숫자 훅, 60~200단어, 마지막에 링크 |

프리셋별 금지 사항과 Before/After 예시는 [`SKILL.md`](SKILL.md#tone-presets)에 있습니다.

---

## 에이전트별 설치

<details>
<summary><b>아무 에이전트나 — Skills CLI (추천)</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing
# 모든 프로젝트에 전역 설치:
npx skills add pyojeonglim/humanize-ai-writing --global
# 특정 에이전트만:
npx skills add pyojeonglim/humanize-ai-writing --global --agent claude-code   # 또는 codex / cursor
```

CLI가 루트 [`SKILL.md`](SKILL.md)(또는 동일한 사본인 `skills/humanize-ai-writing/SKILL.md`)를 읽어
에이전트의 스킬 폴더에 설치합니다.
</details>

<details>
<summary><b>Claude Code</b></summary>

플러그인 마켓플레이스:

```text
/plugin marketplace add pyojeonglim/humanize-ai-writing
/plugin install humanize-ai-writing@humanize-ai-writing
```

또는 스킬 폴더를 직접 복사:

```bash
git clone https://github.com/pyojeonglim/humanize-ai-writing.git /tmp/haiw
mkdir -p ~/.claude/skills
cp -r /tmp/haiw/skills/humanize-ai-writing ~/.claude/skills/
```

그다음 Claude Code에 `Humanize docs/draft.md and show me the before/after score.`라고 하면 됩니다.
</details>

<details>
<summary><b>Cursor</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing --global --agent cursor
```

또는 `skills/humanize-ai-writing/` 폴더를 `.cursor/skills/`(프로젝트) 또는 `~/.cursor/skills/`(전역)에
복사하세요.
</details>

<details>
<summary><b>Codex</b></summary>

```bash
npx skills add pyojeonglim/humanize-ai-writing --global --agent codex
```

또는 `skills/humanize-ai-writing/` 폴더를 `~/.codex/skills/`(또는 프로젝트의 스킬 폴더)에 복사하세요.
</details>

<details>
<summary><b>OpenClaw</b></summary>

```bash
openclaw skills install git:pyojeonglim/humanize-ai-writing
```

수동 설치:

```bash
mkdir -p ~/.openclaw/skills/humanize-ai-writing
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/humanize-ai-writing/main/skills/humanize-ai-writing/SKILL.md \
  -o ~/.openclaw/skills/humanize-ai-writing/SKILL.md
```

`SKILL.md`가 저장소 루트와 `skills/humanize-ai-writing/` 양쪽에 있어 어느 구조로도 불러옵니다.
게이트웨이를 재시작하거나 새 세션을 연 뒤 `openclaw skills list`로 확인하세요.
</details>

<details>
<summary><b>터미널 없이 — 채팅에 붙여넣기</b></summary>

[`SKILL.md`](SKILL.md)를 열어 전체를 복사하고, 채팅에 붙인 뒤 그 아래에 초안과 함께
`Humanize this:`를 붙이세요. ChatGPT, Claude, Gemini 등 아무 채팅창에서나 됩니다.
</details>

<details>
<summary><b>린터만 따로 쓰기 (에이전트 없이)</b></summary>

```bash
git clone https://github.com/pyojeonglim/humanize-ai-writing.git
cd humanize-ai-writing
python3 scripts/ai_slop_lint.py my-draft.md
```

`pip install`도, 가상환경도 필요 없습니다. 표준 라이브러리만 씁니다.
</details>

---

## SKILL.md 스펙 준수

- **형식:** [Agent Skills](https://agentskills.io) `SKILL.md` — YAML 프런트매터 + 마크다운 본문.
- **프런트매터:** `name: humanize-ai-writing`(소문자·하이픈, 스킬 폴더명과 일치), 무엇을 하는지와
  언제 쓰는지를 담은 키워드 풍부한 `description`, `license: MIT`, `metadata`(`version`, `languages`,
  `presets`, `rules`).
- **두 정규 위치:** 루트 [`SKILL.md`](SKILL.md)(skills CLI·OpenClaw 루트 설치용)와
  [`skills/humanize-ai-writing/SKILL.md`](skills/humanize-ai-writing/SKILL.md)(동일 사본, 테스트로 일치 확인).
- **플러그인 매니페스트:** Claude Code, Cursor, Codex, `.agents` 마켓플레이스용 매니페스트를 포함해
  마켓플레이스 설치도 됩니다.
- **점진적 공개:** 언제 쓰는지 → 절대 바꾸지 않는 것(사실·인용·코드·결론) → 단계별 작업 흐름 →
  규칙 ID가 붙은 패턴 뱅크 → 프리셋 6종 → 린터 사용법 → 반환 형식을 본문에 담았습니다.
- **스스로 검증:** `python3 -m unittest discover -s tests -v`가 규칙 수, 모든 Before/After 쌍
  (HIGH → PASS), CLI 종료 코드, JSON 출력, 사본 일치, 매니페스트를 검사합니다.

---

## 저장소 구조

```text
humanize-ai-writing/
├── SKILL.md                       # Agent Skills 스펙 진입점 (영어 지시문 + 한국어 규칙)
├── skills/humanize-ai-writing/SKILL.md   # 스킬 폴더 탐색용 동일 사본
├── scripts/ai_slop_lint.py        # AI-Slop Index CLI (표준 라이브러리만, 63개 규칙)
├── examples/                      # Before → After 6쌍 + sample-lint-output.txt
├── tests/test_ai_slop_lint.py     # 표준 라이브러리 unittest
├── .claude-plugin/ .cursor-plugin/ .codex-plugin/ .agents/plugins/
├── .github/workflows/validate.yml # CI: 테스트 + 린터 게이트
├── README.md · README.ko.md · LICENSE (MIT)
```

---

## 왜 만들었나

`blader/humanizer` 같은 저장소는 AI 문투를 걷어내는 에이전트 스킬의 수요를 증명했지만, 대부분 영어
어휘 목록에서 멈춥니다. 한국어 AI 초안은 지문이 따로 있습니다. `~에 대해`, `~라고 할 수 있습니다`,
`중요한 역할을 합니다`, `결론적으로`, `첫째·둘째·셋째`, `많은 관심과 기대 부탁드립니다`.
그리고 글은 가는 곳에 맞는 모양이 필요합니다. X 훅은 보고서가 아니고, 인스타 캡션은 LinkedIn 글이 아닙니다.

이 저장소는 인기 휴머나이저 스킬의 원칙(사실 보호, 과장 제거, 챗봇 상투구 삭제, 뻔한 결론 삭제)을
가져오고, 거기에 없던 것을 더했습니다: 한국어 번역투 규칙, 형식별 프리셋 6종, 그리고 변화를 숫자로
보여주는 채점 린터.

## 라이선스

MIT — [LICENSE](LICENSE) 참고. 만든 사람 [@pyojeonglim](https://github.com/pyojeonglim).

#!/usr/bin/env python3
"""
ai_slop_lint.py — AI-Slop Index (0-100) for Korean & English drafts.

Zero dependencies: Python 3.8+ standard library only.

Usage:
    python3 scripts/ai_slop_lint.py examples/01-x-post-ko.before.md
    cat draft.md | python3 scripts/ai_slop_lint.py --lang ko -
    python3 scripts/ai_slop_lint.py --format json examples/*.md
    python3 scripts/ai_slop_lint.py --lang en draft.md

Exit code:
    0  every file scored below the exit threshold (default 35 = WARN)
    1  at least one file scored at or above the exit threshold
    2  usage / file error

Grades:
    PASS  0-14   clean, human-sounding
    MILD  15-34  a few tells; light rewrite
    WARN  35-59  clearly AI-flavored; rewrite before publishing
    HIGH  60-100 heavy AI slop; full rewrite
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Pattern, Sequence, Tuple

VERSION = "1.0.0"
DEFAULT_EXIT_THRESHOLD = 35

GRADES = (
    (14, "PASS"),
    (34, "MILD"),
    (59, "WARN"),
    (100, "HIGH"),
)

HANGUL_RE = re.compile(r"[\uac00-\ud7a3]")
LATIN_WORD_RE = re.compile(r"[A-Za-z]{2,}")
SENTENCE_SPLIT_RE = re.compile(r"[.!?。！？\n]+")
BULLET_RE = re.compile(r"^\s*(?:[-*•▪◦‣·]|\d+[.)]|[①-⑩])\s+")
BOLD_LABEL_RE = re.compile(r"^\s*(?:[-*•▪◦‣·]|\d+[.)])\s+\*\*[^*\n]{1,40}\*\*\s*[:：]")
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U0001F000-\U0001F0FF\u2600-\u27BF\u2B50\u2B55\u2705\u274C\u2728\u2757\u2753\u203C\u2049]"
)
EMOJI_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?[\U0001F300-\U0001FAFF\u2600-\u27BF\u2705\u2728\u2B50]\s*\S"
)
EM_DASH_RE = re.compile(r"—|–|\s--\s")
MARKDOWN_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


# --------------------------------------------------------------------------- #
# Rule model
# --------------------------------------------------------------------------- #
@dataclass
class Rule:
    id: str
    lang: str  # "ko" | "en" | "any"
    category: str
    weight: int
    cap: int
    title: str
    fix: str
    patterns: Sequence[str] = field(default_factory=tuple)
    compiled: List[Pattern[str]] = field(default_factory=list, repr=False)
    counter: Optional[Callable[[str, str], List[Tuple[int, str]]]] = field(
        default=None, repr=False
    )

    def __post_init__(self) -> None:
        self.compiled = [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in self.patterns]


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _strip_code(text: str) -> str:
    """Blank out fenced and inline code so examples/code never score as prose."""
    def blank(m: "re.Match[str]") -> str:
        return "\n" * m.group(0).count("\n")
    out = MARKDOWN_CODE_RE.sub(blank, text)
    return INLINE_CODE_RE.sub("CODE", out)


# --------------------------------------------------------------------------- #
# Korean rules (K) — 번역투 · GPT/클로드 문투
# --------------------------------------------------------------------------- #
KO_RULES: List[Rule] = [
    Rule("K01", "ko", "opener", 8, 2,
         "AI식 도입부 상투어 ('오늘은 ~ 알아보겠습니다')",
         "인사·예고를 지우고 첫 문장에 핵심 사실이나 숫자부터.",
         (r"(오늘은|이번\s*(글|포스팅|편)에서는|지금부터)[^.!?\n]{0,30}"
          r"(알아보겠습니다|살펴보겠습니다|알아볼까요|살펴볼까요|소개해\s*드리겠습니다|이야기해\s*보겠습니다|다뤄\s*보겠습니다|정리해\s*보겠습니다)",
          r"에\s*대해(서)?\s*(자세히\s*)?(알아보겠습니다|살펴보겠습니다|알아볼까요|살펴볼까요|이야기해\s*보겠습니다|다뤄\s*보겠습니다)",
          r"(에\s*대해(서)?|에\s*관해)\s*(자세히\s*)?(말씀|설명|안내)드리고자\s*합니다",
          r"(함께\s*)?(알아보도록\s*하겠습니다|살펴보도록\s*하겠습니다)")),
    Rule("K02", "ko", "closer", 7, 2,
         "결론 상투어 ('결론적으로'·'이상으로 ~ 알아보았습니다')",
         "요약 문단을 통째로 지우거나, 마지막 문장을 다음 행동·질문으로 교체.",
         (r"(결론적으로|요약하자면|정리하자면|마무리하며|이상으로\s*[^.!?\n]{0,25}(알아보았습니다|마치겠습니다|마무리하겠습니다))",
          r"(종합적으로\s*볼\s*때|종합해\s*보면|전반적으로\s*볼\s*때)")),
    Rule("K03", "ko", "translationese", 2, 4,
         "'~에 대해/대한' 남발 (about/of 직역)",
         "'X에 대해 알아보다'→'X를 알아보다', 'X에 대한 이해'→'X 이해'·'X를 이해'로 목적어를 바로 쓴다.",
         (r"에\s*대해(서)?\s", r"에\s*대한\s")),
    Rule("K04", "ko", "cliche", 6, 2,
         "'중요한 역할을 합니다/담당합니다' 공허한 강조",
         "무엇이 어떻게 중요해지는지 구체적 행동·결과로 쓰거나 문장 삭제.",
         (r"(중요한|핵심적인|결정적인|중대한|막대한|핵심적)\s*(역할|기여|몫|비중)(을|를)?\s*"
          r"(합니다|하며|하고\s*있습니다|담당합니다|담당하고\s*있습니다|수행합니다|수행하고\s*있습니다|해\s*왔습니다|해왔습니다)",)),
    Rule("K05", "ko", "parallelism", 4, 2,
         "'~뿐만 아니라 ~하기도 합니다' 억지 병렬",
         "둘 중 중요한 쪽 하나만 남기거나 'A이고 B입니다'로 끊는다.",
         (r"뿐만\s*아니라", r"(뿐만\s*아니라|뿐\s*아니라)[^.\n]{0,30}(하기도\s*합니다|하기도\s*하며|기도\s*합니다)")),
    Rule("K06", "ko", "buzzword", 4, 3,
         "AI 상투 형용사 (혁신적인·체계적인·효율적인 등)",
         "형용사를 빼고 무엇이/얼마나 좋아지는지 팩트로.",
         (r"(체계적인|혁신적인|효율적인|포괄적인|지속적인|효과적인|원활한|차별화된|압도적인|"
          r"전략적인|유기적인|능동적인|적극적인|획기적인|완벽한|강력한|놀라운|막강한|방대한|무궁무진한|"
          r"원스톱|최적화된|진보된|체계적으로|효율적으로|혁신적으로|효과적으로|지속적으로|전략적으로)",)),
    Rule("K07", "ko", "buzzword", 1, 3,
         "'다양한' 남용",
         "'다양한 X'는 목록이 있으면 목록으로, 없으면 삭제.",
         (r"다양한\s",)),
    Rule("K08", "ko", "cliche", 5, 2,
         "'주목할 필요가 있습니다 / 주목받고 있습니다'",
         "왜 중요한지 한 문장으로 바로 말한다.",
         (r"(주목할\s*필요가\s*있습니다|주목할\s*만합니다|주목할\s*만한|주목을?\s*받고\s*있습니다|"
          r"눈길을\s*(끌고|모으고)\s*있습니다)",)),
    Rule("K09", "ko", "buzzword", 5, 2,
         "'가능성을 열어줍니다 / 토대를 마련 / 패러다임 전환 / 재정의'",
         "실제로 달라지는 일을 주어·동사로 직접 쓴다.",
         (r"(가능성을\s*(열어|넓혀|확장|제공)|토대를\s*마련|지평을\s*열|새로운\s*장을\s*열|"
          r"판도를\s*바꾸|패러다임을\s*전환|새로운\s*기준을\s*제시|재정의하(고|는|게|며|다|였)|새롭게\s*정의)",)),
    Rule("K10", "ko", "hype", 5, 2,
         "미래·혁신 과장 ('세상을 바꿀'·'게임 체인저')",
         "무슨 일이 언제 일어나는지 사실만.",
         (r"(게임\s*체인저|게임체인저|(미래|삶|세상)를\s*바꿀|미래를\s*재정의|혁명을\s*일으킬)",)),
    Rule("K11", "ko", "passive", 4, 2,
         "이중 피동·번역투 피동 ('되어지고'·'이루어지고 있습니다')",
         "'~되어지다'→'~되다', '이루어지고 있습니다'→'진행 중입니다·있습니다'.",
         (r"(되어\s*지고|되어\s*집니다|되어\s*진다|되어\s*진\s|이루어지고\s*있(습니다|다)|"
          r"이루어집니다|행해지고\s*있|진행되어\s*지|평가되어\s*지|활용되어\s*지|사용되어\s*지|고려되어\s*지)",)),
    Rule("K12", "ko", "hedge", 4, 2,
         "'~라고 할 수 있습니다' 과잉 완화",
         "확신하면 '~입니다', 아니면 누가 봤는지 밝힌다.",
         (r"(라고\s*할\s*수\s*있습니다|이라고\s*할\s*수\s*있습니다|라고\s*볼\s*수\s*있습니다|"
          r"이라고\s*해도\s*과언이\s*아닙니다|라고\s*해도\s*과언이\s*아닙니다)",)),
    Rule("K13", "ko", "cliche", 5, 2,
         "'~에 대한 이해가 중요합니다 / 이해를 돕습니다'",
         "이해가 왜 필요한지 결과로 쓴다.",
         (r"(에\s*대한\s*이해가\s*(중요|필요)|을\s*이해하는\s*것이\s*중요|이해가\s*중요합니다|"
          r"이해가\s*필요합니다|이해를\s*(돕습니다|높일|위해))",)),
    Rule("K14", "ko", "structure", 3, 3,
         "'첫째·둘째·셋째' 기계적 나열",
         "번호가 꼭 필요할 때만, 아니면 문단으로 이어 쓴다.",
         (r"(^|[.!?\n]\s*)(첫째|둘째|셋째|넷째|다섯째)(로)?[,.]?\s", r"(첫\s*번째로|두\s*번째로|세\s*번째로)")),
    Rule("K15", "ko", "translationese", 2, 3,
         "'~을 통해·~에 기반하여·~함으로써' 경유 표현 남발",
         "'~을 통해'→'~해서·~로', '~함으로써'→'~하면'.",
         (r"(을|를)\s*(통해|통하여|통해서)", r"(에\s*기반하여|을\s*기반으로\s*|에\s*힘입어|함으로써|됨으로써)")),
    Rule("K16", "ko", "cliche", 4, 2,
         "'도움이 됩니다 / 큰 도움이 될 것입니다'",
         "독자가 실제로 뭘 하게 되는지 쓴다.",
         (r"(큰\s*)?도움이\s*(됩니다|될\s*것입니다|될\s*겁니다|될\s*거예요|되실\s*겁니다|될\s*것으로\s*기대|될\s*수\s*있습니다)",
          r"도움을\s*(드립니다|드리겠습니다|주는|줍니다|줄\s*것입니다)")),
    Rule("K17", "ko", "closer", 4, 2,
         "'~해보시는 것은 어떨까요 / ~하시기 바랍니다' 상투 권유",
         "권유를 지우거나 한 동작만 명령형 대신 평서문으로.",
         (r"(어떨까요|어떠실까요|하시기\s*바랍니다|주시기\s*바랍니다|주시길\s*바랍니다|해\s*보시기\s*바랍니다|"
          r"해보시는\s*것을\s*추천드립니다|적극\s*추천드립니다|추천드립니다|권장드립니다)",)),
    Rule("K18", "ko", "voice", 3, 3,
         "'여러분·우리 모두·독자 여러분' 불필요한 호명",
         "독자를 부르지 말고 바로 말한다.",
         (r"(여러분|우리\s*모두|독자\s*여러분|구독자\s*여러분)",)),
    Rule("K19", "ko", "cta", 4, 2,
         "'지금 바로 확인해보세요 / 놓치지 마세요' 상투 CTA",
         "링크·마감일·조건 같은 사실만 남긴다.",
         (r"(지금\s*바로\s*(확인|신청|시작|경험)|놓치지\s*마세요|놓치지\s*마시길|아래(서|에서)\s*확인|"
          r"함께\s*알아보아요|같이\s*알아봐요|바로\s*가보시죠|확인해\s*보세요|신청해\s*보세요|"
          r"클릭\s*한\s*번(으로|이면)\s*끝|더\s*자세한\s*내용은\s*[^.\n]{0,15}확인)",)),
    Rule("K20", "ko", "contrast", 5, 2,
         "'단순히 ~이 아니라 ~입니다 / ~을 넘어 ~로' 대조 과장",
         "부정 절반을 지우고 실제 주장만 남긴다.",
         (r"(단순한\s*[^.\n]{1,20}(이|가)\s*아닙니다|단순히\s*[^.\n]{1,20}(이|가)\s*아니라|"
          r"[^.\n]{1,15}(을|를)\s*넘어\s*[^.\n]{1,20}(로|으로)\s*(나아가|확장|진화)|단순한\s*[^.\n]{2,20}[을를]\s*넘어|"
          r"그\s*이상의\s*의미)",)),
    Rule("K21", "ko", "cliche", 4, 2,
         "'~의 세계로 초대 / 여정을 시작'",
         "어디로 가는지·무엇을 하는지 직접 쓴다.",
         (r"(세계로\s*(초대|떠나|안내)|여정을\s*(시작|함께|떠나|이어)|새로운\s*여정|여정에\s*오르다|탐험을\s*시작)",)),
    Rule("K22", "ko", "transition", 2, 2,
         "'~와 마찬가지로 / 이와 유사하게' 번역투 연결",
         "연결이 필요 없으면 지우고, 필요하면 '또'·'비슷하게'.",
         (r"(와\s*마찬가지로|과\s*마찬가지로|이와\s*유사하게|비슷한\s*맥락에서|같은\s*맥락에서)",)),
    Rule("K23", "ko", "hedge", 2, 1,
         "'~할 수밖에 없습니다' 단정",
         "'해야 합니다·그래서 ~했습니다'로 이유와 행동을 나눈다.",
         (r"수밖에\s*없(습니다|는|습니다만)",)),
    Rule("K24", "ko", "cliche", 2, 1,
         "'~을 목표로 하고 있습니다'",
         "'목표: ~' 또는 '~하려고 합니다'로 짧게.",
         (r"(을|를)\s*목표로\s*(하고\s*있습니다|합니다|하며|두고\s*있습니다)",)),
    Rule("K25", "ko", "cliche", 4, 2,
         "'시사점을 제공/시사하는 바가 큽니다 / 중요성을 강조'",
         "그래서 다음에 무엇을 할지 한 줄로.",
         (r"(시사하는\s*바가\s*큽니다|시사하는\s*점이\s*있습니다|시사점을\s*(제공|던지|시사)|"
          r"중요성을\s*(강조|시사|역설|강하게)|을\s*뒷받침합니다|뒷받침하고\s*있습니다)",)),
    Rule("K26", "ko", "closer", 4, 3,
         "'보고 싶다/기대된다' 상투적 마무리·기대 호소",
         "기대를 말하지 말고, 콘텐츠라면 사실·일정·링크로 끝낸다.",
         (r"많은\s*관심(과\s*기대)?\s*(부탁드립니다|를\s*바랍니다|부탁드려요)",
          r"많은\s*기대\s*(부탁드립니다|바랍니다|바라요|랍니다)",
          r"기대해\s*(주세요|주시기\s*바랍니다|주시길)",
          r"기대되(ㄴ다|요|겠습니다|고\s*있습니다)",
          r"보고\s*싶(습니다|어요|네요|다|다는\s*생각)",
          r"(정말|무척|너무)\s*기대(됩니다|되네요|돼요)")),
    Rule("K27", "ko", "intensifier", 2, 3,
         "강조 부사 과잉 (매우·굉장히·놀라울 정도로)",
         "부사를 빼도 문장이 서야 한다.",
         (r"(매우|굉장히|지극히|대단히|놀라울\s*정도로|극도로|엄청난\s*(속도|효과|성과)|막대한)",)),
    Rule("K28", "ko", "cliche", 4, 1,
         "'선택이 아닌 필수'",
         "필수인 이유와 조건을 쓴다.",
         (r"(선택이\s*아닌\s*필수|필수\s*요소로\s*자리|필수적입니다|꼭\s*필요한\s*요소)",)),
    Rule("K29", "ko", "hype", 4, 1,
         "'~의 시대가 도래/열렸습니다'",
         "무슨 일이 생겼는지 사실로.",
         (r"(시대가\s*(도래|열렸|열리)|의\s*시대가\s*왔습니다|이제는\s*[^.\n]{1,12}의\s*시대입니다)",)),
    Rule("K30", "ko", "cliche", 4, 2,
         "'살펴봐야 합니다·짚어봐야 합니다·유념해야 합니다' 지시체",
         "지시를 지우고 독자가 할 일을 바로 쓴다.",
         (r"(살펴봐야\s*(합니다|될\s*것입니다|겠습니다)|짚어봐야\s*합니다|짚고\s*넘어가야|"
          r"고려해야\s*합니다|유념해야\s*합니다|명심해야\s*합니다|간과해서는\s*안\s*됩니다)",)),
    Rule("K31", "ko", "cliche", 4, 2,
         "'~할 수 있도록 도와줍니다 / 가능하게 합니다'",
         "주어가 직접 하게 쓴다: 'X는 Y를 ~합니다'.",
         (r"(할\s*수\s*있도록\s*(도와|돕|지원|가능하게)|을\s*가능하게\s*(합니다|만듭니다|해줍니다)|"
          r"에\s*도움을\s*(줍니다|주는|드립니다))",)),
    Rule("K32", "ko", "hook", 2, 2,
         "질문형 훅 ('~하시나요? · ~인가요?')",
         "질문 대신 답을 첫 문장에 쓴다.",
         (r"[^\n.!?]{2,30}(하시나요|고\s*계신가요|하셨나요|있으신가요|겪고\s*계신가요)\?",)),
    Rule("K33", "ko", "transition", 1, 4,
         "'또한·아울러·더불어' 접속사 기계 나열",
         "접속사를 지우고 문장을 붙이거나 '그리고'로 바꾼다.",
         (r"(^|[.!?\n]\s*)(또한|아울러|더불어|이와\s*더불어)[,]?\s",)),
    Rule("K34", "ko", "translationese", 2, 2,
         "'이를 통해·이를 바탕으로'",
         "앞 문장과 이어 쓰거나 '그래서'로.",
         (r"(이를\s*통해|이를\s*바탕으로|이를\s*기반으로|이러한\s*점에서)",)),
    Rule("K35", "ko", "buzzword", 3, 1,
         "'다양한 측면에서·폭넓은·다채로운'",
         "측면이 무엇인지 하나만 대라.",
         (r"(다양한\s*(측면|방식|분야)에서|여러\s*측면에서|폭넓은\s*[^.\n]{0,8}을\s*제공|다채로운)",)),
    Rule("K36", "ko", "translationese", 2, 2,
         "'~와 관련하여·~에 관하여' 딱딱한 관형격",
         "'~에 대한' 대신 '~ 문제·~ 얘기·~가'로.",
         (r"(와\s*관련하여|과\s*관련하여|에\s*관련하여|에\s*관하여|에\s*관한\s)",)),
    Rule("K37", "ko", "cliche", 4, 2,
         "'새로운 인사이트를 전달드리겠습니다' 채널 홍보 상투구",
         "다음 글 예고를 지우거나 실제 다음 글 제목으로.",
         (r"(인사이트를\s*(전달|공유|제공)드리겠습니다|유익한\s*(정보|내용)를\s*(전달|제공)드리겠습니다|"
          r"앞으로도\s*[^.\n]{0,15}지속적으로\s*(전달|공유|소개))",)),
]


# --------------------------------------------------------------------------- #
# English rules (E) — AI slop tells
# --------------------------------------------------------------------------- #
EN_RULES: List[Rule] = [
    Rule("E01", "en", "stock-verb", 3, 4,
         "AI stock verbs (delve, unleash, harness, leverage, utilize, elevate...)",
         "Use the plain verb: 'look at', 'use', 'start', 'help', 'raise'.",
         (r"\b(delve[sd]?|delving|unleash(?:es|ed|ing)?|harness(?:es|ed|ing)?|leverage[sd]?|"
          r"utilize[sd]?|elevate[sd]?|foster(?:s|ed|ing)?|embark(?:s|ed|ing)?|supercharge\w*|"
          r"revolutioniz\w*|unpack(?:s|ed|ing)?|empower(?:s|ed|ing)?)\b",)),
    Rule("E02", "en", "stock-noun", 3, 4,
         "AI stock nouns/adjectives (tapestry, testament, realm, seamless, robust, pivotal...)",
         "Replace with a concrete noun or drop the adjective.",
         (r"\b(tapestry|testament|beacon|realm|plethora|myriad|intricate|intricacies|meticulous\w*|"
          r"pivotal|paramount|seamless\w*|robust|vibrant|unwavering|nestled|cornerstone|"
          r"underscore[sd]?|showcase[sd]?|resonate[sd]?|boasts?|landscape)\b",)),
    Rule("E03", "en", "hype", 4, 3,
         "Hype adjectives (game-changer, cutting-edge, transformative, stunning...)",
         "Say what changed and by how much.",
         (r"\b(game[- ]chang(?:er|ing)|cutting[- ]edge|state[- ]of[- ]the[- ]art|next[- ]level|"
          r"world[- ]class|best[- ]in[- ]class|transformative|groundbreaking|revolutionary|"
          r"disruptive|unparalleled|incredible|stunning|must[- ]have)\b",)),
    Rule("E04", "en", "opener", 6, 1,
         "Era/world opener ('In today's fast-paced world', 'In a world where...')",
         "Delete the scene-setting clause and open with the point.",
         (r"\b(in today'?s (fast[- ]paced|ever[- ]changing|digital|modern|competitive|dynamic|rapidly evolving)[^.,;\n]{0,30}(world|era|landscape|age)?|"
          r"in an era (where|of)|in a world where|in the ever[- ]evolving|as we navigate|now more than ever)\b",)),
    Rule("E05", "en", "contrast", 6, 2,
         "'Not just X, but Y' / 'more than just' / 'less about X, more about Y'",
         "Drop the negative half; keep the claim.",
         (r"\b(not (just|only|merely|simply) [^.,;\n]{1,40}(,? but |—|- |it'?s |it is )|"
          r"more than just|less about [^.,;\n]{1,30}more about|"
          r"isn'?t (just|about) [^.,;\n]{1,30}(it'?s|it is)|"
          r"not (just|merely) a [^.,;\n]{1,30}, it'?s)\b",)),
    Rule("E06", "en", "closer", 4, 3,
         "'It's important to note' / 'Notably,' / 'That said,' / 'Ultimately,'",
         "Cut the throat-clearing and state the fact.",
         (r"\b(it'?s (important|worth|crucial|essential) to (note|remember|understand)|"
          r"it is (important|worth) (to note|noting)|worth noting that|notably,|that said,|"
          r"with that in mind|ultimately,|at the end of the day|in conclusion|to sum up|all in all)\b",)),
    Rule("E07", "en", "closer", 5, 2,
         "Grand finale / inflated significance ('stands as a testament', 'the future is bright')",
         "End on the fact, not the moral.",
         (r"\b((stands|serves) as a testament|leaves? an indelible mark|pivotal moment|"
          r"shaping the future|the future (of [^.,\n]{1,20})?is bright|one thing is clear|"
          r"the possibilities are endless|a new chapter|changed (everything|the game)|"
          r"that'?s the (real )?(win|power|magic)|this changes everything|and that'?s what matters)\b",)),
    Rule("E08", "en", "chatbot", 6, 2,
         "Chatbot wrapper ('Great question!', 'I'd be happy to help', 'Hope this helps')",
         "Return only the answer.",
         (r"\b(certainly[!,]|sure[,!]\s+here|great question|i'?d be happy to|happy to help|"
          r"hope this helps|let me know if you (need|have|want)|feel free to (ask|reach out)|"
          r"as an ai|i hope this (message|email|helps)|thanks for reaching out)\b",)),
    Rule("E09", "en", "opener", 5, 1,
         "'Let's dive in / explore / unpack'",
         "Start with the content.",
         (r"\b(let'?s (dive|delve|explore|unpack|take a look|look at|break (it|this) down)|"
          r"grab a (coffee|seat)|take a deep breath|buckle up)\b",)),
    Rule("E10", "en", "closer", 3, 2,
         "Formulaic summary block ('In summary', 'Key takeaways', 'Overall,')",
         "Delete the recap or replace with the next action.",
         (r"\b(to wrap up|to conclude|in summary|overall,|in short,|the bottom line|"
          r"key takeaways?|tl;?dr)\b",)),
    Rule("E11", "en", "hedge", 3, 2,
         "Hedge pile-up ('may potentially', 'arguably', 'worth mentioning')",
         "Say it plainly or attribute it.",
         (r"\b(may potentially|could possibly|might potentially|it could be argued|arguably|"
          r"to some extent|worth mentioning|needless to say)\b",)),
    Rule("E12", "en", "abstraction", 4, 3,
         "Inflated abstraction ('the intersection of', 'the landscape of', 'unlock the potential', 'reimagine')",
         "Name the concrete thing and action.",
         (r"\b(the intersection of|the (rich |vibrant )?(tapestry|fabric|landscape) of|"
          r"the ecosystem of|unlock (the|your) (full )?potential|unleash the power|"
          r"reimagine|redefine (the|what)|at the forefront of|the cornerstone of|"
          r"the backbone of|a catalyst for|the driving force behind)\b",)),
    Rule("E13", "en", "parallelism", 3, 1,
         "Stock three-adjective stack ('fast, reliable, and...')",
         "Keep the one adjective that matters.",
         (r"\b(fast, reliable, and|simple, intuitive, and|clean, modern, and|"
          r"powerful, flexible, and|secure, scalable, and|sleek, modern, and)\b",)),
    Rule("E14", "en", "hook", 4, 2,
         "Question hook ('Tired of X?', 'Struggling with...?', 'Ever wondered...?')",
         "Open with the answer or the number.",
         (r"\b(Tired of|Struggling with|Looking for (a|the) way to|Ever wondered|"
          r"Want to know (how|why)|Are you (tired|ready|struggling))\b",)),
    Rule("E15", "en", "parallelism", 4, 1,
         "'Whether you're a X or a Y'",
         "Pick the reader you are actually talking to.",
         (r"\bwhether you'?re (a |an )?[^.,;\n]{1,30} or (a |an )?[^.,;\n]{1,30}\b",)),
    Rule("E16", "en", "hype", 4, 2,
         "'thrilled to announce / excited to share / passionate about / journey'",
         "State what shipped, then let it stand.",
         (r"\b(journey|passionate about|thrilled to (announce|share|unveil|introduce)|"
          r"excited to (announce|share|unveil|introduce)|delighted to|proud to (announce|share)|"
          r"we'?re (thrilled|excited|proud)|drumroll)\b",)),
    Rule("E17", "en", "cliche", 3, 2,
         "'Everything you need to know / The ultimate guide / a deep dive'",
         "Title it with the specific thing it covers.",
         (r"\b(everything you need to know|the ultimate guide|a complete guide|"
          r"the definitive guide|unlocking the|the secret to|a deep dive|"
          r"the art of [a-z]+)\b",)),
    Rule("E18", "en", "structure", 4, 2,
         "Fake signposting ('Here's the thing', 'The best part?', 'Spoiler:')",
         "Say the thing instead of announcing it.",
         (r"\b(here'?s (the thing|what|why|how)|the best part\??|the kicker|"
          r"spoiler( alert)?:|plot twist:|and here'?s)\b",)),
    Rule("E19", "en", "intensifier", 2, 3,
         "Empty intensifiers (truly, incredibly, remarkably, profoundly)",
         "Cut the intensifier; keep the verb.",
         (r"\b(truly|incredibly|remarkably|exceptionally|profoundly)\b",)),
    Rule("E20", "en", "abstraction", 3, 1,
         "'In the realm/world of', 'When it comes to X, it...'",
         "Start with the subject.",
         (r"\b(in the (realm|world|landscape) of|when it comes to [^.,;\n]{1,30}, (it|there))\b",)),
    Rule("E21", "en", "cliche", 3, 2,
         "Filler idioms ('It goes without saying', 'In essence', 'In a nutshell')",
         "Delete the filler phrase.",
         (r"\b(it goes without saying|in essence|in a nutshell|for all intents and purposes|"
          r"at the end of the day|when all is said and done)\b",)),
]


# --------------------------------------------------------------------------- #
# Structural rules (S) — shared across languages
# --------------------------------------------------------------------------- #
def _count_em_dash(text: str, lang: str) -> List[Tuple[int, str]]:
    return [(_line_of(text, m.start()), m.group(0).strip()) for m in EM_DASH_RE.finditer(text)]


def _count_emoji(text: str, lang: str) -> List[Tuple[int, str]]:
    return [(_line_of(text, m.start()), m.group(0)) for m in EMOJI_RE.finditer(text)]


def _count_bullets(text: str, lang: str) -> List[Tuple[int, str]]:
    lines = text.splitlines()
    bullet_idx = [(i + 1, ln.strip()) for i, ln in enumerate(lines) if BULLET_RE.match(ln)]
    nonempty = [ln for ln in lines if ln.strip()]
    if not nonempty:
        return []
    ratio = len(bullet_idx) / len(nonempty)
    # Only flag when the piece is mostly bullets, or a long bullet dump.
    if len(bullet_idx) >= 8 or (len(bullet_idx) >= 4 and ratio >= 0.5):
        return bullet_idx[:4]
    return []


def _count_bold_labels(text: str, lang: str) -> List[Tuple[int, str]]:
    return [(_line_of(text, m.start()), m.group(0).strip()[:40])
            for m in BOLD_LABEL_RE.finditer(text)]


def _count_emoji_heading(text: str, lang: str) -> List[Tuple[int, str]]:
    return [(_line_of(text, m.start()), m.group(0).strip()[:40])
            for m in EMOJI_HEADING_RE.finditer(text)]


STRUCTURAL_RULES: List[Rule] = [
    Rule("S01", "any", "punctuation", 3, 4,
         "Em-dash / en-dash overuse",
         "Replace dashes with commas, colons or parentheses; keep at most one per piece.",
         counter=_count_em_dash),
    Rule("S02", "any", "emoji", 2, 5,
         "Decorative emoji (🚀✨✅🔥🙏 ...)",
         "Keep at most one emoji, or none; let words carry the tone.",
         counter=_count_emoji),
    Rule("S03", "any", "structure", 8, 1,
         "Bullet-list dump (more than half the piece is bullets)",
         "Turn bullets into prose paragraphs; keep lists for steps or specs only.",
         counter=_count_bullets),
    Rule("S04", "any", "structure", 4, 1,
         "Bold-label bullets ('- **Speed:** ...' x2+)",
         "Write a sentence instead of a label colon line.",
         counter=_count_bold_labels),
    Rule("S05", "any", "structure", 3, 1,
         "Emoji-prefixed heading or line ('### 🚀 ...' or '✨ ...')",
         "Drop the emoji prefix from headings.",
         counter=_count_emoji_heading),
]


ALL_RULES: List[Rule] = KO_RULES + EN_RULES + STRUCTURAL_RULES


# --------------------------------------------------------------------------- #
# Analysis
# --------------------------------------------------------------------------- #
def detect_lang(text: str) -> str:
    hangul = len(HANGUL_RE.findall(text))
    latin_words = len(LATIN_WORD_RE.findall(text))
    if hangul == 0:
        return "en"
    ko_score = hangul
    en_score = latin_words * 4
    if hangul >= 10 and en_score >= ko_score:
        return "mixed"
    return "ko"


def grade_for(score: int) -> str:
    for upper, name in GRADES:
        if score <= upper:
            return name
    return "HIGH"


def analyze(text: str, lang_opt: str = "auto") -> dict:
    raw = text
    text = _strip_code(text)
    detected = detect_lang(text)
    lang = detected if lang_opt == "auto" else lang_opt
    if lang == "mixed":
        langs = {"ko", "en"}
    else:
        langs = {lang}

    lines = text.splitlines()
    nonempty = [ln for ln in lines if ln.strip()]
    sentences = [s for s in SENTENCE_SPLIT_RE.split(text) if s.strip()]
    bullet_lines = sum(1 for ln in nonempty if BULLET_RE.match(ln))
    stats = {
        "chars": len(re.sub(r"\s+", "", raw)),
        "lines": len(lines),
        "sentences": len(sentences),
        "words": len(text.split()),
        "em_dashes": len(EM_DASH_RE.findall(text)),
        "emoji": len(EMOJI_RE.findall(text)),
        "bullet_ratio": round(bullet_lines / len(nonempty), 2) if nonempty else 0.0,
    }

    hits: List[dict] = []
    per_rule: Dict[str, dict] = {}

    def add(rule: Rule, line_no: int, match_text: str) -> None:
        entry = per_rule.setdefault(
            rule.id,
            {"rule": rule.id, "title": rule.title, "fix": rule.fix,
             "weight": rule.weight, "cap": rule.cap, "count": 0, "points": 0},
        )
        entry["count"] += 1
        hits.append({
            "line": line_no, "rule": rule.id, "lang": rule.lang,
            "category": rule.category, "title": rule.title,
            "match": _clean_match(match_text), "fix": rule.fix,
            "weight": rule.weight,
        })

    for rule in ALL_RULES:
        if rule.lang != "any" and rule.lang not in langs:
            continue
        if rule.counter is not None:
            for line_no, mtxt in rule.counter(text, lang):
                add(rule, line_no, mtxt)
            continue
        seen: set = set()
        for rx in rule.compiled:
            for m in rx.finditer(text):
                span = (m.start(), m.end())
                if span in seen:
                    continue
                seen.add(span)
                add(rule, _line_of(text, m.start()), m.group(0))

    total = 0
    for entry in per_rule.values():
        entry["points"] = min(entry["weight"] * entry["count"], entry["weight"] * entry["cap"])
        total += entry["points"]
    score = min(100, total)
    grade = grade_for(score)

    hits.sort(key=lambda h: (h["line"], h["rule"]))
    rules_sorted = sorted(per_rule.values(), key=lambda r: (-r["points"], r["rule"]))

    return {
        "file": None,
        "lang_requested": lang_opt,
        "lang": lang,
        "detected": detected,
        "score": score,
        "grade": grade,
        "stats": stats,
        "rules": rules_sorted,
        "hits": hits,
    }


def _clean_match(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s


# --------------------------------------------------------------------------- #
# Terminal rendering
# --------------------------------------------------------------------------- #
def _cell_width(s: str) -> int:
    w = 0
    for ch in s:
        if unicodedata.combining(ch):
            continue
        w += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return w


def _pad(s: str, width: int) -> str:
    return s + " " * max(0, width - _cell_width(s))


def _trunc(s: str, width: int) -> str:
    if _cell_width(s) <= width:
        return s
    out = ""
    w = 0
    for ch in s:
        cw = 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
        if w + cw > width - 1:
            break
        out += ch
        w += cw
    return out + "…"


def _bar(score: int, width: int = 20) -> str:
    filled = int(round(score / 100 * width))
    return "█" * filled + "░" * (width - filled)


def render_table(results: List[dict], use_color: bool = True) -> str:
    def c(code: str, s: str) -> str:
        return f"\033[{code}m{s}\033[0m" if use_color else s

    colors = {"PASS": "32", "MILD": "33", "WARN": "38;5;208", "HIGH": "31"}
    out: List[str] = []
    out.append(c("1", f"ai_slop_lint v{VERSION}") + f" · {len(results)} file(s)")
    out.append("")
    max_match_w = 46
    for res in results:
        label = res["file"] or "<stdin>"
        out.append(c("1", "━" * 76))
        out.append(" " + c("1", label))
        st = res["stats"]
        out.append(
            f"  lang {res['lang']:<5} · {st['chars']} chars · {st['sentences']} sentences · "
            f"{st['em_dashes']} dash(es) · {st['emoji']} emoji · {int(st['bullet_ratio'] * 100)}% bullets"
        )
        gcol = colors[res["grade"]]
        out.append(
            f"  AI-Slop Index: {c(gcol, str(res['score']) + '/100')}  "
            f"{c(gcol, '[' + res['grade'] + ']')}  {c(gcol, _bar(res['score']))}"
        )
        if not res["hits"]:
            out.append("  no AI-writing patterns found — looks human.")
            out.append("")
            continue
        out.append("")
        w_line, w_rule, w_pts = 5, 5, 4
        out.append("  " + c("2", _pad("Line", w_line) + "  " + _pad("Rule", w_rule) + "  "
                            + _pad("Wt", w_pts) + "  " + _pad("Match", max_match_w) + "  Fix"))
        out.append("  " + c("2", "-" * (w_line + 2 + w_rule + 2 + w_pts + 2 + max_match_w + 2 + 30)))
        shown_per_rule: Dict[str, int] = {}
        hidden = 0
        for h in res["hits"]:
            cnt = shown_per_rule.get(h["rule"], 0)
            if cnt >= 3:
                hidden += 1
                continue
            shown_per_rule[h["rule"]] = cnt + 1
            match = f"\"{_clean_match(h['match'])}\""
            out.append(
                "  " + _pad(str(h["line"]), w_line) + "  "
                + _pad(c("36", h["rule"]), w_rule) + "  "
                + _pad(f"+{h['weight']}", w_pts) + "  "
                + _pad(_trunc(match, max_match_w), max_match_w) + "  "
                + _trunc(h["fix"], 52)
            )
        if hidden:
            out.append(f"  … +{hidden} more hit(s) (use --format json for all)")
        out.append("")
        top = res["rules"][:6]
        summary = ", ".join(f"{r['rule']} +{r['points']} ({r['count']}x)" for r in top)
        out.append(f"  Rule totals: {summary}")
        if res["grade"] in ("WARN", "HIGH"):
            out.append("  → " + c("33", "Rewrite before publishing. Run the SKILL.md rewrite pass, then re-lint."))
        elif res["grade"] == "MILD":
            out.append("  → Light touch: fix the top rules above.")
        else:
            out.append("  → " + c("32", "PASS: reads human."))
        out.append("")
    return "\n".join(out)


def build_json(results: List[dict]) -> dict:
    scores = [r["score"] for r in results]
    return {
        "tool": "ai_slop_lint",
        "version": VERSION,
        "results": results,
        "summary": {
            "files": len(results),
            "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
            "above_exit_threshold": sum(1 for s in scores if s >= DEFAULT_EXIT_THRESHOLD),
        },
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        prog="ai_slop_lint.py",
        description="Score Korean/English text for AI-writing tells (AI-Slop Index 0-100).",
    )
    ap.add_argument("files", nargs="*", help="Text/Markdown files, or '-' for stdin.")
    ap.add_argument("--lang", choices=["auto", "ko", "en"], default="auto",
                    help="Language of the text (default: auto-detect).")
    ap.add_argument("--format", choices=["table", "json"], default="table",
                    help="Output format (default: table).")
    ap.add_argument("--threshold", type=int, default=DEFAULT_EXIT_THRESHOLD,
                    help=f"Exit with code 1 when any file scores >= N (default: {DEFAULT_EXIT_THRESHOLD}).")
    ap.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = ap.parse_args(argv)

    paths = args.files or ["-"]
    results: List[dict] = []
    for p in paths:
        try:
            if p == "-":
                text = sys.stdin.read()
                name = None
            else:
                text = Path(p).read_text(encoding="utf-8")
                name = p
        except OSError as exc:
            print(f"ai_slop_lint: cannot read {p}: {exc}", file=sys.stderr)
            return 2
        res = analyze(text, args.lang)
        res["file"] = name
        results.append(res)

    if args.format == "json":
        print(json.dumps(build_json(results), ensure_ascii=False, indent=2))
    else:
        use_color = sys.stdout.isatty() and not args.no_color
        print(render_table(results, use_color=use_color))

    worst = max((r["score"] for r in results), default=0)
    return 1 if worst >= args.threshold else 0


if __name__ == "__main__":
    sys.exit(main())

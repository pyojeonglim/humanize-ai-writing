# Examples — Before (AI draft) → After (human rewrite)

Every pair keeps the same facts, numbers, and links. Only the costume changes.
Scores below are from `python3 scripts/ai_slop_lint.py examples/*.md` on v1.0.0.

| # | Preset | Language | Before | After | What changed |
|---|--------|----------|--------|-------|--------------|
| 01 | `x-hook` | KO | 64 HIGH | 0 PASS | Dropped the 🚀 opener + checklist dump; led with the launch fact and the install line. |
| 02 | `blog-newsletter` | KO | 65 HIGH | 0 PASS | Removed "오늘은 ~ 알아보겠습니다", "첫째·둘째·셋째", "결론적으로", "큰 도움이 되셨기를"; kept the 12 drafts → 3 rejected → 100 → 8 facts. |
| 03 | `business-email` | KO | 61 HIGH | 0 PASS | Subject now says the ask + dates; first line is the request; three padding paragraphs cut; kept 12/24 → 12/29 and the 12/22 reply deadline. |
| 04 | `linkedin-product-en` | EN | 84 HIGH | 0 PASS | "thrilled to announce", "game-changer", "tapestry", "In today's fast-paced world", "Let's dive in", em-dashes: all gone; kept the 100 → 8 score story and install line. |
| 05 | `instagram-community` | KO | 66 HIGH | 2 PASS | Friendly 해요체 caption with opening hours, wait time, and one tip; one emoji kept; no "여러분" or "지금 바로 확인해보세요". |
| 06 | `report-proposal` | KO | 67 HIGH | 0 PASS | Action title with dates + budget; "첫째·둘째·셋째" prose and "시사점" removed; 120/31(26%)/80%/15%/1,200만 원 facts intact. |

Reproduce:

```bash
python3 scripts/ai_slop_lint.py --no-color examples/*.md
```

The full terminal output is saved in [`sample-lint-output.txt`](sample-lint-output.txt).

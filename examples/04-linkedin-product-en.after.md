I built a linter that catches AI-sounding writing in Korean and English, and I'm sharing it as a free, open-source skill for Claude Code, Codex, and Cursor.

It scores a draft from 0 to 100. My first draft of a team report scored 100 (HIGH); after three rewrites it scored 8 (PASS).

What it ships with:
- 30+ Korean translationese patterns (stiff passive chains, formulaic closers)
- 22 English AI-slop patterns (stock verbs, inflated nouns, em-dash stacks)
- 6 tone presets: X post, blog/newsletter, business email, report, Instagram, LinkedIn

Install: npx skills add pyojeonglim/humanize-ai-writing
Repo: https://github.com/pyojeonglim/humanize-ai-writing

No account, no API key, Python 3.8+ only.

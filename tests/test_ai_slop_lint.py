#!/usr/bin/env python3
"""Standard-library test suite for humanize-ai-writing.

Run:  python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import glob
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "ai_slop_lint.py"
EXAMPLES = ROOT / "examples"

spec = importlib.util.spec_from_file_location("ai_slop_lint", SCRIPT)
lint = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)  # type: ignore[union-attr]


def example_pairs():
    befores = sorted(EXAMPLES.glob("*.before.md"))
    pairs = []
    for b in befores:
        after = b.with_name(b.name.replace(".before.md", ".after.md"))
        pairs.append((b, after))
    return pairs


class TestRules(unittest.TestCase):
    def test_rule_counts_and_unique_ids(self):
        ids = [r.id for r in lint.ALL_RULES]
        self.assertEqual(len(ids), len(set(ids)), "rule IDs must be unique")
        self.assertEqual(len(lint.KO_RULES), 37)
        self.assertEqual(len(lint.EN_RULES), 21)
        self.assertEqual(len(lint.STRUCTURAL_RULES), 5)
        self.assertEqual(len(lint.ALL_RULES), 63)
        self.assertGreaterEqual(len(lint.KO_RULES), 30, "30+ Korean patterns required")

    def test_every_rule_has_weight_and_fix(self):
        for r in lint.ALL_RULES:
            self.assertGreater(r.weight, 0, r.id)
            self.assertTrue(r.fix.strip(), r.id)
            if r.counter is None:
                self.assertTrue(r.compiled, r.id)


class TestLanguageDetection(unittest.TestCase):
    def test_korean(self):
        self.assertEqual(lint.detect_lang("오늘은 날씨가 좋습니다. 산책을 갑니다."), "ko")

    def test_english(self):
        self.assertEqual(lint.detect_lang("This is a plain English sentence about writing."), "en")

    def test_empty_is_english(self):
        self.assertEqual(lint.detect_lang(""), "en")


class TestExamples(unittest.TestCase):
    def test_six_pairs_exist(self):
        pairs = example_pairs()
        self.assertEqual(len(pairs), 6)
        for before, after in pairs:
            self.assertTrue(before.exists(), before)
            self.assertTrue(after.exists(), after)

    def test_before_scores_high_and_after_passes(self):
        for before, after in example_pairs():
            with self.subTest(before=before.name):
                b = lint.analyze(before.read_text(encoding="utf-8"))
                a = lint.analyze(after.read_text(encoding="utf-8"))
                self.assertEqual(b["grade"], "HIGH", f"{before.name}: {b['score']}")
                self.assertGreaterEqual(b["score"], 60)
                self.assertEqual(a["grade"], "PASS", f"{after.name}: {a['score']}")
                self.assertLessEqual(a["score"], 14)
                self.assertGreater(b["score"] - a["score"], 40)

    def test_after_language_matches_file(self):
        for before, after in example_pairs():
            b = lint.analyze(before.read_text(encoding="utf-8"))
            a = lint.analyze(after.read_text(encoding="utf-8"))
            self.assertEqual(a["lang"], b["lang"], after.name)

    def test_english_example_uses_english_rules(self):
        before = EXAMPLES / "04-linkedin-product-en.before.md"
        res = lint.analyze(before.read_text(encoding="utf-8"))
        rule_ids = {r["rule"] for r in res["rules"]}
        self.assertEqual(res["lang"], "en")
        self.assertTrue(any(rid.startswith("E") for rid in rule_ids))
        self.assertFalse(any(rid.startswith("K") for rid in rule_ids))


class TestScoring(unittest.TestCase):
    def test_empty_text_passes(self):
        res = lint.analyze("")
        self.assertEqual(res["score"], 0)
        self.assertEqual(res["grade"], "PASS")

    def test_lang_filter_skips_other_language(self):
        text = "In today's fast-paced world, we delve into the tapestry of seamless leverage."
        self.assertGreater(lint.analyze(text, "en")["score"], 0)
        res_ko = lint.analyze(text, "ko")
        self.assertFalse(any(r["rule"].startswith("E") for r in res_ko["rules"]))

    def test_score_capped_at_100(self):
        text = "\n\n".join(
            b.read_text(encoding="utf-8") for b, _ in example_pairs()
        )
        res = lint.analyze(text)
        self.assertEqual(res["score"], 100)
        self.assertEqual(res["grade"], "HIGH")

    def test_repeated_hits_saturate(self):
        once = lint.analyze("결론적으로 끝낸다.")
        many = lint.analyze("결론적으로 끝낸다. " * 20)
        self.assertLessEqual(many["score"], 100)
        self.assertGreaterEqual(many["score"], once["score"])


class TestCLI(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            input=stdin, text=True, capture_output=True, cwd=str(ROOT),
        )

    def test_before_exits_1_after_exits_0(self):
        before = str(EXAMPLES / "01-x-post-ko.before.md")
        after = str(EXAMPLES / "01-x-post-ko.after.md")
        self.assertEqual(self.run_cli("--no-color", before).returncode, 1)
        self.assertEqual(self.run_cli("--no-color", after).returncode, 0)

    def test_json_output_parses(self):
        files = sorted(str(p) for p in EXAMPLES.glob("*.md") if p.name != "README.md")
        proc = self.run_cli("--format", "json", *files)
        self.assertIn(proc.returncode, (0, 1))
        data = json.loads(proc.stdout)
        self.assertEqual(data["tool"], "ai_slop_lint")
        self.assertEqual(data["summary"]["files"], 12)
        self.assertIn("results", data)
        for item in data["results"]:
            self.assertIn(item["grade"], {"PASS", "MILD", "WARN", "HIGH"})
            self.assertTrue(0 <= item["score"] <= 100)

    def test_stdin(self):
        draft = (EXAMPLES / "01-x-post-ko.before.md").read_text(encoding="utf-8")
        proc = self.run_cli("--lang", "ko", "--no-color", "-", stdin=draft)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("AI-Slop Index", proc.stdout)
        self.assertIn("K06", proc.stdout)

    def test_missing_file_exits_2(self):
        proc = self.run_cli("nope-does-not-exist.md")
        self.assertEqual(proc.returncode, 2)


class TestRepoHygiene(unittest.TestCase):
    def test_skill_mirror_is_identical(self):
        root = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        mirror = (ROOT / "skills" / "humanize-ai-writing" / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(root, mirror)

    def test_skill_frontmatter(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        front = text.split("---", 2)[1]
        self.assertIn("name: humanize-ai-writing", front)
        self.assertIn("description:", front)
        self.assertIn("license: MIT", front)

    def test_required_files(self):
        for rel in ("README.md", "README.ko.md", "LICENSE", "scripts/ai_slop_lint.py"):
            self.assertTrue((ROOT / rel).exists(), rel)

    def test_skill_references_every_rule_id(self):
        import re
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cited = set(re.findall(r"\b([KES]\d\d)\b", skill))
        all_ids = {r.id for r in lint.ALL_RULES}
        self.assertEqual(cited - all_ids, set(), "SKILL.md cites unknown rule IDs")
        self.assertEqual(all_ids - cited, set(), "every rule must be documented in SKILL.md")

    def test_plugin_manifests_are_valid_json(self):
        for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
                    ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"):
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", data)


if __name__ == "__main__":
    unittest.main()

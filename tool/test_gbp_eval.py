"""Check the public GBP cases and their use as a training holdout."""
import json
import unittest
from pathlib import Path

from compile_okf_dataset import load_excluded_questions, normalize_question

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "bundles" / "local-seo"
EVAL = ROOT / "eval" / "gbp.json"


class GbpEvalTests(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads(EVAL.read_text(encoding="utf-8"))["cases"]

    def test_every_prompt_is_a_distinct_compiler_holdout(self):
        counts = {57: 3, 58: 1, 59: 2, 62: 1, 63: 1}
        by_issue = {case["issue"]: case["questions"] for case in self.cases}
        self.assertEqual(len(by_issue), len(self.cases))
        for issue, minimum in counts.items():
            self.assertGreaterEqual(len(by_issue[issue]), minimum)
        prompts = [q for questions in by_issue.values() for q in questions]
        self.assertEqual(len(set(map(normalize_question, prompts))), len(prompts))
        self.assertEqual(load_excluded_questions([EVAL]), prompts)

    def test_rubrics_have_sources_and_resolving_bundle_paths(self):
        for case in self.cases:
            with self.subTest(issue=case["issue"]):
                path = case["expected_path"]
                self.assertRegex(path, r"^/[a-z0-9/-]+\.md$")
                self.assertTrue((BUNDLE / path[1:]).is_file(), path)
                for key in ("required_facts", "must_not_claim", "source_urls"):
                    self.assertIsInstance(case[key], list)
                    self.assertTrue(case[key])
                    self.assertTrue(all(s.strip() for s in case[key]))
                for url in case["source_urls"]:
                    self.assertTrue(url.startswith("https://"), url)

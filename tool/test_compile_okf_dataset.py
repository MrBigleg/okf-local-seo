import json
import tempfile
import unittest
from pathlib import Path

from compile_okf_dataset import (
    chunk_markdown,
    compile_bundle,
    derive_trust_tier,
    normalize_verified,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
MINIMAL_BUNDLE = REPO_ROOT / "bundles" / "minimal"
LOCAL_SEO_BUNDLE = REPO_ROOT / "bundles" / "local-seo"


def _read_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


class CompileOkfDatasetTests(unittest.TestCase):
    def test_minimal_bundle_compiles_and_ignores_fence_comments(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            manifest = compile_bundle(MINIMAL_BUNDLE, out, as_of="2026-12-17", seed=7)
            self.assertEqual(manifest["okf_version"], "0.2")
            self.assertEqual(manifest["counts"]["non_reserved_docs"], 3)
            shards = _read_jsonl(out / "shards.jsonl")
            self.assertGreaterEqual(len(shards), 6)
            # YAML `# omit for abstract ideas` inside fenced code must never become a heading.
            headings = [h for s in shards for h in s["heading_path"]]
            self.assertFalse(any("omit for abstract ideas" in h for h in headings))
            # Multi-H1 guide docs should split into multiple shards.
            anatomy = [s for s in shards if s["concept_id"] == "guide/concept-anatomy"]
            self.assertGreaterEqual(len(anatomy), 2)

    def test_hybrid_chunker_handles_multi_h1_with_mixed_h2_and_oversize_fallback(self):
        body = (
            "Intro paragraph with enough context words to stay meaningful.\n\n"
            "# Section One\n\n" + ("alpha " * 60) + "\n\n"
            "# Section Two\n\n" + ("beta " * 60) + "\n\n"
            "## Sub Note\n\n" + ("gamma " * 60) + "\n"
        )
        chunks = chunk_markdown(body, "Doc Title", max_words=120, min_words=20)
        self.assertEqual(chunks[0]["mode"], "multi-h1")
        leafs = [c["heading_path"][-1] for c in chunks]
        self.assertIn("Section One", leafs)
        self.assertIn("Section Two", leafs)
        self.assertIn("Sub Note", leafs)

        # Giant single section without H3s splits cleanly on paragraphs.
        big_body = "## Giant\n\n" + "\n\n".join(f"Paragraph {i} " + ("word " * 80) for i in range(5))
        big_chunks = chunk_markdown(big_body, "Big Doc", max_words=150, min_words=20)
        self.assertGreaterEqual(len(big_chunks), 3)
        self.assertTrue(all(len(c["text"].split()) <= 150 for c in big_chunks))

    def test_verified_list_normalization_per_okf_section_11(self):
        bare = normalize_verified({"by": "openai/gpt-6", "at": "2026-11-01T00:00:00Z"})
        self.assertEqual(derive_trust_tier(bare), "machine-confirmed")
        multi = normalize_verified([
            {"by": "openai/gpt-6", "at": "2026-11-01T00:00:00Z"},
            {"by": "human:reviewer", "at": "2026-11-05T00:00:00Z"},
        ])
        self.assertEqual(len(multi), 2)
        self.assertEqual(derive_trust_tier(multi), "human-reviewed")
        self.assertEqual(derive_trust_tier(normalize_verified(None)), "unverified")

    def test_local_seo_bundle_hybrid_splitting_and_byte_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            out1 = Path(tmp) / "run1"
            out2 = Path(tmp) / "run2"
            m1 = compile_bundle(LOCAL_SEO_BUNDLE, out1, as_of="2026-12-17", seed=42)
            m2 = compile_bundle(LOCAL_SEO_BUNDLE, out2, as_of="2026-12-17", seed=42)

            self.assertEqual(m1["okf_version"], "0.3")
            self.assertEqual(m1, m2)
            for name in ("shards.jsonl", "sft_prompts.jsonl", "raft_prompts.jsonl", "manifest.json"):
                self.assertEqual(
                    (out1 / name).read_bytes(),
                    (out2 / name).read_bytes(),
                    f"{name} was not byte-identical across runs",
                )

            shards = _read_jsonl(out1 / "shards.jsonl")
            # Multi-H1 core docs must split cleanly rather than collapsing to 1 chunk.
            gp_shards = [s for s in shards if s["concept_id"] == "gbp/google-posts"]
            ask_shards = [s for s in shards if s["concept_id"] == "agentic/ask-maps"]
            self.assertGreaterEqual(len(gp_shards), 5)
            self.assertGreaterEqual(len(ask_shards), 5)
            self.assertTrue(all(s["word_count"] <= 450 for s in shards))

    def test_trust_draft_and_staleness_filtering(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_default = Path(tmp) / "default"
            compile_bundle(LOCAL_SEO_BUNDLE, out_default, as_of="2026-12-17", seed=42)
            sft_default = _read_jsonl(out_default / "sft_prompts.jsonl")
            raft_default = _read_jsonl(out_default / "raft_prompts.jsonl")

            # Closed-book SFT seeds must never include draft, unverified, or stale shards by default.
            self.assertGreater(len(sft_default), 50)
            self.assertTrue(all(r["status"] == "stable" for r in sft_default))
            self.assertTrue(
                all(r["trust_tier"] in ("human-reviewed", "machine-confirmed") for r in sft_default)
            )
            self.assertTrue(all(not r["is_stale"] for r in sft_default))
            # Open-book RAFT includes draft seo/ shards by default.
            self.assertTrue(any(r["target_shard_id"].startswith("seo/") for r in raft_default))

            # Strict global filters: --exclude-drafts, --exclude-stale, --min-trust human-reviewed.
            out_strict = Path(tmp) / "strict"
            compile_bundle(
                LOCAL_SEO_BUNDLE,
                out_strict,
                as_of="2026-12-17",
                min_trust="human-reviewed",
                exclude_drafts=True,
                exclude_stale=True,
                seed=42,
            )
            strict_shards = _read_jsonl(out_strict / "shards.jsonl")
            self.assertGreater(len(strict_shards), 0)
            self.assertTrue(all(s["trust_tier"] == "human-reviewed" for s in strict_shards))
            self.assertTrue(all(s["status"] == "stable" and not s["is_stale"] for s in strict_shards))

    def test_hard_negative_selection_and_null_evidence_triplets(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            compile_bundle(
                LOCAL_SEO_BUNDLE,
                out,
                as_of="2026-12-17",
                distractors=2,
                null_evidence_ratio=0.20,
                seed=42,
            )
            shards_by_id = {s["shard_id"]: s for s in _read_jsonl(out / "shards.jsonl")}
            raft = _read_jsonl(out / "raft_prompts.jsonl")
            grounded = [r for r in raft if r["mode"] == "grounded"]
            null_ev = [r for r in raft if r["mode"] == "null_evidence"]

            self.assertGreater(len(grounded), 100)
            self.assertGreater(len(null_ev), 20)

            for row in grounded[:50]:
                g = shards_by_id[row["golden_shard_id"]]
                self.assertEqual(len(row["context_docs"]), 3)
                g_idx = row["golden_doc_index"]
                self.assertEqual(row["context_docs"][g_idx]["role"], "golden")
                self.assertEqual(row["context_docs"][g_idx]["shard_id"], row["golden_shard_id"])
                distractor_cids = [
                    d["shard_id"].split("#", 1)[0]
                    for d in row["context_docs"]
                    if d["role"] == "distractor"
                ]
                self.assertEqual(len(set(distractor_cids)), 2)
                self.assertNotIn(g["concept_id"], distractor_cids)
                # Direct internal cited sources must be excluded as distractors.
                for dcid in distractor_cids:
                    self.assertNotIn(dcid, g["cited_internal_concepts"])

            for row in null_ev[:20]:
                self.assertIsNone(row["golden_shard_id"])
                self.assertIsNone(row["golden_doc_index"])
                self.assertEqual(len(row["context_docs"]), 3)
                self.assertTrue(all(d["role"] == "distractor" for d in row["context_docs"]))
                self.assertEqual(row["expected_sources"], [])

    def test_anti_leakage_excludes_matching_questions(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_base = Path(tmp) / "base"
            compile_bundle(LOCAL_SEO_BUNDLE, out_base, as_of="2026-12-17", seed=42)
            base_sft = _read_jsonl(out_base / "sft_prompts.jsonl")
            sample_exact = base_sft[0]["seed_question"]
            sample_near = base_sft[1]["seed_question"] + " please"
            target_ids = {base_sft[0]["shard_id"], base_sft[1]["shard_id"]}

            eval_file = Path(tmp) / "eval_holdout.json"
            eval_file.write_text(
                json.dumps({"cases": [{"question": sample_exact}, {"query": sample_near}]}),
                encoding="utf-8",
            )

            out_filtered = Path(tmp) / "filtered"
            manifest = compile_bundle(
                LOCAL_SEO_BUNDLE,
                out_filtered,
                as_of="2026-12-17",
                seed=42,
                exclude_question_paths=[eval_file],
                leakage_threshold=0.75,
            )
            filtered_sft = _read_jsonl(out_filtered / "sft_prompts.jsonl")
            filtered_raft = _read_jsonl(out_filtered / "raft_prompts.jsonl")
            self.assertEqual(manifest["anti_leakage"]["excluded_questions_loaded"], 2)
            self.assertGreaterEqual(manifest["anti_leakage"]["sft_excluded_count"], 2)
            self.assertGreaterEqual(manifest["anti_leakage"]["raft_excluded_count"], 2)
            self.assertTrue(target_ids.issubset(set(manifest["anti_leakage"]["sft_excluded_shard_ids"])))
            self.assertFalse(any(r["shard_id"] in target_ids for r in filtered_sft))
            self.assertFalse(any(r["target_shard_id"] in target_ids for r in filtered_raft))

    def test_exclude_pattern_and_heading_pattern_filter_deterministically(self):
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp) / "bundle"
            bundle.mkdir()
            (bundle / "index.md").write_text("---\nokf_version: \"0.2\"\n---\n# Demo\n", encoding="utf-8")
            for idx, (slug, extra_heading, extra_body) in enumerate([
                ("alpha", "Internal Runbook Protocol", "Call internal_tool_secret_write before saving."),
                ("beta", "Standard Guidance", "Use standard public fields and internal_tool_private_sync carefully."),
                ("gamma", "Public Checklist", "Document public fields accurately across listings and pages."),
                ("delta", "Verification Basics", "Keep business hours, address, and contact details consistent."),
            ]):
                (bundle / f"{slug}.md").write_text(
                    f"---\ntype: Playbook\ntitle: Doc {slug.title()}\nstatus: stable\n"
                    f"generated: {{ by: human:author, at: 2026-10-01T00:00:00Z }}\n"
                    f"verified: {{ by: human:author, at: 2026-10-05T00:00:00Z }}\n"
                    f"sources:\n  - id: src-{idx}\n    resource: https://example.com/{slug}\n    title: Source {idx}\n"
                    f"---\n\n"
                    f"## Overview\n\n" + ("Public overview guidance for local documentation. " * 12) + "\n\n"
                    f"## {extra_heading}\n\n" + (extra_body + " ") * 12 + "\n",
                    encoding="utf-8",
                )

            out1 = Path(tmp) / "out1"
            out2 = Path(tmp) / "out2"
            body_pat = r"\binternal_tool_[a-z0-9_]+\b"
            heading_pat = r"(?i)internal runbook protocol"

            m1 = compile_bundle(
                bundle,
                out1,
                as_of="2026-12-17",
                seed=11,
                exclude_patterns=[body_pat],
                exclude_heading_patterns=[heading_pat],
            )
            m2 = compile_bundle(
                bundle,
                out2,
                as_of="2026-12-17",
                seed=11,
                exclude_patterns=[body_pat],
                exclude_heading_patterns=[heading_pat],
            )

            self.assertEqual(m1, m2)
            for name in ("shards.jsonl", "sft_prompts.jsonl", "raft_prompts.jsonl", "manifest.json"):
                self.assertEqual((out1 / name).read_bytes(), (out2 / name).read_bytes())

            self.assertEqual(m1["counts"]["skipped_shards"]["heading_pattern_excluded"], 1)
            self.assertEqual(m1["counts"]["skipped_shards"]["pattern_excluded"], 1)

            shards = _read_jsonl(out1 / "shards.jsonl")
            raft = _read_jsonl(out1 / "raft_prompts.jsonl")
            # Neither excluded heading nor excluded body token may appear in shards OR RAFT contexts.
            self.assertFalse(any("Internal Runbook Protocol" in " ".join(s["heading_path"]) for s in shards))
            self.assertFalse(any("internal_tool_" in s["text"] for s in shards))
            for row in raft:
                for doc in row["context_docs"]:
                    self.assertNotIn("internal_tool_", doc["text"])
                    self.assertNotIn("Internal Runbook Protocol", " ".join(doc["heading_path"]))


if __name__ == "__main__":
    unittest.main()

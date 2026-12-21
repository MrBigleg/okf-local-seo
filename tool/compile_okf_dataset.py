#!/usr/bin/env python3
"""
compile_okf_dataset.py — deterministic, dependency-free OKF v0.2/v0.3 dataset compiler.

Compiles any conformant Open Knowledge Format (OKF) bundle into:
  - shards.jsonl       : content-hashed, heading-aware section shards with full OKF
                         provenance, trust tier, lifecycle, and link-graph metadata
  - sft_prompts.jsonl  : closed-book SFT seed skeletons gated to verified, stable shards
  - raft_prompts.jsonl : open-book RAFT seed skeletons (1 golden + K hard-negative
                         distractors, plus a configurable null-evidence abstention slice)
  - manifest.json      : deterministic build manifest, per-file SHA-256 table, corpus
                         statistics, and anti-leakage audit summary

Zero third-party dependencies (Python 3.10+ stdlib only). Reuses tool/okf_verify.py
for frontmatter parsing so conformance and compilation share one source of truth.

Usage:
    python3 tool/compile_okf_dataset.py bundles/local-seo --out-dir /tmp/okf-out
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import math
import os
import random
import re
import sys
from pathlib import Path
from typing import Any

# Share the minimal YAML-subset parser and regexes with sibling okf_verify.py.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from okf_verify import (  # noqa: E402
    FOOTNOTE_REF,
    MD_LINK,
    RESERVED,
    parse_frontmatter,
    resolve_link,
)

SUPPORTED_OKF_VERSIONS = {"0.2", "0.3"}
TRUST_RANK = {"unverified": 0, "machine-confirmed": 1, "human-reviewed": 2}
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TOKEN_RE = re.compile(r"[a-z0-9]+")
AUDIT_SIGNAL_RE = re.compile(
    r"(withdrawn|evidence gap|removed|unverified|stale|contradict|renamed|"
    r"corrections|replaced|discontinued|dropped|corrected)",
    re.IGNORECASE,
)
STOPWORDS = frozenset({
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for",
    "from", "has", "have", "how", "in", "is", "it", "its", "may", "not", "of",
    "on", "or", "that", "the", "their", "this", "to", "was", "what", "when",
    "where", "which", "who", "why", "will", "with", "you", "your",
})


class CompileError(RuntimeError):
    """Raised when a bundle violates compiler preconditions."""


def slugify(text: str) -> str:
    cleaned = re.sub(r"`([^`]*)`", r"\1", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cleaned)
    cleaned = cleaned.lower().strip()
    cleaned = re.sub(r"[^a-z0-9\s-]", "", cleaned)
    cleaned = re.sub(r"[\s-]+", "-", cleaned).strip("-")
    return cleaned or "section"


def normalize_verified(raw: Any) -> list[dict[str, str]]:
    """Normalize OKF §11 `verified` (absent | bare map | list of maps) to a list."""
    if not raw:
        return []
    items = raw if isinstance(raw, list) else [raw]
    out: list[dict[str, str]] = []
    for item in items:
        if isinstance(item, dict):
            entry = {
                "by": str(item.get("by", "")).strip(),
                "at": str(item.get("at", "")).strip(),
            }
            if entry["by"] or entry["at"]:
                out.append(entry)
    return out


def derive_trust_tier(verified: list[dict[str, str]]) -> str:
    """Derive OKF §5.3 trust tier solely from normalized `verified` events."""
    if not verified:
        return "unverified"
    if any(ev.get("by", "").startswith("human:") for ev in verified):
        return "human-reviewed"
    return "machine-confirmed"


def classify_role(doc_type: str) -> str:
    if doc_type == "Report":
        return "verification-report"
    if doc_type == "Reference":
        return "reference"
    if doc_type == "Playbook":
        return "playbook"
    return "canonical"


def tree_sha256(bundle: Path) -> tuple[str, dict[str, str]]:
    """Compute a deterministic LF-normalized SHA-256 over all .md files + per-file hashes."""
    digest = hashlib.sha256()
    file_hashes: dict[str, str] = {}
    for path in sorted(bundle.rglob("*.md")):
        rel = path.relative_to(bundle).as_posix()
        data = path.read_bytes().replace(b"\r\n", b"\n")
        file_hashes[rel] = hashlib.sha256(data).hexdigest()
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(data)
        digest.update(b"\0")
    return digest.hexdigest(), file_hashes


def detect_okf_version(bundle: Path) -> str:
    """Read `okf_version` from root index.md; tolerate 0.2 and 0.3."""
    root_index = bundle / "index.md"
    if not root_index.is_file():
        return "0.2"
    text = root_index.read_text(encoding="utf-8-sig")
    fm, _ = parse_frontmatter(text)
    if not fm:
        return "0.2"
    ver = str(fm.get("okf_version", "0.2")).strip()
    if ver and ver not in SUPPORTED_OKF_VERSIONS:
        raise CompileError(
            f"Unsupported okf_version '{ver}' in index.md "
            f"(supported: {sorted(SUPPORTED_OKF_VERSIONS)})"
        )
    return ver or "0.2"


def _split_oversized_paragraphs(
    text: str, heading_path: list[str], level: int, max_words: int
) -> list[dict[str, Any]]:
    """Fallback split on blank lines / table rows when an oversized block has no H3s."""
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if len(paragraphs) <= 1:
        # Giant single table or list — split by lines keeping table header if present.
        lines = text.splitlines()
        header_prefix: list[str] = []
        body_lines = lines
        if len(lines) >= 3 and lines[0].lstrip().startswith("|") and "---" in lines[1]:
            header_prefix = lines[:2]
            body_lines = lines[2:]
        elif len(lines) >= 4 and lines[0].startswith("#") and lines[2].lstrip().startswith("|") and "---" in lines[3]:
            header_prefix = lines[:4]
            body_lines = lines[4:]
        parts: list[str] = []
        cur = list(header_prefix)
        cur_words = sum(len(l.split()) for l in cur)
        for line in body_lines:
            lw = len(line.split())
            if cur and cur != header_prefix and cur_words + lw > max_words:
                parts.append("\n".join(cur).strip())
                cur = list(header_prefix) + [line]
                cur_words = sum(len(l.split()) for l in cur)
            else:
                cur.append(line)
                cur_words += lw
        if cur and cur != header_prefix:
            parts.append("\n".join(cur).strip())
        if len(parts) <= 1:
            return [{"heading_path": heading_path, "level": level, "text": text}]
        return [
            {
                "heading_path": heading_path[:-1] + [f"{heading_path[-1]} (part {i + 1}/{len(parts)})"],
                "level": level,
                "text": part,
            }
            for i, part in enumerate(parts)
        ]

    parts = []
    buf: list[str] = []
    buf_words = 0
    for para in paragraphs:
        pw = len(para.split())
        if buf and buf_words + pw > max_words:
            parts.append("\n\n".join(buf))
            buf = [para]
            buf_words = pw
        else:
            buf.append(para)
            buf_words += pw
    if buf:
        parts.append("\n\n".join(buf))
    if len(parts) <= 1:
        return [{"heading_path": heading_path, "level": level, "text": text}]
    return [
        {
            "heading_path": heading_path[:-1] + [f"{heading_path[-1]} (part {i + 1}/{len(parts)})"],
            "level": level,
            "text": part,
        }
        for i, part in enumerate(parts)
    ]


def chunk_markdown(
    body: str,
    title: str,
    *,
    max_words: int = 450,
    min_words: int = 45,
) -> list[dict[str, Any]]:
    """
    Adaptive Hybrid H1/H2/H3 Section Chunker for OKF bundles.

    - Ignores `#` lines inside fenced code blocks (``` or ~~~).
    - Multi-H1 OKF convention (>=2 H1 headings): splits on both H1 and H2, tracking
      parent H1 breadcrumbs so docs mixing multi-H1 with occasional H2 never collapse.
    - Standard Markdown (>=1 H2 heading, 0-1 H1): splits on H2.
    - Flat/short documents (no H2 and <2 H1): emits a single document shard.
    - Sub-splits any block > max_words on H3 headings (or paragraph/table fallback).
    - Coalesces tiny blocks (< min_words) with adjacent siblings without exceeding max_words.
    """
    lines = body.splitlines()
    in_fence = False
    fence_marker = ""
    headings: list[tuple[int, int, str]] = []  # (line_idx, level, text)

    for idx, line in enumerate(lines):
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if not in_fence:
            m = HEADING_RE.match(line)
            if m:
                headings.append((idx, len(m.group(1)), m.group(2).strip()))

    h1s = [h for h in headings if h[1] == 1]
    h2s = [h for h in headings if h[1] == 2]
    h3s = [h for h in headings if h[1] == 3]

    if len(h1s) >= 2:
        prim = [h for h in headings if h[1] in (1, 2)]
        mode = "multi-h1"
    elif len(h2s) >= 1:
        prim = h2s
        mode = "standard-h2"
    else:
        txt = body.strip()
        if not txt:
            return []
        return [{
            "heading_path": [title],
            "level": 1,
            "text": txt,
            "mode": "single-doc",
        }]

    blocks: list[dict[str, Any]] = []
    if prim[0][0] > 0:
        pre = "\n".join(lines[: prim[0][0]]).strip()
        if pre:
            blocks.append({
                "heading_path": [title],
                "level": 1,
                "start_line": 0,
                "end_line": prim[0][0],
                "text": pre,
            })

    cur_h1 = title
    for i, (li, lvl, htxt) in enumerate(prim):
        if lvl == 1:
            cur_h1 = htxt
            hpath = [title, htxt] if htxt.lower() != title.lower() else [htxt]
        else:
            hpath = [cur_h1, htxt] if mode == "multi-h1" else [title, htxt]
        end_li = prim[i + 1][0] if i + 1 < len(prim) else len(lines)
        txt = "\n".join(lines[li:end_li]).strip()
        if txt:
            blocks.append({
                "heading_path": hpath,
                "level": lvl,
                "start_line": li,
                "end_line": end_li,
                "text": txt,
            })

    # Sub-split oversized blocks on H3 headings, then paragraph fallback.
    refined: list[dict[str, Any]] = []
    for b in blocks:
        if len(b["text"].split()) > max_words:
            sub_h3 = [h for h in h3s if b["start_line"] < h[0] < b["end_line"]]
            if sub_h3:
                intro = "\n".join(lines[b["start_line"] : sub_h3[0][0]]).strip()
                if intro:
                    refined.append({
                        "heading_path": b["heading_path"],
                        "level": b["level"],
                        "text": intro,
                    })
                for j, (sli, _slvl, shtxt) in enumerate(sub_h3):
                    send = sub_h3[j + 1][0] if j + 1 < len(sub_h3) else b["end_line"]
                    stxt = "\n".join(lines[sli:send]).strip()
                    if stxt:
                        if len(stxt.split()) > max_words:
                            refined.extend(
                                _split_oversized_paragraphs(
                                    stxt, b["heading_path"] + [shtxt], 3, max_words
                                )
                            )
                        else:
                            refined.append({
                                "heading_path": b["heading_path"] + [shtxt],
                                "level": 3,
                                "text": stxt,
                            })
                continue
            refined.extend(
                _split_oversized_paragraphs(b["text"], b["heading_path"], b["level"], max_words)
            )
        else:
            refined.append({
                "heading_path": b["heading_path"],
                "level": b["level"],
                "text": b["text"],
            })

    # Coalesce tiny shards without exceeding max_words.
    merged: list[dict[str, Any]] = []
    i = 0
    while i < len(refined):
        cur = refined[i]
        cw = len(cur["text"].split())
        if cw < min_words and len(refined) > 1:
            if i == 0 and cw + len(refined[i + 1]["text"].split()) <= max_words:
                nxt = refined[i + 1]
                nxt["text"] = cur["text"] + "\n\n" + nxt["text"]
                i += 1
                continue
            if merged and len(merged[-1]["text"].split()) + cw <= max_words:
                merged[-1]["text"] = merged[-1]["text"] + "\n\n" + cur["text"]
                i += 1
                continue
        merged.append(cur)
        i += 1

    for item in merged:
        item["mode"] = mode
    return merged


def extract_audit_note(report_body: str, report_desc: str, target_path: str) -> str:
    candidates: list[str] = []
    for raw_line in report_body.splitlines():
        line = raw_line.strip().lstrip("-*• ").strip()
        if not line or line.startswith("#") or line.startswith("|"):
            continue
        if target_path in line or AUDIT_SIGNAL_RE.search(line):
            clean = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line)
            clean = re.sub(r"[*_`]", "", clean)
            clean = re.sub(r"\s+", " ", clean).strip()
            if len(clean) >= 25:
                candidates.append(clean)
    for c in candidates:
        if target_path in c and AUDIT_SIGNAL_RE.search(c):
            return c[:240]
    for c in candidates:
        if target_path in c:
            return c[:240]
    for c in candidates:
        if AUDIT_SIGNAL_RE.search(c):
            return c[:240]
    return (report_desc or "")[:240]


def tokenize_for_bm25(text: str) -> list[str]:
    raw = [t for t in TOKEN_RE.findall(text.lower()) if len(t) > 1 and t not in STOPWORDS]
    bigrams = [f"{raw[i]}_{raw[i + 1]}" for i in range(len(raw) - 1)]
    return raw + bigrams


def normalize_question(text: str) -> str:
    return " ".join(TOKEN_RE.findall(text.lower()))


def token_set_for_leakage(text: str) -> set[str]:
    return {t for t in TOKEN_RE.findall(text.lower()) if len(t) > 2 and t not in STOPWORDS}


def load_excluded_questions(paths: list[Path]) -> list[str]:
    """Load evaluation/holdout questions from JSON or JSONL files for anti-leakage checks."""
    questions: list[str] = []

    def _collect(obj: Any) -> None:
        if isinstance(obj, str):
            s = obj.strip()
            if s:
                questions.append(s)
        elif isinstance(obj, list):
            for item in obj:
                _collect(item)
        elif isinstance(obj, dict):
            for key in ("question", "query", "prompt", "naturalQuery", "user"):
                val = obj.get(key)
                if isinstance(val, str) and val.strip():
                    questions.append(val.strip())
            for container in ("cases", "questions", "items", "examples", "messages"):
                val = obj.get(container)
                if isinstance(val, list):
                    for entry in val:
                        if isinstance(entry, dict) and entry.get("role") == "user" and isinstance(entry.get("content"), str):
                            questions.append(entry["content"].strip())
                        else:
                            _collect(entry)

    for path in paths:
        raw = path.read_text(encoding="utf-8-sig").strip()
        if not raw:
            continue
        if path.suffix.lower() == ".jsonl":
            for line in raw.splitlines():
                line = line.strip()
                if line:
                    _collect(json.loads(line))
        else:
            _collect(json.loads(raw))
    # Deduplicate deterministically while preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for q in questions:
        norm = normalize_question(q)
        if norm and norm not in seen:
            seen.add(norm)
            unique.append(q)
    return unique


def is_leaked(candidate: str, excluded_norms: set[str], excluded_sets: list[set[str]], threshold: float) -> bool:
    norm = normalize_question(candidate)
    if not norm:
        return False
    if norm in excluded_norms:
        return True
    cset = token_set_for_leakage(candidate)
    if not cset:
        return False
    for eset in excluded_sets:
        if not eset:
            continue
        inter = len(cset & eset)
        if inter == 0:
            continue
        union = len(cset | eset)
        if (inter / union) >= threshold:
            return True
    return False


class BM25Index:
    """Minimal stdlib inverted-index BM25 for deterministic hard-negative shard mining."""

    def __init__(self, docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self.n = len(docs)
        self.doc_lens = [len(d) for d in docs]
        self.avgdl = (sum(self.doc_lens) / self.n) if self.n else 1.0
        tfs: list[collections.Counter[str]] = [collections.Counter(d) for d in docs]
        df: collections.Counter[str] = collections.Counter()
        for tf in tfs:
            for tok in tf:
                df[tok] += 1
        idf = {
            tok: math.log(1.0 + (self.n - freq + 0.5) / (freq + 0.5))
            for tok, freq in df.items()
        }
        # Precompute token -> [(doc_idx, weighted_bm25_contrib)] for fast sparse scoring.
        postings: dict[str, list[tuple[int, float]]] = collections.defaultdict(list)
        for idx, tf in enumerate(tfs):
            dl = self.doc_lens[idx]
            denom_norm = self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl))
            for tok, freq in tf.items():
                w = idf[tok] * (freq * (self.k1 + 1.0)) / (freq + denom_norm)
                postings[tok].append((idx, w))
        self.postings = dict(postings)

    def score_all(self, query_tokens: list[str]) -> list[float]:
        if not self.n or not query_tokens:
            return [0.0] * self.n
        scores = [0.0] * self.n
        postings = self.postings
        for tok in set(query_tokens):
            plist = postings.get(tok)
            if plist:
                for idx, w in plist:
                    scores[idx] += w
        return scores


def build_seed_question(shard: dict[str, Any]) -> tuple[str, str]:
    """Generate a deterministic, persona-neutral seed prompt and task type for a shard."""
    title = shard["title"]
    heading = shard["heading_path"][-1]
    doc_type = shard["type"]
    same_heading = heading.lower() == title.lower()

    if doc_type == "Playbook":
        task_type = "playbook_procedure"
        if same_heading:
            q = f"What is the documented procedure and policy guidance for {title}?"
        else:
            q = f"In {title}, what are the documented steps and rules for {heading}?"
    elif doc_type == "Ranking Dimension":
        task_type = "ranking_dimension"
        if same_heading:
            q = f"How does {title} work as a local ranking dimension, and what are its documented limits?"
        else:
            q = f"For {title}, what does the evidence say about {heading}?"
    elif doc_type == "Maps Analysis":
        task_type = "maps_analysis"
        if same_heading:
            q = f"How is {title} performed and what signals does it evaluate?"
        else:
            q = f"In {title}, how does {heading} work?"
    elif doc_type == "Detection Method":
        task_type = "detection_method"
        if same_heading:
            q = f"What observable signals are used for {title}, and what are its limitations?"
        else:
            q = f"In {title}, how is {heading} evaluated?"
    elif doc_type == "Reference":
        task_type = "reference_synthesis"
        if same_heading:
            q = f"What does {title} establish, and what scope or confidence caveats apply?"
        else:
            q = f"According to {title}, what is established under {heading}?"
    else:
        lower_text = shard["text"].lower()
        if any(k in lower_text for k in ("myth", "not a ranking factor", "no ranking boost", "misconception")):
            task_type = "myth_or_scope_check"
            q = f"What is documented — and what is unsupported myth — regarding {title}: {heading}?"
        else:
            task_type = "concept_explanation"
            if same_heading:
                q = f"Explain {title}, including its documented scope and boundaries."
            else:
                q = f"Regarding {title}, what is documented about {heading}?"
    return q, task_type


def compile_bundle(
    bundle_dir: Path,
    out_dir: Path,
    *,
    as_of: str,
    min_trust: str = "unverified",
    exclude_drafts: bool = False,
    exclude_deprecated: bool = True,
    exclude_stale: bool = False,
    include_reports: bool = False,
    allow_drafts_sft: bool = False,
    allow_unverified_sft: bool = False,
    allow_stale_sft: bool = False,
    max_words: int = 450,
    min_words: int = 45,
    distractors: int = 2,
    null_evidence_ratio: float = 0.20,
    seed: int = 42,
    upstream_manifest: Path | None = None,
    exclude_question_paths: list[Path] | None = None,
    leakage_threshold: float = 0.75,
    exclude_patterns: list[str] | None = None,
    exclude_heading_patterns: list[str] | None = None,
) -> dict[str, Any]:
    bundle = bundle_dir.resolve()
    if not bundle.is_dir():
        raise CompileError(f"Bundle directory does not exist: {bundle}")

    dt.date.fromisoformat(as_of)
    okf_version = detect_okf_version(bundle)
    bundle_hash, file_hashes = tree_sha256(bundle)

    raw_exclude_patterns = list(exclude_patterns or [])
    raw_exclude_heading_patterns = list(exclude_heading_patterns or [])
    try:
        compiled_body_excludes = [re.compile(p) for p in raw_exclude_patterns]
        compiled_heading_excludes = [re.compile(p) for p in raw_exclude_heading_patterns]
    except re.error as exc:
        raise CompileError(f"Invalid exclusion regex: {exc}") from exc

    upstream_commit = ""
    if upstream_manifest and upstream_manifest.is_file():
        um = json.loads(upstream_manifest.read_text(encoding="utf-8"))
        upstream_commit = str(um.get("commit", "")).strip()

    # Pass 1: parse all non-reserved markdown files.
    all_md = sorted(bundle.rglob("*.md"))
    file_set = {p.relative_to(bundle).as_posix() for p in all_md}
    docs: list[dict[str, Any]] = []
    docs_by_path: dict[str, dict[str, Any]] = {}
    external_resource_by_path: dict[str, str] = {}

    for path in all_md:
        if path.name in RESERVED:
            continue
        rel = path.relative_to(bundle).as_posix()
        text = path.read_text(encoding="utf-8-sig")
        fm, body = parse_frontmatter(text)
        if fm is None:
            raise CompileError(f"{rel}: missing or unparseable YAML frontmatter")
        doc_type = str(fm.get("type", "")).strip()
        if not doc_type:
            raise CompileError(f"{rel}: missing required 'type'")
        if str(fm.get("audience", "")).strip().lower() == "internal":
            raise CompileError(f"{rel}: audience 'internal' cannot be compiled into a public dataset")

        status = str(fm.get("status", "")).strip() or "stable"
        stale_after = str(fm.get("stale_after", "")).strip()
        is_stale = bool(stale_after and as_of >= stale_after)
        generated = fm.get("generated") if isinstance(fm.get("generated"), dict) else {}
        verified = normalize_verified(fm.get("verified"))
        trust_tier = derive_trust_tier(verified)
        raw_tags = fm.get("tags") or []
        tags = [str(t).strip() for t in (raw_tags if isinstance(raw_tags, list) else [raw_tags]) if str(t).strip()]
        sources = [dict(s) for s in (fm.get("sources") or []) if isinstance(s, dict) and s.get("resource")]
        title = str(fm.get("title", "")).strip() or path.stem.replace("-", " ").title()
        directory = rel.split("/")[0] if "/" in rel else "(root)"

        rec = {
            "path": rel,
            "concept_id": rel[:-3],
            "directory": directory,
            "type": doc_type,
            "role": classify_role(doc_type),
            "title": title,
            "description": str(fm.get("description", "")).strip(),
            "resource": str(fm.get("resource", "")).strip(),
            "tags": tags,
            "generated": {
                "by": str(generated.get("by", "")).strip(),
                "at": str(generated.get("at", "")).strip(),
            },
            "verified": verified,
            "trust_tier": trust_tier,
            "status": status,
            "stale_after": stale_after,
            "is_stale": is_stale,
            "confidence": str(fm.get("confidence", "")).strip(),
            "scope": str(fm.get("scope", "")).strip(),
            "verification_scope": str(fm.get("verification_scope", "")).strip(),
            "sources": sources,
            "body": body,
            "file_sha256": file_hashes[rel],
        }
        docs.append(rec)
        docs_by_path[rel] = rec
        if rec["resource"]:
            external_resource_by_path[f"/{rel}"] = rec["resource"]

    # Pass 2: build link graph + source derivation graph + reverse-linked Report audit notes.
    inbound_body: collections.Counter[str] = collections.Counter()
    inbound_sources: collections.Counter[str] = collections.Counter()
    outgoing_body: dict[str, list[str]] = {}
    cited_internal_concepts: dict[str, set[str]] = {}

    for rec in docs:
        rel = rec["path"]
        doc_dir = os.path.dirname(rel)
        out_links: list[str] = []
        seen_links: set[str] = set()
        for raw_tgt in MD_LINK.findall(rec["body"]):
            resolved = resolve_link(raw_tgt, doc_dir)
            if resolved and resolved in docs_by_path and resolved != rel and resolved not in seen_links:
                seen_links.add(resolved)
                out_links.append(resolved)
                inbound_body[resolved] += 1
        outgoing_body[rel] = out_links

        cited: set[str] = set()
        for src in rec["sources"]:
            res = str(src.get("resource", "")).strip()
            if res.startswith("/") and res.endswith(".md"):
                tgt = res.lstrip("/")
                if tgt in docs_by_path and tgt != rel:
                    inbound_sources[tgt] += 1
                    cited.add(tgt[:-3])
        cited_internal_concepts[rel] = cited

    audit_notes_by_path: dict[str, list[dict[str, str]]] = {r["path"]: [] for r in docs}
    for rec in docs:
        if rec["type"] != "Report":
            continue
        rpath = rec["path"]
        rdate = rec["generated"].get("at", "")[:10]
        targets: set[str] = set(outgoing_body[rpath])
        for cid in cited_internal_concepts[rpath]:
            targets.add(f"{cid}.md")
        for p in docs_by_path:
            if p != rpath and p in rec["body"]:
                targets.add(p)
        for target in sorted(targets):
            note = extract_audit_note(rec["body"], rec["description"], target)
            if note:
                audit_notes_by_path[target].append({
                    "report_path": rpath,
                    "title": rec["title"],
                    "date": rdate,
                    "note": note,
                })
    for p in audit_notes_by_path:
        audit_notes_by_path[p] = sorted(
            audit_notes_by_path[p],
            key=lambda n: (n["date"], n["report_path"]),
            reverse=True,
        )[:3]

    # Pass 3: filter documents & emit deterministic shards.
    min_trust_rank = TRUST_RANK[min_trust]
    shards: list[dict[str, Any]] = []
    skipped_docs: collections.Counter[str] = collections.Counter()
    skipped_shards: collections.Counter[str] = collections.Counter()

    for rec in docs:
        if exclude_deprecated and rec["status"] == "deprecated":
            skipped_docs["deprecated"] += 1
            continue
        if exclude_drafts and rec["status"] == "draft":
            skipped_docs["draft"] += 1
            continue
        if exclude_stale and rec["is_stale"]:
            skipped_docs["stale"] += 1
            continue
        if TRUST_RANK[rec["trust_tier"]] < min_trust_rank:
            skipped_docs["below_min_trust"] += 1
            continue
        if not include_reports and rec["type"] == "Report":
            skipped_docs["report_excluded"] += 1
            continue

        chunks = chunk_markdown(
            rec["body"],
            rec["title"],
            max_words=max_words,
            min_words=min_words,
        )
        slug_counts: collections.Counter[str] = collections.Counter()
        sources_by_id = {str(s.get("id", "")).strip(): s for s in rec["sources"] if s.get("id")}

        for idx, chunk in enumerate(chunks):
            leaf_heading = chunk["heading_path"][-1]
            base_slug = "root" if len(chunks) == 1 and chunk["mode"] == "single-doc" else slugify(leaf_heading)
            slug_counts[base_slug] += 1
            section_slug = base_slug if slug_counts[base_slug] == 1 else f"{base_slug}-{slug_counts[base_slug]}"
            shard_id = f"{rec['concept_id']}#{section_slug}"

            text = chunk["text"]
            heading_breadcrumb = " > ".join(chunk["heading_path"])
            if compiled_heading_excludes and any(
                pat.search(h) or pat.search(heading_breadcrumb)
                for pat in compiled_heading_excludes
                for h in chunk["heading_path"]
            ):
                skipped_shards["heading_pattern_excluded"] += 1
                continue
            if compiled_body_excludes and any(pat.search(text) for pat in compiled_body_excludes):
                skipped_shards["pattern_excluded"] += 1
                continue

            inline_ids = sorted(set(FOOTNOTE_REF.findall(text)))
            if inline_ids:
                shard_sources = [sources_by_id[i] for i in inline_ids if i in sources_by_id]
            else:
                shard_sources = list(rec["sources"])

            resolved_citations: list[dict[str, Any]] = []
            seen_urls: set[str] = set()
            for s in shard_sources:
                res = str(s.get("resource", "")).strip()
                via_internal: str | None = None
                if res.startswith(("http://", "https://")):
                    url = res
                elif res in external_resource_by_path:
                    url = external_resource_by_path[res]
                    via_internal = res
                else:
                    url = ""
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    resolved_citations.append({
                        "id": str(s.get("id", "")),
                        "title": str(s.get("title", "")),
                        "url": url,
                        "via_internal_ref": via_internal,
                    })

            doc_dir = os.path.dirname(rec["path"])
            shard_links: list[str] = []
            seen_sl: set[str] = set()
            for raw_tgt in MD_LINK.findall(text):
                rpath = resolve_link(raw_tgt, doc_dir)
                if rpath and rpath in docs_by_path and rpath != rec["path"]:
                    cid = rpath[:-3]
                    if cid not in seen_sl:
                        seen_sl.add(cid)
                        shard_links.append(cid)

            word_count = len(text.split())
            sft_eligible = (
                rec["type"] != "Report"
                and (allow_drafts_sft or rec["status"] == "stable")
                and (allow_unverified_sft or rec["trust_tier"] in ("human-reviewed", "machine-confirmed"))
                and (allow_stale_sft or not rec["is_stale"])
            )
            raft_eligible = rec["status"] != "deprecated" and rec["type"] != "Report"

            content_sha256 = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
            shards.append({
                "shard_id": shard_id,
                "concept_id": rec["concept_id"],
                "path": rec["path"],
                "directory": rec["directory"],
                "section_index": idx,
                "heading_path": chunk["heading_path"],
                "section_slug": section_slug,
                "heading_level": chunk["level"],
                "chunk_mode": chunk["mode"],
                "type": rec["type"],
                "role": rec["role"],
                "title": rec["title"],
                "description": rec["description"],
                "tags": rec["tags"],
                "generated": rec["generated"],
                "verified": rec["verified"],
                "trust_tier": rec["trust_tier"],
                "status": rec["status"],
                "stale_after": rec["stale_after"],
                "is_stale": rec["is_stale"],
                "as_of": as_of,
                "confidence": rec["confidence"],
                "scope": rec["scope"],
                "verification_scope": rec["verification_scope"],
                "sources": shard_sources,
                "inline_footnote_ids": inline_ids,
                "resolved_citations": resolved_citations,
                "internal_links": shard_links,
                "cited_internal_concepts": sorted(cited_internal_concepts[rec["path"]]),
                "body_in_degree": inbound_body[rec["path"]],
                "source_in_degree": inbound_sources[rec["path"]],
                "audit_notes": audit_notes_by_path[rec["path"]],
                "sft_eligible": sft_eligible,
                "raft_eligible": raft_eligible,
                "text": text,
                "word_count": word_count,
                "est_tokens": int(round(word_count * 1.33)),
                "content_sha256": content_sha256,
                "file_sha256": rec["file_sha256"],
                "upstream_commit": upstream_commit,
            })

    # Pass 4: Anti-leakage setup.
    excluded_questions = load_excluded_questions(exclude_question_paths or [])
    excluded_norms = {normalize_question(q) for q in excluded_questions}
    excluded_sets = [token_set_for_leakage(q) for q in excluded_questions]
    leaked_sft_ids: list[str] = []
    leaked_raft_ids: list[str] = []

    # Pass 5: Build deterministic BM25 index over shards for hard-negative RAFT mining.
    tokenized_shards = [
        tokenize_for_bm25(f"{s['title']} {' '.join(s['heading_path'])} {s['text']}")
        for s in shards
    ]
    bm25 = BM25Index(tokenized_shards)
    tag_sets = [set(s["tags"]) for s in shards]
    link_sets = [
        set(s["internal_links"]) | set(s["cited_internal_concepts"])
        for s in shards
    ]

    def mine_hard_negatives(golden_idx: int, count: int) -> list[dict[str, Any]]:
        if count <= 0:
            return []
        g = shards[golden_idx]
        g_cid = g["concept_id"]
        g_cited = set(g["cited_internal_concepts"])
        g_tags = tag_sets[golden_idx]
        g_links = link_sets[golden_idx]
        raw_bm25 = bm25.score_all(tokenized_shards[golden_idx])
        # Normalize BM25 over eligible candidates
        eligible_scores: list[tuple[int, float]] = []
        max_bm25 = 0.0
        for idx, cand in enumerate(shards):
            if idx == golden_idx:
                continue
            c_cid = cand["concept_id"]
            if c_cid == g_cid:
                continue
            # Exclude directly cited internal source docs (avoids false negatives).
            if c_cid in g_cited or g_cid in cand["cited_internal_concepts"]:
                continue
            if raw_bm25[idx] > max_bm25:
                max_bm25 = raw_bm25[idx]
            eligible_scores.append((idx, raw_bm25[idx]))

        ranked: list[tuple[float, str, int]] = []
        for idx, bm_score in eligible_scores:
            cand = shards[idx]
            bm_norm = (bm_score / max_bm25) if max_bm25 > 0.0 else 0.0
            c_tags = tag_sets[idx]
            tag_jacc = (len(g_tags & c_tags) / len(g_tags | c_tags)) if (g_tags or c_tags) else 0.0
            same_dir = 1.0 if cand["directory"] == g["directory"] else 0.0
            linked = 1.0 if (cand["concept_id"] in g_links or g_cid in link_sets[idx]) else 0.0
            hardness = 0.50 * bm_norm + 0.25 * tag_jacc + 0.15 * same_dir + 0.10 * linked
            ranked.append((hardness, cand["shard_id"], idx))

        # Sort descending by hardness, ascending by shard_id for deterministic tie-breaking.
        ranked.sort(key=lambda item: (-round(item[0], 9), item[1]))

        picked: list[dict[str, Any]] = []
        used_concepts: set[str] = {g_cid}
        for hardness, _sid, idx in ranked:
            cand = shards[idx]
            if cand["concept_id"] in used_concepts:
                continue
            used_concepts.add(cand["concept_id"])
            picked.append({
                "shard_id": cand["shard_id"],
                "concept_id": cand["concept_id"],
                "title": cand["title"],
                "heading_path": cand["heading_path"],
                "trust_tier": cand["trust_tier"],
                "status": cand["status"],
                "hardness_score": round(hardness, 4),
                "text": cand["text"],
            })
            if len(picked) >= count:
                break
        return picked

    # Pass 6: Emit sft_prompts.jsonl and raft_prompts.jsonl seed skeletons.
    sft_prompts: list[dict[str, Any]] = []
    raft_prompts: list[dict[str, Any]] = []

    raft_eligible_indices = [i for i, s in enumerate(shards) if s["raft_eligible"]]
    rng = random.Random(seed)
    null_count = int(round(len(raft_eligible_indices) * max(0.0, min(1.0, null_evidence_ratio))))
    null_indices = set(rng.sample(raft_eligible_indices, k=min(null_count, len(raft_eligible_indices))))

    for idx, shard in enumerate(shards):
        seed_q, task_type = build_seed_question(shard)

        if shard["sft_eligible"]:
            if excluded_questions and is_leaked(seed_q, excluded_norms, excluded_sets, leakage_threshold):
                leaked_sft_ids.append(shard["shard_id"])
            else:
                sft_prompts.append({
                    "id": f"sft-seed-{len(sft_prompts) + 1:05d}",
                    "shard_id": shard["shard_id"],
                    "concept_id": shard["concept_id"],
                    "task_type": task_type,
                    "trust_tier": shard["trust_tier"],
                    "status": shard["status"],
                    "is_stale": shard["is_stale"],
                    "seed_question": seed_q,
                    "reference_text": shard["text"],
                    "expected_sources": [
                        {"id": s.get("id", ""), "title": s.get("title", ""), "resource": s.get("resource", "")}
                        for s in shard["sources"]
                    ],
                    "inline_footnote_ids": shard["inline_footnote_ids"],
                    "audit_notes": shard["audit_notes"],
                    "content_sha256": shard["content_sha256"],
                })

        if shard["raft_eligible"]:
            if excluded_questions and is_leaked(seed_q, excluded_norms, excluded_sets, leakage_threshold):
                leaked_raft_ids.append(shard["shard_id"])
                continue

            is_null = idx in null_indices
            needed_distractors = distractors + 1 if is_null else distractors
            negatives = mine_hard_negatives(idx, needed_distractors)
            if is_null and len(negatives) < 1:
                # Fallback to grounded if a tiny bundle has zero eligible distractors.
                is_null = False

            doc_rng = random.Random(f"{seed}:{shard['shard_id']}")
            if is_null:
                context_docs = [
                    {
                        "role": "distractor",
                        "shard_id": neg["shard_id"],
                        "title": neg["title"],
                        "heading_path": neg["heading_path"],
                        "trust_tier": neg["trust_tier"],
                        "status": neg["status"],
                        "hardness_score": neg["hardness_score"],
                        "text": neg["text"],
                    }
                    for neg in negatives
                ]
                doc_rng.shuffle(context_docs)
                golden_pos = None
                mode = "null_evidence"
            else:
                context_docs = [
                    {
                        "role": "golden",
                        "shard_id": shard["shard_id"],
                        "title": shard["title"],
                        "heading_path": shard["heading_path"],
                        "trust_tier": shard["trust_tier"],
                        "status": shard["status"],
                        "hardness_score": 1.0,
                        "text": shard["text"],
                    }
                ] + [
                    {
                        "role": "distractor",
                        "shard_id": neg["shard_id"],
                        "title": neg["title"],
                        "heading_path": neg["heading_path"],
                        "trust_tier": neg["trust_tier"],
                        "status": neg["status"],
                        "hardness_score": neg["hardness_score"],
                        "text": neg["text"],
                    }
                    for neg in negatives
                ]
                doc_rng.shuffle(context_docs)
                golden_pos = next(i for i, d in enumerate(context_docs) if d["role"] == "golden")
                mode = "grounded"

            raft_prompts.append({
                "id": f"raft-seed-{len(raft_prompts) + 1:05d}",
                "mode": mode,
                "golden_shard_id": None if is_null else shard["shard_id"],
                "target_shard_id": shard["shard_id"],
                "golden_doc_index": golden_pos,
                "task_type": "null_evidence_abstention" if is_null else task_type,
                "trust_tier": shard["trust_tier"],
                "status": shard["status"],
                "seed_question": seed_q,
                "context_docs": context_docs,
                "expected_sources": [] if is_null else [
                    {"id": s.get("id", ""), "title": s.get("title", ""), "resource": s.get("resource", "")}
                    for s in shard["sources"]
                ],
                "content_sha256": shard["content_sha256"],
            })

    # Write outputs deterministically.
    out_dir.mkdir(parents=True, exist_ok=True)

    def _write_jsonl(dest: Path, rows: list[dict[str, Any]]) -> None:
        with dest.open("w", encoding="utf-8", newline="\n") as fh:
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    _write_jsonl(out_dir / "shards.jsonl", shards)
    _write_jsonl(out_dir / "sft_prompts.jsonl", sft_prompts)
    _write_jsonl(out_dir / "raft_prompts.jsonl", raft_prompts)

    by_type = collections.Counter(s["type"] for s in shards)
    by_trust = collections.Counter(s["trust_tier"] for s in shards)
    by_status = collections.Counter(s["status"] for s in shards)
    by_dir = collections.Counter(s["directory"] for s in shards)
    by_chunk_mode = collections.Counter(s["chunk_mode"] for s in shards)
    raft_modes = collections.Counter(r["mode"] for r in raft_prompts)

    manifest: dict[str, Any] = {
        "schema_version": "1.0",
        "okf_version": okf_version,
        "as_of": as_of,
        "upstream_commit": upstream_commit,
        "bundle_tree_sha256": bundle_hash,
        "config": {
            "min_trust": min_trust,
            "exclude_drafts": exclude_drafts,
            "exclude_deprecated": exclude_deprecated,
            "exclude_stale": exclude_stale,
            "include_reports": include_reports,
            "allow_drafts_sft": allow_drafts_sft,
            "allow_unverified_sft": allow_unverified_sft,
            "allow_stale_sft": allow_stale_sft,
            "max_words": max_words,
            "min_words": min_words,
            "distractors": distractors,
            "null_evidence_ratio": null_evidence_ratio,
            "seed": seed,
            "leakage_threshold": leakage_threshold,
            "exclude_patterns": raw_exclude_patterns,
            "exclude_heading_patterns": raw_exclude_heading_patterns,
        },
        "counts": {
            "total_md_files": len(all_md),
            "non_reserved_docs": len(docs),
            "skipped_docs": dict(sorted(skipped_docs.items())),
            "skipped_shards": dict(sorted(skipped_shards.items())),
            "shards": len(shards),
            "sft_eligible_shards": sum(1 for s in shards if s["sft_eligible"]),
            "raft_eligible_shards": sum(1 for s in shards if s["raft_eligible"]),
            "sft_prompts": len(sft_prompts),
            "raft_prompts": len(raft_prompts),
            "raft_modes": dict(sorted(raft_modes.items())),
            "shards_by_type": dict(sorted(by_type.items())),
            "shards_by_trust": dict(sorted(by_trust.items())),
            "shards_by_status": dict(sorted(by_status.items())),
            "shards_by_directory": dict(sorted(by_dir.items())),
            "shards_by_chunk_mode": dict(sorted(by_chunk_mode.items())),
        },
        "anti_leakage": {
            "excluded_questions_loaded": len(excluded_questions),
            "threshold": leakage_threshold,
            "sft_excluded_count": len(leaked_sft_ids),
            "raft_excluded_count": len(leaked_raft_ids),
            "sft_excluded_shard_ids": leaked_sft_ids,
            "raft_excluded_shard_ids": leaked_raft_ids,
        },
        "file_hashes": dict(sorted(file_hashes.items())),
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Compile an OKF v0.2/v0.3 bundle into deterministic shards, SFT, and RAFT seed JSONL."
    )
    ap.add_argument("bundle", type=Path, help="Path to an OKF bundle directory")
    ap.add_argument("--out-dir", type=Path, required=True, help="Directory to write shards/prompts/manifest")
    ap.add_argument("--as-of", default=dt.date.today().isoformat(), help="ISO date for stale_after check")
    ap.add_argument(
        "--min-trust",
        choices=("unverified", "machine-confirmed", "human-reviewed"),
        default="unverified",
        help="Minimum trust tier to include in shards.jsonl (default: unverified)",
    )
    ap.add_argument("--exclude-drafts", action="store_true", help="Exclude status == draft from shards.jsonl")
    ap.add_argument("--include-deprecated", action="store_true", help="Include deprecated docs")
    ap.add_argument("--exclude-stale", action="store_true", help="Exclude stale docs from shards.jsonl")
    ap.add_argument("--include-reports", action="store_true", help="Include Report docs in shards.jsonl")
    ap.add_argument("--allow-drafts-sft", action="store_true", help="Allow draft docs in sft_prompts.jsonl")
    ap.add_argument("--allow-unverified-sft", action="store_true", help="Allow unverified docs in sft_prompts.jsonl")
    ap.add_argument("--allow-stale-sft", action="store_true", help="Allow stale docs in sft_prompts.jsonl")
    ap.add_argument("--max-words", type=int, default=450, help="Sub-split threshold per shard (default: 450)")
    ap.add_argument("--min-words", type=int, default=45, help="Tiny-shard coalescing threshold (default: 45)")
    ap.add_argument("--distractors", type=int, default=2, help="Hard-negative distractors per RAFT prompt")
    ap.add_argument(
        "--null-evidence-ratio",
        type=float,
        default=0.20,
        help="Fraction of RAFT prompts emitted as 0-golden abstention examples (default: 0.20)",
    )
    ap.add_argument("--seed", type=int, default=42, help="Deterministic RNG seed")
    ap.add_argument("--upstream-manifest", type=Path, default=None, help="Optional upstream.json with commit SHA")
    ap.add_argument(
        "--exclude-questions",
        type=Path,
        action="append",
        default=[],
        help="JSON/JSONL eval question file(s) to exclude via anti-leakage check (repeatable)",
    )
    ap.add_argument(
        "--leakage-threshold",
        type=float,
        default=0.75,
        help="Token Jaccard threshold for anti-leakage exclusion (default: 0.75)",
    )
    ap.add_argument(
        "--exclude-pattern",
        action="append",
        default=[],
        help="Exclude shards whose body matches this regex (repeatable)",
    )
    ap.add_argument(
        "--exclude-heading-pattern",
        action="append",
        default=[],
        help="Exclude shards whose heading path matches this regex (repeatable)",
    )
    args = ap.parse_args(argv)

    try:
        manifest = compile_bundle(
            args.bundle,
            args.out_dir,
            as_of=args.as_of,
            min_trust=args.min_trust,
            exclude_drafts=args.exclude_drafts,
            exclude_deprecated=not args.include_deprecated,
            exclude_stale=args.exclude_stale,
            include_reports=args.include_reports,
            allow_drafts_sft=args.allow_drafts_sft,
            allow_unverified_sft=args.allow_unverified_sft,
            allow_stale_sft=args.allow_stale_sft,
            max_words=args.max_words,
            min_words=args.min_words,
            distractors=args.distractors,
            null_evidence_ratio=args.null_evidence_ratio,
            seed=args.seed,
            upstream_manifest=args.upstream_manifest,
            exclude_question_paths=args.exclude_questions,
            leakage_threshold=args.leakage_threshold,
            exclude_patterns=args.exclude_pattern,
            exclude_heading_patterns=args.exclude_heading_pattern,
        )
    except (CompileError, OSError, ValueError, json.JSONDecodeError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 1

    c = manifest["counts"]
    print(f"OKF dataset compiled (v{manifest['okf_version']}): {args.bundle}")
    print(f"  tree_sha256 : {manifest['bundle_tree_sha256'][:16]}...")
    print(f"  docs        : {c['non_reserved_docs']} non-reserved ({c['total_md_files']} .md total)")
    print(f"  shards      : {c['shards']} ({c['sft_eligible_shards']} SFT-eligible, {c['raft_eligible_shards']} RAFT-eligible)")
    print(f"  seeds       : {c['sft_prompts']} sft_prompts.jsonl | {c['raft_prompts']} raft_prompts.jsonl ({c['raft_modes']})")
    if manifest["anti_leakage"]["excluded_questions_loaded"]:
        al = manifest["anti_leakage"]
        print(
            f"  anti-leakage: {al['excluded_questions_loaded']} eval Qs checked "
            f"(excluded {al['sft_excluded_count']} SFT, {al['raft_excluded_count']} RAFT)"
        )
    print(f"  out         : {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

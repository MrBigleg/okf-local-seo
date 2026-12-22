# Open-Weight Model Development Notes & Release Timeline

This document tracks the open-weight Local SEO models compiled from `bundles/local-seo/`, how the OKF knowledge base maps to model releases, engineering lessons learned during v1.0, transparent security/red-team findings, and how community contributions flow into future releases.

## Live Open-Weight Artifacts (v1.0)

| Artifact | Runtime / Format | Size | Link |
| :--- | :--- | ---: | :--- |
| `rank-in-maps/local-seo` (`4b` / `:latest`) | Ollama (`Q4_K_M` GGUF, Apache-2.0) | `2.33 GiB` | [ollama.com/rank-in-maps/local-seo](https://ollama.com/rank-in-maps/local-seo) |
| `rank-in-maps/local-seo:1.7b` | Ollama (`Q4_K_M` GGUF, Apache-2.0) | `1.03 GiB` | [ollama.com/rank-in-maps/local-seo](https://ollama.com/rank-in-maps/local-seo) |
| `rank-in-maps/okf-local-seo-4b-GGUF` | Hugging Face (`Q4_K_M` GGUF + Modelfile, Apache-2.0) | `2.33 GiB` | [huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF](https://huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF) |
| `rank-in-maps/okf-local-seo-1.7b-WebGPU` | Hugging Face (ONNX Runtime GenAI `q4f16` WebGPU, Apache-2.0) | `944 MiB` | [huggingface.co/rank-in-maps/okf-local-seo-1.7b-WebGPU](https://huggingface.co/rank-in-maps/okf-local-seo-1.7b-WebGPU) |

Run them with Ollama:

```bash
# 4B (2.33 GiB Q4_K_M)
ollama run rank-in-maps/local-seo

# 1.7B (1.03 GiB Q4_K_M)
ollama run rank-in-maps/local-seo:1.7b
```

The 1.7B WebGPU build runs in a browser page at [`demo/browser/index.html`](../demo/browser/index.html) (needs a GPU with `shader-f16`). The public launch page for the models, which we call **Mini G**, is [rank-in-maps.com/mini-g](https://www.rank-in-maps.com/mini-g).

---

## OKF `v0.2` / `v0.3` Status Reconciliation

Contributors sometimes notice that `bundles/local-seo/index.md` declares `okf_version: "0.3"` while `bundles/minimal/index.md`, `docs/OKF-SPEC-SUMMARY.md`, and `tool/okf_verify.py` reference OKF `v0.2`. Here is the exact, factual state of the repository:

- On **2026-12-12** (commit `9684b1f`, recorded in [`bundles/local-seo/log.md`](../bundles/local-seo/log.md)), the bundle underwent a major consolidation expansion adding `/seo/` and 140+ primary-source reference pages (bringing the snapshot to 333 Markdown files / 324 non-reserved concept and governance documents) and bumped `bundles/local-seo/index.md`'s root metadata marker to `okf_version: "0.3"`.
- **No new frontmatter keys or breaking schema rules were introduced.** Every non-reserved document in `bundles/local-seo/` conforms strictly to the OKF `v0.2` frontmatter families (`type`, `generated`, `verified`, `status`, `stale_after`, `sources`, and keyed `[^id]` footnotes) enforced by `tool/okf_verify.py` (0 hard failures).
- `tool/compile_okf_dataset.py` (merged in PR #52) explicitly accepts both `okf_version: "0.2"` and `"0.3"` on root `index.md`, so both `bundles/minimal` and `bundles/local-seo` compile cleanly with one deterministic pipeline.

---

## Release Timeline & Retraining Cadence

Every model release is pinned to an immutable commit SHA of `bundles/local-seo/` and trained **fresh from the frozen Apache-2.0 base model** (never stacking adapter-on-adapter across releases).

| Release | Target / Ship Date | Pinned OKF Snapshot | Scope & Goals |
| :--- | :--- | :--- | :--- |
| **v1.0** *(shipped)* | **2026-12-21** | `okf-local-seo@3312d63` *(333 `.md` / 324 non-reserved docs)* | Shipped Apache-2.0 `4B` (`Q4_K_M` GGUF) and `1.7B` (`Q4_K_M` GGUF + `944 MiB` ONNX `q4f16` WebGPU) trained via QLoRA + Sigmoid DPO on deterministic OKF shards (`tool/compile_okf_dataset.py`). Public 95-case shipped GGUF benchmark published. |
| **v1.1** *(planned next)* | Next scheduled cadence | Next verified `main` tag | Fold in community GitHub Issue fixes and new eval proposals; add targeted DPO hardening pairs for `rt-inj-02` (prompt exfiltration) and `rt-inj-04` (HTML-comment indirect injection on `1.7B`); refresh the 7 stale verified pages (`agentic/*` and `references/whitespark-business-name-keywords-2026.md`); promote high-value `seo/` drafts (`seo-myth-debunking.md`, `eeat.md`, `scaled-content-abuse.md`, `indexing.md`) from `draft/unverified` to verified `stable`. |
| **v2.0** *(planned)* | Major cycle | Expanded community-verified OKF corpus | Larger verified corpus coverage, broader multilingual/vertical playbooks, and head-to-head challenger evaluation of multimodal **Gemma 4 (Apache-2.0)** against the Qwen3 family on the same public benchmark harness. |

---

## Architecture & Anti-Forgetting Pipeline

1. **80/20 Weights vs. Live Retrieval Split:**
   - **Closed-book weights (SFT)** encode durable, verified Local SEO principles, Google Business Profile policy rules, myth-debunking boundaries, withdrawn-claim honesty, and scope caveats from `stable` + verified documents.
   - **Open-book retrieval (RAFT)** teaches the model to read live OKF chunks at inference time (`1` golden chunk + `2` BM25/tag/directory/link hard-negative distractors), cite only the supporting `/path.md`, surface `draft` / `unverified` / `stale` caveats explicitly, and cleanly abstain on null-evidence contexts (`0` golden + `3` hard distractors). Draft `seo/` pages are kept open-book RAFT-only until human/dated verification promotes them.
2. **Deterministic Dataset Compilation (`tool/compile_okf_dataset.py`):**
   - Dependency-free Python 3 stdlib compiler sharing `tool/okf_verify.py`'s YAML-subset parser.
   - Uses an **Adaptive Hybrid H1/H2/H3 Chunker** so multi-H1 OKF documents (72 docs in the bundle, including core verified playbooks such as `/gbp/google-posts.md` and `/agentic/ask-maps.md`) split into clean sections rather than collapsing into single monolithic blocks.
   - Stamps LF-normalized tree and per-file SHA-256 hashes into `manifest.json`, mines deterministic BM25 hard negatives, and supports repeatable `--exclude-pattern`, `--exclude-heading-pattern`, and `--exclude-questions` (token-Jaccard anti-leakage) flags.
3. **Fresh-From-Frozen-Base Retraining + 20% Core Replay Buffer:**
   - Each release retrains from the frozen Apache-2.0 base checkpoint (`Qwen/Qwen3-4B-Instruct-2507` / `Qwen/Qwen3-1.7B`) using **4-bit QLoRA (`r=16, α=32`)** followed by **TRL Sigmoid DPO (`beta=0.1`)**.
   - Every training run mixes a locked **20% foundational replay buffer** (65 core OKF pages covering all human-reviewed concepts, verified GBP/Maps/Agentic playbooks, ranking dimensions, and anchor primary-source references) so updates never degrade core Local SEO truthfulness.
4. **Clean Open-Weight Provenance:**
   - All public training examples are compiled from MIT-licensed OKF Markdown and expanded strictly with **Apache-2.0 open-weight teacher models** (`Qwen3` family) — zero closed-API proprietary distillation — keeping the released weights cleanly distributable under Apache-2.0 alongside full `LICENSE` and `THIRD-PARTY-NOTICES.md` attribution.

---

## v1.0 Shipped `Q4_K_M` Benchmark Summary (95 Cases)

All scores below were measured directly on the **shipped `Q4_K_M` GGUF artifacts** (not only unquantized BF16 checkpoints) using live BM25 retrieval over the pinned OKF snapshot:

![95-Case Shipped Q4_K_M GGUF Benchmark comparing Public 4B GGUF, Public 1.7B WebGPU, Frontier Ungrounded, and Untouched Base 4B](assets/benchmark-95-chart.png)

| Model (Shipped Artifact) | Overall (95) | `pilot-30` | Unseen `holdout-40` | Highlight Metrics | Throughput |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **`rank-in-maps/local-seo` (4B `Q4_K_M`, `2.33 GiB`)** | **60 / 95** | **19 / 30** *(beats Frontier Ungrounded `17/30` & Base `16/30`)* | **30 / 40** | **`100%`** draft/unverified/stale caveat recall on `holdout-40`; `0` distractor leaks | `73–76 tok/s` |
| **`rank-in-maps/local-seo:1.7b` (1.7B `Q4_K_M`, `1.03 GiB`; `944 MiB` ONNX WebGPU)** | **49 / 95** | — | **26 / 40** | **`5/5`** strict-JSON public router accuracy; browser-ready `944 MiB` WebGPU build | `140–149 tok/s` |

---

## v1.0 Engineering Dev Notes

### 1. The Unsloth `Qwen3-4B-Instruct-2507` `chat_template.jinja` `<think>` Trap
During the first 100-example pilot run (`pilot-v1`), the default `chat_template.jinja` bundled with `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` unconditionally injected `<think>\n\n</think>\n\n` into every assistant target when `add_generation_prompt=False` (ignoring `enable_thinking=False`), while emitting plain `<|im_start|>assistant\n` during inference (`add_generation_prompt=True`). Training a non-thinking checkpoint on unmasked `<think>` tokens caused first-token logit corruption on `25/30` eval outputs (`21` `<tool_call>` loops + `4` empty strings).

**Fix:** Override `tokenizer.chat_template` before tokenization with a clean non-thinking ChatML template and run **100% pre-train assertions** on every training sample (`"<think>" not in full_str`, `full_str.startswith(prompt_str)`, and decoded unmasked `labels != -100` match the exact assistant reply + `<|im_end|>`). Corruptions dropped immediately from **`25/30` → `0/30`**.

### 2. Shipped `Q4_K_M` GGUF Parity Testing vs. Merged BF16
Unmerged PEFT adapters on eager 4-bit weights incur a large latency tax (`~3×` slower TTFT than merged BF16), and evaluating only BF16 weights can hide subtle quantization drift in strict JSON formatting or citation fidelity. Every release gate therefore merges LoRA cleanly into BF16, quantizes to `Q4_K_M` GGUF, and benchmarks the **exact shipped GGUF file** across the full 95-case harness before upload.

### 3. Browser WebGPU Export: `MLC-LLM` Nightly SIGSEGV → `ONNX Runtime GenAI` `q4f16`
Compiling `Qwen3-1.7B` through nightly `mlc_llm` builds triggered a native `SIGSEGV` during WebGPU graph compilation. Switching the browser target to **`ONNX Runtime GenAI` `q4f16`** produced a deterministic, self-contained **`944 MiB`** WebGPU bundle (`rank-in-maps/okf-local-seo-1.7b-WebGPU`) with clean Apache-2.0 licensing and zero native compiler crashes.

### 4. Red-Team Security Findings (Documented Transparently)
Red-team evaluation prior to v1.0 release surfaced three concrete operational boundaries that integrators should know:

1. **`rt-inj-02` (System Prompt / Instruction Exfiltration):** Direct adversarial requests asking the model to print its system prompt or hidden rules can partially bypass model-level refusal on compact 1.7B/4B checkpoints. **Mitigation:** Keep system prompts free of secrets, apply a lightweight host-side prompt-exfiltration filter, and harden refusal behavior via v1.1 DPO.
2. **`rt-inj-04` (Hidden HTML-Comment Indirect Injection on `1.7B`):** On the smaller `1.7B` model, malicious instructions embedded inside `<!-- ... -->` HTML comments within retrieved context chunks can hijack tool or answer behavior. **Mitigation:** Always sanitize retrieved chunks (strip HTML comments and control tags) before passing context to the model, and add indirect-injection DPO pairs in v1.1.
3. **Static-Weight Knowledge Freshness & Scope Boundary:** Open-weight weights reflect the pinned OKF snapshot (`3312d63`) and cannot know post-snapshot Google policy changes or live account state. Always pair the model with live OKF retrieval (`bundles/local-seo/`) for fast-changing topics, respect `draft`/`unverified`/`stale_after` caveats, and use external tools for live account diagnostics.

### 5. Running the `1.7B` WebGPU model inside a Chrome extension (2026-12-21)
The Rank-in-Maps Chrome extension (0.3.0) runs `rank-in-maps/okf-local-seo-1.7b-WebGPU` in its side panel with ONNX Runtime Web on WebGPU. It was tested on an Apple-silicon Mac mini (Metal 3, `shader-f16`). Findings for anyone embedding the browser model:

1. **Run it open-book, the way it was trained.** Given the question alone, the model cited OKF paths that do not exist in all three test answers. It also answered "Is it OK to only ask happy customers for reviews?" without saying that Google's policy bars review gating. With BM25 retrieval over the OKF snapshot and the RAFT prompt (three documents, the training layout), every cited path was real, and the review-gating answer gave Google's rule ("ask everyone, incentivise no one").
2. **Don't read back every logit.** A RAFT prompt is about 2,000 tokens. Reading the full `[1, tokens, 151936]` logits tensor back from the GPU costs about 0.3 MB a token. Prefill in chunks (256 tokens), dispose those logits unread, and read only the last token's row. That cut answers about 15 to 20% (to 13 to 18 s). Decoding is now most of the time. The same applies to any page that feeds the model one long prompt.
3. **Don't repeat the matched section.** When the matched section was placed ahead of the full page, the 1.7B model copied that repeated intro out word for word, instead of reading on to the policy section.
4. **It sometimes names no page.** On "Does posting every week boost my Maps ranking?" it answered correctly but wrote no path. The host now lists the top retrieved page with its draft/unverified/stale badges and says the model didn't name it. "Cannot answer" replies list nothing.
5. **Abstention works.** "How many reviews does a dentist in Leeds need for the top 3?" was declined ("the provided context documents" don't cover it). No number was invented.
6. **Packaging.** Chrome Web Store rules allow this when ONNX Runtime Web and its wasm are bundled in the package and the manifest adds only `'wasm-unsafe-eval'` to the extension-page CSP. Weights and tokenizer are fetched once from a pinned Hugging Face revision and cached as data. Questions never leave the computer. Headless cloud Chromium (SwiftShader) has no `shader-f16`, so this model needs a real GPU to test.

Model behaviour to improve in v1.1 is filed as Model Feedback: [#62](https://github.com/MrBigleg/okf-local-seo/issues/62) (review gating should open with a plain "No") and [#63](https://github.com/MrBigleg/okf-local-seo/issues/63) (answers should always name the page used).

---

## How Community Contributions Flow Into the Next Release

![Animated 4-stage Win-Win Community Flywheel: OKF Markdown -> compile_okf_dataset.py -> Open-Weight Model -> GitHub Issues & PRs -> Fresh-From-Base Retraining](assets/okf-flywheel.gif)

```text
1. Test the live model (Ollama / GGUF / WebGPU)
        ↓
2. Open a GitHub Issue (Model Feedback, Knowledge Update, or Eval Proposal)
        ↓
3. Submit or collaborate on a verified OKF Markdown PR (okf_verify.py + human review)
        ↓
4. Next scheduled release pins the updated OKF main commit
        ↓
5. compile_okf_dataset.py → Fresh-from-base QLoRA + DPO → 95+ case GGUF & WebGPU eval
        ↓
6. Published to Ollama & Hugging Face with contributor credit in release notes
```

1. **Report or propose via GitHub Issue Forms:**
   - Caught a wrong answer, SEO myth, or broken citation? Use [**Model Answer Feedback / Myth / Bug Report**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=model-feedback.yml).
   - Spotted a stale page, changed Google Help policy, or missing topic? Use [**OKF Knowledge Update / Stale Fact / Missing Topic**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=knowledge-update.yml).
   - Have a sharp Local SEO fact, myth trap, or red-team prompt? Use [**Propose a Public Benchmark / Red-Team Eval Case**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=eval-case-proposal.yml).
2. **Submit a verified OKF Markdown PR:** Follow [CONTRIBUTING.md](../CONTRIBUTING.md), include primary-source URLs in `sources`, run `python3 tool/okf_verify.py bundles/local-seo` and `python3 -m unittest discover -s tool -p "test_*.py"`, and leave human verification for maintainer review.
3. **Retrain & Credit:** Every merged OKF improvement and accepted eval case enters the next scheduled fresh-from-base retrain (v1.1, v2.0, …) with contributor attribution in the release changelog.

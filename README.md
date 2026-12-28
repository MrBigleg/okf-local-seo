# Local SEO OKF

![Local SEO OKF v0.3 — 324 Verified Pages, Deterministic Dataset Compiler, Open-Weight Apache-2.0 Models, and Community Retraining Loop](docs/assets/okf-hero-banner.png)

[![OKF v0.3](https://img.shields.io/badge/OKF-v0.3-0EA5E9?style=flat-square)](https://github.com/open-knowledge-format/open-knowledge-format)
[![Corpus License: MIT](https://img.shields.io/badge/Corpus-MIT-10B981?style=flat-square)](LICENSE)
[![Models: Apache-2.0](https://img.shields.io/badge/Models-Apache--2.0-3B82F6?style=flat-square)](https://huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF)
[![Ollama](https://img.shields.io/badge/Ollama-rank--in--maps%2Flocal--seo-111827?style=flat-square)](https://ollama.com/rank-in-maps/local-seo)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-rank--in--maps-F59E0B?style=flat-square)](https://huggingface.co/rank-in-maps)

I have spent years working in Local SEO and Digital Marketing and I'm methodical about collating information: Google documentation,
research, working methods, things that changed, and things people repeat even
though the evidence does not support them.

The biggest problem is information overload and stale understanding. Keeping
information organised, sourced, current, and useful to me as a hands-on SEO
is a constant job.

AI recently got much better at handling long context, research, and
verification tasks, so organising and understanding that data became easier,
and my "second brain" turned into something I actually rely on. Sharing is
caring, and I think OKF is becoming a real standard for A2A and ARD
discovery. I wanted to build a next-gen shared space where Local SEOs can
pool knowledge efficiently in the AI age.

This repository is an attempt to create that. It is a public Local SEO knowledge base written
in [Open Knowledge Format (OKF)](https://github.com/open-knowledge-format/open-knowledge-format) v0.3:
plain Markdown files, small indexes, links between related ideas, and sources
you can check for yourself.

You can read it. You can give it to an AI agent. Or you can copy the pattern
and build a knowledge base around your own work.

<img width="1466" height="918" alt="image" src="https://github.com/user-attachments/assets/fe2064c2-3881-43d6-b132-df0eb6d6bb3d" />

## Use this for free

You do not need an account for any of this:

- **Run the open-weight Local SEO models locally** via Ollama (`ollama run rank-in-maps/local-seo`) or download Apache-2.0 GGUF & WebGPU weights from Hugging Face (see [Open-Weight Local SEO Models & Community Flywheel](#open-weight-local-seo-models--community-flywheel) below).
- **Meet Mini G**, the name we use for these models: ask him a question live and see every way to run him at [rank-in-maps.com/mini-g](https://www.rank-in-maps.com/mini-g).
- Browse this knowledge base as an [interactive graph](https://www.rank-in-maps.com/knowledge-graph).
- Clone this repo and read the Markdown directly.

If you'd rather have an AI agent read it for you, Rank-in-Maps also offers a
free way to connect Claude, ChatGPT, or any [MCP](https://modelcontextprotocol.io)
client to this knowledge base. Setup steps are in the
[MCP connector guide](https://www.rank-in-maps.com/tools/learn/rank-in-maps-mcp).

## Open-Weight Local SEO Models & Community Flywheel

This repository does not just feed RAG and MCP connectors — it directly compiles into **free, Apache-2.0 open-weight Local SEO models** that anyone can run offline, audit, and improve.

### 1-Command Quick Start

```bash
# Flagship 4B model (2.33 GiB Q4_K_M — best accuracy & caveat discipline)
ollama run rank-in-maps/local-seo

# Compact 1.7B model (1.03 GiB Q4_K_M — ultra-fast local & edge inference)
ollama run rank-in-maps/local-seo:1.7b
```

![Animated terminal demo of ollama run rank-in-maps/local-seo answering a review gating policy question with /gbp/review-gating.md citation and refusing the withdrawn $53,088 FTC fine](docs/assets/ollama-demo.gif)

| Model | Format & License | Size | Where to get it |
| :--- | :--- | ---: | :--- |
| **`rank-in-maps/local-seo`** (`4b` / `:latest`) | Ollama & `Q4_K_M` GGUF (Apache-2.0) | `2.33 GiB` | [Ollama](https://ollama.com/rank-in-maps/local-seo) · [Hugging Face (`okf-local-seo-4b-GGUF`)](https://huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF) |
| **`rank-in-maps/local-seo:1.7b`** | Ollama & `Q4_K_M` GGUF (Apache-2.0) | `1.03 GiB` | [Ollama](https://ollama.com/rank-in-maps/local-seo) |
| **`okf-local-seo-1.7b-WebGPU`** | ONNX Runtime GenAI `q4f16` WebGPU (Apache-2.0) | `944 MiB` | [Hugging Face (`okf-local-seo-1.7b-WebGPU`)](https://huggingface.co/rank-in-maps/okf-local-seo-1.7b-WebGPU) |

The 1.7B WebGPU build also runs inside a browser page: [`demo/browser/index.html`](demo/browser/index.html). It needs a GPU with `shader-f16` support. The launch page for all of this is [rank-in-maps.com/mini-g](https://www.rank-in-maps.com/mini-g).

### The Win-Win Community Loop

![Animated 4-stage Win-Win Community Flywheel: OKF Markdown -> compile_okf_dataset.py -> Open-Weight Model -> GitHub Issues & PRs -> Fresh-From-Base Retraining](docs/assets/okf-flywheel.gif)

```text
Run the free model (Ollama / GGUF / WebGPU)
        ↓
Report bad answers, SEO myths, stale facts, or missing topics in GitHub Issues
        ↓
Contribute verified OKF Markdown PRs (checked with okf_verify.py + human review)
        ↓
Every scheduled release retrains fresh from frozen base on the new pinned OKF commit
        ↓
Everyone gets a sharper, more accurate free Local SEO model
```

You get a fast, local, evidence-grounded Local SEO specialist today — and every myth you catch or primary-source update you submit makes the next release better for the entire community.

### Shipped `Q4_K_M` GGUF Benchmark (95 Cases, v1.0)

Benchmarked directly on the **shipped `Q4_K_M` GGUF models** against `bundles/local-seo/` (`okf-local-seo@3312d63`):

![95-Case Shipped Q4_K_M GGUF Benchmark comparing Public 4B GGUF, Public 1.7B WebGPU, Frontier Ungrounded, and Untouched Base 4B](docs/assets/benchmark-95-chart.png)

| Shipped Model | 95-Case Overall | `pilot-30` | Unseen `holdout-40` | Key Verified Signals | Speed |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **`rank-in-maps/local-seo` (4B `Q4_K_M`)** | **60 / 95** | **19 / 30** *(beats Frontier Ungrounded `17/30` & Base `16/30`)* | **30 / 40** | **`100%`** caveat recall on `holdout-40` (`draft`/`unverified`/`stale`) | `73–76 tok/s` |
| **`rank-in-maps/local-seo:1.7b` (1.7B `Q4_K_M`)** | **49 / 95** | — | **26 / 40** | **`5/5`** strict-JSON public router; `944 MiB` ONNX WebGPU build | `140–149 tok/s` |

**Transparent known limitations (v1.0):**
- **`rt-inj-02` (prompt exfiltration):** Host applications should keep secrets out of system prompts and apply an input/output prompt-exfiltration filter; targeted hardening DPO pairs are queued for v1.1.
- **`rt-inj-04` (HTML-comment indirect injection on `1.7B`):** Retrieval pipelines serving `1.7B` should strip HTML comments (`<!-- ... -->`) and sanitize untrusted context chunks before injection.
- **Knowledge freshness:** Weights reflect the pinned OKF commit (`3312d63`); pair with live OKF retrieval for fast-moving platform changes and verify claims marked `draft`, `unverified`, or past `stale_after`.

### Compile Deterministic Training Shards Yourself

`tool/compile_okf_dataset.py` (merged in PR #52) turns any OKF `v0.2`/`v0.3` bundle into byte-deterministic section shards, closed-book SFT seeds, and open-book RAFT seeds — see [**Turn it into a training dataset**](#turn-it-into-a-training-dataset) below for the exact CLI and output files.

See [**docs/MODEL-DEV-NOTES.md**](docs/MODEL-DEV-NOTES.md) for the full release timeline (v1.0 → v1.1 → v2.0), OKF `v0.2`/`v0.3` reconciliation, anti-forgetting pipeline, and v1.0 engineering notes.

### Public GBP regression cases

[Open the test set](eval/gbp.json). Run each question separately with three
retrieved pages. Record the model version, bundle commit, retrieved paths and
raw answer before the app adds sources. Score each phrasing separately.
Check that the expected page was retrieved, the model itself cited it, and
every cited path was retrieved. Then check the answer against every required
fact and reject any listed false claim. Record a retrieval miss separately
from a wrong answer. A case passes only when all its phrasings pass.

These cases are separate from the published 95-case results. Keep the prompts
out of training by passing `--exclude-questions eval/gbp.json` to the compiler.

### Help Improve the Knowledge Base & Models

- [**Report a Model Answer / Myth / Bug**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=model-feedback.yml) — paste the prompt, output, and primary source.
- [**Submit an OKF Knowledge Update / Stale Fact / Missing Topic**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=knowledge-update.yml) — flag policy changes or gaps in `bundles/local-seo/`.
- [**Propose a Public Benchmark / Red-Team Eval Case**](https://github.com/MrBigleg/okf-local-seo/issues/new?template=eval-case-proposal.yml) — help expand the public regression suite.

## What this gives you

- Evidence-backed guidance about Local SEO, Google Business Profiles, Maps,
  reviews, local visibility, and emerging agent workflows.
- A working example of a knowledge base that an AI can navigate without
  loading everything at once.
- A repeatable way to turn your own files, website, database, wiki, research,
  or operating procedures into structured knowledge.
- Dependency-free tools for checking the structure, sources, links, and
  generated knowledge graph.
- A dataset compiler that turns the bundle into training and retrieval data
  for small models, with every row traced back to its page and sources.

This is not a magic database and OKF is not another platform you have to buy.
The source of truth is a folder of readable files. Git records what changed,
who changed it, and when.

## How it works

```text
Your sources
    ↓
Small Markdown knowledge pages
    ↓
Indexes, links, citations, and Git history
    ↓
Validation and human review
    ↓
People, websites, AI workspaces, or MCP connectors
```

Each meaningful subject becomes one concept page. The frontmatter says what
the page is; the body explains it; links connect it to related knowledge; and
a `sources` list shows where factual claims came from.

The frontmatter also records who wrote a page and who checked it, so you can
tell verified knowledge from unverified at a glance:

```yaml
generated: { by: human:craigburton, at: 2026-06-25T00:00:00Z }
verified:  { by: human:craigburton, at: 2026-07-06T00:00:00Z }
status: stable
stale_after: 2026-10-06
```

Pages that no dated verification pass has covered carry no `verified` field at
all. That gap is deliberate: it is more useful to know what has *not* been
checked than to have every page assert that it has.

An AI starts at `index.md`, follows the section that matches the task, and
opens only the pages it needs. This is called progressive disclosure. In plain
English: give the agent a map first, not the entire library.

## Choose how you want to use it

| Path | Best for | What you manage |
|---|---|---|
| Read or clone this bundle | Learning, research, and public Local SEO workflows | Nothing beyond keeping your copy updated |
| Build your own OKF bundle | Your own knowledge, your own rules, full control | Sources, review, updates, and where the files live |
| Connect the files to your agent | Private local workflows without a managed service | Agent access, permissions, and any MCP or search layer you add |
| Use the official Rank-in-Maps connector | A ready-made, free way to query this knowledge base from your own AI client | Your account and the agent you connect |

The open route is genuinely open. You do not need Rank-in-Maps to use this
format or recreate the approach.

If you want the supported route, the
[official Rank-in-Maps MCP connector](https://www.rank-in-maps.com/tools/learn/rank-in-maps-mcp)
connects compatible AI clients to the knowledge and tools available to your
Rank-in-Maps account. Access depends on your account and the tools currently
enabled; your MCP client's tool list is the source of truth.

MCP and OKF are not the same thing: OKF organises the knowledge, and MCP is
one way to let an AI use it. You can swap out the connector and keep the
files, which is the whole point of keeping this in plain Markdown.

## Recreate this with your own knowledge

You do not need to start with hundreds of documents. Start with ten useful
ones.

1. **Choose the source.** It might be a folder, website, database, wiki,
   spreadsheet, set of client-safe procedures, or your own notes.
2. **Split it into useful subjects.** Make each subject one Markdown file.
   Keep the title specific and the description short.
3. **Add structure.** Give each page a `type`, useful tags, and links to
   related pages. Put facts and explanation in the body.
4. **Show your evidence.** Link factual claims to the best available source.
   Record dates and limitations when the information can change.
5. **Build the map.** Add an `index.md` at the root and inside larger
   sections. The indexes help people and agents find the right page quickly.
6. **Validate and review.** Let automation find missing fields, broken links,
   and stale material. Let a human decide what is true and what gets merged.
7. **Connect it to your workflow.** Mount the folder in an AI workspace,
   import it into a documentation tool, publish it as a site, or expose
   selected search/read operations through your own MCP server.

The detailed guides are here:

- [Writing an OKF producer](docs/WRITING-A-PRODUCER.md) explains how to turn
  files, APIs, databases, wikis, or spreadsheets into a bundle.
- [Consuming an OKF bundle](docs/CONSUMING-A-BUNDLE.md) explains how an agent
  can navigate, filter, cite, and monitor it.
- [OKF condensed reference](docs/OKF-SPEC-SUMMARY.md) covers the format,
  the trust and provenance fields, and the conformance rules. It was written
  for v0.2; the [official spec](https://github.com/open-knowledge-format/open-knowledge-format)
  is the authority for v0.3.
- [Open-weight model dev notes & release timeline](docs/MODEL-DEV-NOTES.md)
  covers the v1.0 → v1.1 → v2.0 roadmap, OKF `v0.2`/`v0.3` status, benchmark
  results, and red-team findings.
- [The minimal bundle](bundles/minimal/) is the smallest working example.

Rank-in-Maps uses the same pattern at a larger scale. This public repository is
the canonical Local SEO source. Rank-in-Maps pulls a pinned, validated snapshot
rather than quietly maintaining a different copy. Its product documentation,
private operations, and customer knowledge stay outside this public
repository.

That separation matters: open knowledge should be inspectable, and private
business knowledge should stay private.

## Read this bundle

The bundle holds 324 knowledge pages across seven sections: Local SEO,
Google Business Profile, Maps, SEO, agentic search and commerce, playbooks,
and primary-source references. [`log.md`](bundles/local-seo/log.md) records
every dated change.

Start with [`bundles/local-seo/index.md`](bundles/local-seo/index.md). Choose
a section, read its index, and open only the concepts relevant to your task.

For a self-contained interactive view of the knowledge graph, run
`python tool/okf_build.py bundles/local-seo --name "Local SEO OKF"` and open
the `bundles/local-seo/viz.html` it writes. Search it, filter by type, and
follow the links between concepts. The file is generated and not committed;
the same graph is published at
[rank-in-maps.com/knowledge-graph](https://www.rank-in-maps.com/knowledge-graph).

The files can be mounted directly in an agent workspace, imported into a
documentation system, or cloned and used as ordinary Git content. No special
reader is required.

## Turn it into a training dataset

`tool/compile_okf_dataset.py` compiles any OKF v0.2 or v0.3 bundle into data
you can train or evaluate a small model on. It uses only the Python standard
library, and the same bundle and seed always give byte-identical output.

```bash
python tool/compile_okf_dataset.py bundles/local-seo --out-dir out/
```

It writes four files:

- `shards.jsonl`: each page split by heading into short sections, with the
  page's sources, trust level, status and links kept on every row.
- `sft_prompts.jsonl`: closed-book question seeds, taken only from pages that
  are `stable` and verified.
- `raft_prompts.jsonl`: open-book seeds that pair the right section with
  similar but wrong ones, plus a share with no right answer at all, so a model
  learns to say "the evidence isn't here".
- `manifest.json`: settings, counts, and a SHA-256 hash for every input file,
  so a dataset can be traced back to the exact commit it came from.

Drafts, unverified and stale pages stay out of the closed-book set unless you
ask for them. `--exclude-questions` drops anything too close to your test
questions, so a model isn't graded on what it memorised. Run
`python tool/compile_okf_dataset.py --help` for every option.

## Repository layout

```text
okf-local-seo/
├── bundles/local-seo/          # canonical Local SEO OKF bundle (333 .md files)
│   ├── index.md                # root map (okf_version: "0.3", v0.2-conformant schema)
│   ├── log.md                  # dated editorial changelog
│   ├── maintenance.md          # ownership and freshness policy
│   ├── agentic/                # AI, Maps, and commerce changes
│   ├── gbp/                    # Google Business Profile guidance
│   ├── local-seo/              # ranking and on-page concepts
│   ├── maps/                   # maps analysis and capability tiers
│   ├── playbooks/              # repeatable procedures
│   ├── references/             # evidence, provenance, and verification reports
│   └── seo/                    # core & technical SEO, Search Console, spam policies
├── bundles/minimal/            # small teaching bundle (okf_version: "0.2")
├── docs/                       # spec, producer/consumer guides, and model dev notes
└── tool/                       # dependency-free verify, build, review and dataset compiler tools
```

## Validate a change

```bash
python3 -m unittest discover -s tool -p "test_*.py"
python3 tool/okf_verify.py bundles/local-seo
python3 tool/okf_verify.py bundles/local-seo --check-urls
python3 tool/okf_build.py bundles/local-seo --name "Local SEO OKF"
```

The first command runs the tools' own tests. The second is the hard
structural and provenance gate. URL probing is a review signal because
publishers sometimes block automated requests. The last command builds the interactive graph and writes `viz.html` into the
bundle. That file is git-ignored, so there is nothing to commit; CI runs the
same build to confirm it still succeeds.

## Contribute

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md)
before proposing a change.

Every factual update must identify its source and scope. Fast-changing product
claims need a current primary source. Automation may prepare a draft
review report or pull request, but it does not decide what is true. A person must
verify and approve every claim before it is merged.

## License

MIT, see [LICENSE](LICENSE). Copyright (c) 2026 Craig Burton. Third-party
attributions are recorded in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

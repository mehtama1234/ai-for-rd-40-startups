# 20 · Edison Scientific — Autonomous AI Scientist for Bio & Chem

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#20` · `20-edison-scientific` |
| **Funding & Stage** | `$70M` Seed at `~$250M` valuation; commercial spinout from FutureHouse (nonprofit founded 2023) |
| **Domain** | Autonomous scientific research agents for biology, chemistry, drug discovery, genomics, and materials |
| **Founders & Team** | Sam Rodriques (CEO; bioengineer/physicist), Andrew White (CTO; chemistry ML pioneer, `ChemCrow`, `PaperQA`) |
| **Lead & Key Investors** | Triatomic Capital, Spark Capital, US institutional biotech investor (co-leads); Pillar VC, Susa Ventures, Jeff Dean, Dmitri Alperovitch |
| **Website / Sources** | [edisonscientific.com](https://www.edisonscientific.com); FutureHouse, arXiv (`2511.02824`, `2412.21154`, `2511.13825`), Endpoints News |
| **Public Disclosure** | Founders, `$70M` seed/valuation, `Kosmos` paper, `PaperQA`/`PaperQA3`, open-source `Aviary`, FutureHouse lineage |
| **Not Publicly Disclosed** | Enterprise pharma contracts, commercial wet-lab hit rates, proprietary `Kosmos` production weights/prompts, patent filings |

## 2. What They Do & Technical Approach

### Core Thesis & Multi-Agent Architecture
- **Campaign-Scale Discovery:** Compresses months of literature synthesis, bioinformatics analysis, and experimental planning into single autonomous `Kosmos` runs producing fully cited reports.
- **FutureHouse Spinout Lineage:** Commercializes the open-science agent stack incubated at Eric Schmidt-backed FutureHouse (`PaperQA`, `Aviary`, `LAB-Bench`) for pharma and materials customers.
- **World-Model Synchronization:** Rather than linear chat, `Kosmos` uses a **structured world model** to coordinate parallel code-executing data agents and multimodal literature agents across hundreds of rollouts.

| Stack Component | Technical Mechanism & Benchmark / Paper | Disclosure Status |
| :--- | :--- | :--- |
| **Kosmos (`arXiv:2511.02824`)** | Structured **world model** coordinating parallel data-analysis + literature agents over `100s` of rollouts (`1,000s` of papers, `10,000s` of code lines) | Architecture paper public (Nov 2025); commercial weights undisclosed |
| **PaperQA / PaperQA3** | Multimodal scientific RAG parsing text, figures, tables, patents, clinical trials; benchmarked on `LAB-Bench` & *Humanity's Last Exam* | Core `PaperQA` open ecosystem; `PaperQA3` powers `Kosmos` |
| **Aviary (`arXiv:2412.21154`)** | Open-source *Language Decision Processes* (LDP) gymnasium for DNA cloning, protein stability, and lit tasks | Open-source repo & paper public; commercial RL checkpoints private |
| **Independent Audits** | Radiation biology evaluation (`arXiv:2511.13825`, Nusrat & Nusrat) & CTO's *ChemCrow* lineage | Highlights strong synthesis speed + edge-case verification needs |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Edison Scientific Advantage | What It Takes to Build / Replicate |
| :--- | :--- | :--- |
| **Data & Literature Corpus** | Deep multimodal ingestion across PDFs, figures, tables, patents, and trial registries | High-accuracy OCR/figure/table parsers + full-text publisher licensing |
| **Compute & Cost Curve** | `Aviary` LDP post-training distills frontier reasoning into cheaper open models | Standardized RL environments to run `100s` of parallel rollouts economically |
| **Evaluation Harness** | Co-authored `LAB-Bench` & `Aviary`; exposed to independent critique (`arXiv:2511.13825`) | Domain-specific statistical sanity gates preventing code-to-claim overreach |
| **Lab & Human Loop** | Spinout tie to Eric Schmidt-backed **FutureHouse** links AI reports to wet-lab validation | Scientist review of cited campaign dossiers + partner wet-lab assay queues |
| **Team Pedigree** | Bioengineering/spatial-omics (`Sam Rodriques`) + science-LLM pioneer (`Andrew White`) | Cross-disciplinary team fluent in both wet-lab biology and RL agent tooling |

### Key Technical Hurdles
- **Claim Over-Extrapolation:** Independent audits (`arXiv:2511.13825`) note that while `Kosmos` accelerates synthesis, automated statistical leaps between noisy datasets and biological claims still require adversarial checks.
- **Wet-Lab Throughput Bottleneck:** Converting high-volume cited computational discoveries into validated therapeutic leads depends on downstream experimental capacity.
- **Publisher & Patent Paywalls:** High-recall multimodal synthesis across chemistry and biotech requires licensed access to non-open-access journals and patent families.

### Build Requirements Checklist
- **Infra:** High-throughput multimodal PDF/figure/table parser (`PaperQA3`) + sandboxed bioinformatics execution kernels.
- **Learning Loop:** Open-weight RL/LDP post-training (`Aviary`) paired with wet-lab validation loops via FutureHouse and pharma partners.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Fit for Edison Scientific |
| :--- | :--- |
| **100 MCP Tools** | Directly supplies bioinformatics, cheminformatics, and assay tools for `Kosmos` & `Aviary` environments. |
| **40 Calculators** | Enforces deterministic math/assay/biophysics calculations inside data-analysis code rollouts. |
| **Blocking Human Approval Gate** | Mirrors the natural review gate between `Kosmos` computational reports and wet-lab execution. |
| **Citation Checks** | Aligns tightly with `PaperQA`—verifying every synthesized claim against primary literature. |
| **Offline RO-Crate Receipts** | Bundles executed scripts, analyzed datasets, and cited bibliographies into reproducible provenance crates. |

### Missing Platform Primitives Needed to Power/Serve This Startup

| Missing Primitive | Why Edison Scientific Needs It |
| :--- | :--- |
| **Shared Structured World-Model Store** | Persistent graph/state backend where parallel literature and code sub-agents read/write verified findings mid-run. |
| **Multimodal PDF / Figure / Patent Parser** | Native extraction of plots, chemical schemes, supplementary tables, and patent claims (`PaperQA3` parity). |
| **Long-Horizon Rollout Budgeter** | Orchestrates `100+` parallel rollouts with code-kernel snapshots, token budgets, and trajectory deduplication. |
| **Adversarial Claim-Audit Gate** | Automated statistical checker (per `arXiv:2511.13825`) flagging unsupported leaps from code output to narrative. |
| **LDP / RL Trajectory Exporter** | Standardized environment logging (`Aviary`-compatible) to post-train smaller specialized scientific models. |

### Integration Priority
- **Phase 1 (Immediate Drop-In):** Pair SDL-OS `citation checks`, `100 MCP tools`, and `RO-Crate receipts` with a **shared world-model store** and **multimodal figure/table parser** (`PaperQA3` parity).
- **Phase 2 (Audit & RL Loop):** Add **adversarial statistical claim audits** and **LDP trajectory export** to continuously improve rollout accuracy and cost.

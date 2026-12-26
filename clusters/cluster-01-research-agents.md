# Cluster 01 Synthesis · Autonomous Research & Hypothesis Agents

## 1. Portfolio Snapshot

| Rank | Startup | Funding | Core Bet & Stack | Primary Validation Loop |
| :--- | :--- | :--- | :--- | :--- |
| `#03` | **Discovery Loop** | `$1.2B` Seed | Closed-loop AI for ML & science (`discoveryloop.com`, PBC) | Internal ML R&D self-automation → medicine/materials/energy |
| `#04` | **Mirendil** | `$1B` Series A | Self-accelerating AI R&D (`Mirendil-Base`, `Fern` 10M-ctx, `Lor`) | `<$10M` agentic pretraining → multi-day `Lor` parallel swarms |
| `#20` | **Edison Scientific** | `$70M` Seed | Bio/chem AI scientist (`Kosmos`, `PaperQA3`, `Aviary`) | World-model loop across literature RAG + data analysis code |
| `#34` | **Asteromorph** | `$28M` Seed | Deliberate-decontextualization hypothesis engine (`Spacer`, `Nuri`) | `180k`-paper keyword graph → `Manifesting Pipeline` → `the Library` |
| `#39` | **Quadrillion** | `$18.5M` Seed | Live-notebook autoresearch (`Qualia`, `QualsBench`, `PostTrainBench`) | Stateful Jupyter kernels → branch scaling/pruning over days/weeks |

## 2. Shared State of the Art (SOTA), Papers & Patents

- **Two Converging Archetypes — "Recursive AI-on-AI" vs. "Literature + Domain Science":** Mega-funded labs (`Discovery Loop` `$1.2B`, `Mirendil` `$1B` Series A) target ML/compute self-acceleration first (using AI agents to train/optimize AI and infra before wet-lab expansion), while domain-focused entrants (`Edison`, `Asteromorph`, `Quadrillion`) target immediate scientific/quant workflows via structured literature synthesis, keyword-graph ideation, and stateful notebooks.
- **From Chat Copilots to Long-Horizon Multi-Agent Loops:** All 5 replace single-turn prompting with multi-day parallel rollouts grounded in execution state—whether `Lor`'s hundreds of parallel compute-provisioning agents, `Kosmos`'s structured world model coordinating data + literature sub-agents (`arXiv:2511.02824`), or `Qualia`'s live Jupyter kernel inspection.
- **Key Public Papers & Benchmarks (vs. Stealth):**
  - **Edison Scientific / FutureHouse:** *Kosmos* (`arXiv:2511.02824`), *Aviary* LDP gymnasium (`arXiv:2412.21154`), `PaperQA3` (`LAB-Bench` / *Humanity's Last Exam*), plus independent radiation-biology audit (`arXiv:2511.13825`).
  - **Asteromorph:** *Spacer: Towards Engineered Scientific Inspiration* (`arXiv:2508.17661` — `0.737` AUROC on `Nuri` impact classification; `>85%` concept reconstruction soundness).
  - **Quadrillion:** `QualsBench` (`160` zero-starter-code tasks) and `PostTrainBench` (`10h` single-H100 post-training).
  - **Patents & Disclosure Split:** None of the 5 showcase standalone corporate patent portfolios as their primary moat yet; `Discovery Loop` and `Mirendil` keep weights, harnesses, and architectures tightly undisclosed, whereas `Edison`, `Asteromorph`, and `Quadrillion` publish benchmarks/preprints to establish scientific credibility.

## 3. Common Platform Needs & SDL-OS (`ai-for-sciences-gh`) Gap Analysis

**What SDL-OS Already Covers:** `100` domain MCP tools and `40` deterministic calculators (giving agents grounded bio/chem/physics actions), automated citation checks (critical for `Kosmos` and `Spacer` synthesis), blocking human approval gates (protecting costly/risky commits), and offline **RO-Crate** provenance receipts.

**Top Shared Platform Gaps Across Cluster 01:**
1. **Long-Horizon Parallel Tree Orchestration & Compute Budgeting:** All 5 run `10s–1,000s` of multi-day speculative branches (`Discovery Loop`, `Lor`, `Kosmos`, `Qualia`). SDL-OS needs stateful DAG/tree scheduling, dynamic GPU/cloud provisioning, early-stopping branch pruning, and per-campaign compute/token budget caps.
2. **Persistent Cross-Cycle World Models & Stateful Kernels:** Current SDL-OS tool calls and RO-Crate receipts are mostly per-run/stateless. Cluster 01 requires shared hypothesis/dead-end memory graphs (`Kosmos`, `the Library`), `10M`-token artifact streaming (`Fern`), and live stateful Jupyter kernel inspection (`Qualia`).
3. **Tiered Autonomy & Ground-Truth Verifier Gates:** A binary blocking human gate stalls autonomous loops. SDL-OS needs programmable non-LLM verifiers (test suites, statistical anti-overfitting/leakage checks, multimodal figure/claim audits per `arXiv:2511.13825`) that auto-approve safe iterations and escalate only on budget, safety, or physical wet-lab dispatch.

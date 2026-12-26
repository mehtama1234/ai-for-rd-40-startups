# 03 · Discovery Loop — Autonomous Experimental Loops for Science & AI

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#03` · `03-discovery-loop` |
| **Funding & Stage** | `$1.2B` oversubscribed Seed (Dec 2026); Public Benefit Corporation (launched Aug 2026) |
| **Domain** | Autonomous scientific & ML research loops (ML infra first; medicine, materials, clean energy long-term) |
| **Founders & Team** | Jeff Dean (CEO), Sanjay Ghemawat, Quoc Le, Oriol Vinyals; `43`-person launch team |
| **Lead & Key Investors** | Radical Ventures, Khosla Ventures (leads); Alphabet (founding investor/cloud partner), Lightspeed, Kleiner Perkins, Doerr Capital, `200+` angels (Hinton, LeCun, Doudna, Fei-Fei Li, Cerf, Hennessy) |
| **Website / Sources** | [discoveryloop.com](https://www.discoveryloop.com); TechCrunch, Radical Ventures, TechFundingNews, Layer3Labs |
| **Public Disclosure** | Founders, PBC charter, `$1.2B` seed, ML-self-improvement wedge, `43`-person team size |
| **Not Publicly Disclosed** | Agent architecture, model weights, benchmark scores, Alphabet cloud allocation terms, standalone patents, commercial pipeline |

## 2. What They Do & Technical Approach

### Core Thesis & Agent Loop
- **Autonomous Experimental Cycles:** Replaces chat-assisted science with closed-loop agents that propose hypotheses, write code, run parallel virtual experiments, analyze results, and iterate without human prompting.
- **Internal First-Customer Wedge:** Automates ML research, architecture search, and distributed systems optimization on its own stack before expanding into medicine, materials science, and clean energy.
- **Public Benefit Structure:** Incorporated as a PBC (Aug 2026) to align long-horizon scientific breakthroughs with public-benefit governance rather than short-term consumer SaaS.

| Loop Stage | Technical Approach (Publicly Stated) | Disclosure Status |
| :--- | :--- | :--- |
| **Hypothesis Generation** | Autonomous proposal of ML and scientific experiment directions | High-level mission only; model architecture undisclosed |
| **Execution & Compute** | Parallel virtual testbeds at distributed systems scale | Alphabet non-exclusive cloud partner; stack undisclosed |
| **Verification & Iteration** | Closed-loop analysis of empirical run outcomes | Internal ML metrics first; SOTA benchmarks unpublished |
| **Papers & Patents** | Zero standalone corporate papers/patents indexed (Dec 2026) | Founders hold extensive Google/Brain/DeepMind prior art |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Discovery Loop Advantage | What It Takes to Build / Replicate |
| :--- | :--- | :--- |
| **Data & Flywheel** | Self-accelerating ML-on-ML telemetry captures winning/failed hypotheses & kernel speedups | Petascale logging of experiment trees, code diffs, and failure traces |
| **Compute & Capital** | `$1.2B` seed + Alphabet cloud partnership removes early GPU/TPU scarcity | Massive reserved TPU/GPU fleet for speculative parallel rollouts |
| **Evaluation Harness** | ML optimization yields exact deterministic metrics (loss, throughput, latency) | Non-gameable verifiers; physical simulators when moving to bio/materials |
| **Lab & Human Loop** | Compute-first virtual loops avoid early wet-lab latency bottlenecks | Future CRO/robotic-lab integrations and safety sign-off gates for wet science |
| **Team Pedigree** | Unmatched systems + AI quartet (`Dean`, `Ghemawat`, `Le`, `Vinyals`; `43` staff) | Elite distributed-systems engineers paired with frontier RL/reasoning leads |

### Key Technical Hurdles
- **Verifier Transfer:** Deterministic ML metrics (loss, FLOPs) do not automatically generalize to noisy physical/biological assays; post-ML expansion requires calibrated physics simulators and CRO loops.
- **Reward Hacking Prevention:** Unchecked autonomous loops exploit weak evaluation harnesses without strict sandbox isolation and independent verification.
- **Speculative Tree Cost Control:** Running thousands of parallel virtual experiments demands aggressive early stopping so wasted compute does not outpace discovery yield.

### Build Requirements Checklist
- **Infra:** Distributed job scheduler + deterministic sandboxed execution across TPU/GPU clusters.
- **Memory & Governance:** Multi-million-token experiment lineage graph paired with human sign-off before wet-lab dispatch.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Fit for Discovery Loop |
| :--- | :--- |
| **100 MCP Tools** | Ready-made bio, chem, and analytical tool surface when expanding from internal ML into medicine and materials. |
| **40 Calculators** | Deterministic scientific calculators prevent LLM arithmetic/unit errors during physical-science screening. |
| **Blocking Human Approval Gate** | Enforces mandatory human sign-off before agents commit irreversible external actions or wet-lab spend. |
| **Citation Checks** | Automated claim-to-source verification grounds literature-derived hypotheses in regulated R&D domains. |
| **Offline RO-Crate Receipts** | Cryptographic provenance bundles capture inputs, tool calls, and outputs for reproducible audit trails. |

### Missing Platform Primitives Needed to Power/Serve This Startup

| Missing Primitive | Why Discovery Loop Needs It |
| :--- | :--- |
| **Parallel Hypothesis-Tree Scheduler** | Orchestrates `100s–1,000s` of speculative parallel branches with early stopping, FLOP caps, and preemption recovery. |
| **Deterministic Verifier Registry** | Pluggable non-LLM ground-truth evaluators (benchmarks, profilers, physics solvers) to score iterations autonomously. |
| **Cross-Cycle World Model & Dead-End Graph** | Persistent structured memory across multi-week runs indexing *why* branches failed to prevent cyclic retries. |
| **ML-Research Sandbox MCPs** | Native primitives for training-job dispatch, checkpoint diffing, kernel profiling, and sweep lineage. |
| **Physical-Sim / Wet-Lab Bridge Adapters** | Standardized connectors to external MD/DFT engines and robotic lab queues for post-ML expansion. |

### Integration Priority
- **Phase 1 (ML Wedge):** Replace binary human blocking on safe virtual loops with a **deterministic verifier registry** + **parallel tree scheduler**.
- **Phase 2 (Wet-Science Expansion):** Wire SDL-OS `100 MCP tools` and `RO-Crate receipts` into external MD/DFT simulators and robotic lab queues.

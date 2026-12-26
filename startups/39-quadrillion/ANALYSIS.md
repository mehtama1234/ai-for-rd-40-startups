# 39 · Quadrillion — Long-Horizon Autoresearch in Live Notebooks

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#39` · `39-quadrillion` |
| **Funding & Stage** | `$18.5M` Seed (NYC; founded 2025) |
| **Domain** | Autonomous computational research agents ("autoresearch") for ML, quant finance, weather, and science |
| **Founders & Team** | Ethan A. "E" Chi (Founder & CEO; ex-Hudson River Trading, Google Research, Stanford); ex-DeepMind, Citadel, HRT team |
| **Lead & Key Investors** | Audacious Ventures, Conviction (co-leads); Bloomberg Beta, ex/ante; angels Wes McKinney (`pandas`), Tristan Handy, Akshay Kothari |
| **Website / Sources** | [quadrillion.ai](https://www.quadrillion.ai); Dealroom, alphaXiv, PostTrainBench (`posttrainbench.com`), YC/TechFront360 |
| **Public Disclosure** | Founder, `$18.5M` seed & investors, `Qualia` notebook platform, `QualsBench` (`160` tasks), `PostTrainBench` results |
| **Not Publicly Disclosed** | Proprietary scheduler/pruning internals, enterprise ARR/customer list, standalone corporate patent filings |

## 2. What They Do & Technical Approach

### Core Thesis & Execution Loop
- **Autoresearch Workbench:** Gives individual scientists and quants the output of an entire research group via `Qualia` agents operating inside live notebooks over days or weeks.
- **Kernel-Grounded Iteration:** Instead of guessing over static text, `Qualia` cleans data, establishes baselines, inspects live kernel variables, scales compute on promising branches, and kills dead ends.
- **Empirical Verticals:** Reported production/user wins across SOTA LLM kernels, weather prediction models, and quantitative trading strategies, plus `QualsBench` science tasks.

| Product / Benchmark | Technical Mechanism & Reported SOTA | Disclosure Status |
| :--- | :--- | :--- |
| **Qualia** | Jupyter-native workbench where parallel agents clean data, test baselines, scale winning compute, and kill dead ends | Commercial platform; internal scheduler private |
| **Live Kernel Grounding** | Agents read live variable values, dataframes, and errors directly from running kernels to eliminate hallucinations | Core architectural differentiator publicized |
| **QualsBench** | `160` computational research tasks (LLM post-training, life/physical sciences) *without* starter code or hand-holding | Released publicly to test autonomy under uncertainty |
| **PostTrainBench** | `10`-hour, single-H100 post-training benchmark (`AIME`, `GPQA`, `GSM8K`, `HumanEval`); `Qualia` lifted Claude Opus scores | Public benchmark (`posttrainbench.com`); no patents disclosed |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Quadrillion Advantage | What It Takes to Build / Replicate |
| :--- | :--- | :--- |
| **Data & Kernel State** | Live Jupyter kernel inspection tethers reasoning to exact executed memory rather than lossy summaries | Stateful multi-day container/kernel persistence and memory-safe variable introspection |
| **Compute & Pruning** | Automated controller scales GPUs on promising threads and kills dead ends early | Dynamic cluster autoscaler + bandit/early-stopping logic maximizing H100-hour ROI |
| **Evaluation Harness** | `QualsBench` (`160` tasks) & `PostTrainBench` prove empirical gains without starter-code crutches | Automated anti-overfitting and train/test leakage checks across noisy empirical domains |
| **Lab & Human Loop** | Familiar Jupyter UX lets scientists inspect, pause, or steer live multi-day runs anytime | Collaborative notebook diffing, checkpoint rollback, and cost-cap approvals |
| **Team Pedigree** | Quant & systems rigor (`HRT`, `Citadel`, `Google Research`, `DeepMind`) + `Wes McKinney` backing | Deep experience with noisy backtests, kernel speed, and enterprise quant/science workflows |

### Key Technical Hurdles
- **P-Hacking & Leakage Risk:** Long-horizon autonomous iteration over noisy datasets easily overfits validation metrics without strict out-of-sample isolation and multiple-testing guards.
- **State Fragility Over Weeks:** Multi-day notebook kernels suffer OOM crashes, package drift, and silent state corruption without deterministic checkpointing.
- **Enterprise IP Sensitivity:** Quant funds and biopharma teams require zero-data-retention execution inside private VPCs before trusting autonomous agents with alpha or assay data.

### Build Requirements Checklist
- **Infra:** Stateful multi-day Jupyter kernel orchestrator + dynamic H100 autoscaling and dead-end branch pruning (`Qualia`).
- **Evaluation:** No-starter-code benchmark discipline (`QualsBench`, `PostTrainBench`) paired with automated leakage/significance checks.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Fit for Quadrillion |
| :--- | :--- |
| **100 MCP Tools** | Expands `Qualia` beyond ML/quant into life-science and physical-science `QualsBench` domains. |
| **40 Calculators** | Provides deterministic scientific and statistical calculators callable inside autonomous notebook cells. |
| **Blocking Human Approval Gate** | Gates high-cost cluster scaling, production model promotion, or external data/lab commits mid-notebook. |
| **Citation Checks** | Validates literature claims when `Qualia` agents pull external papers into baseline modeling. |
| **Offline RO-Crate Receipts** | Exports full notebook cells, kernel snapshots, datasets, and package locks into auditable offline crates. |

### Missing Platform Primitives Needed to Power/Serve This Startup

| Missing Primitive | Why Quadrillion Needs It |
| :--- | :--- |
| **Live Stateful Kernel / Jupyter MCP** | Persistent kernel bridge inspecting live variables, dataframe schemas, GPU memory, and cell outputs. |
| **Dynamic GPU Autoscaler & Pruner** | Native scheduler primitives promoting winning branches to multi-GPU nodes and killing stalled runs. |
| **Anti-Overfitting & Leakage Guards** | Automated validation gates enforcing train/test isolation, multiple-testing correction, and OOS checks. |
| **Multi-Day Checkpoint & Resume Engine** | Durable execution state and cost/time telemetry across `10-hour` to `multi-week` campaigns. |
| **Enterprise VPC / Quant IP Isolation** | Zero-retention, air-gapped sandboxes for sensitive hedge-fund and biopharma proprietary datasets. |

### Integration Priority
- **Phase 1 (Notebook Execution):** Expose a **stateful Jupyter kernel MCP** + **anti-overfitting leakage guards** so `Qualia` can invoke SDL-OS's `100 MCP tools` and `40 calculators` safely in science runs.
- **Phase 2 (Scale & Enterprise):** Add **multi-day kernel checkpointing**, **dynamic GPU branch pruning**, and **zero-retention VPC sandboxes**.

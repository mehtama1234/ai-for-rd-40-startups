# 28 — Inherent (Inherent Labs)

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank / Slug** | `#28` / `28-inherent` |
| **Funding & Structure** | **$50M Seed** (Public Benefit Corporation) |
| **Investors** | Index Ventures & Radical Ventures (co-leads), Nvidia NVentures, Matt Clifford |
| **Domain** | Autonomous "AI-native science" research lab: self-improving RL agents for open-ended discovery in biology, chemistry, and ML |
| **Founders & HQ** | Tantum Collins, Edward Hughes, Louis Kirsch (ex-Google DeepMind) & Kaloyan Aleksiev (CTO, ex-Reka AI/Microsoft) · London, UK |
| **Website / Sources** | https://inherentlabs.ai · arXiv *"Training AI Scientists to Replicate Research"* (Aug 2026), *Replica* benchmark |

## 2. What They Do & Technical Approach

Inherent develops self-improving AI scientist agents built for open-ended scientific discovery—formulating hypotheses, writing and executing experimental code, replicating results, and iterating autonomously rather than answering static prompts.

### Agents, Papers & SOTA Benchmarks
- **Faraday (27B):** Flagship "AI Scientist" agent post-trained from an open **Qwen 27B** base model via **long-horizon reinforcement learning (RL)**.
- **Agentic Tool Loop:** Faraday directs coding sub-agents as tools to formulate hypotheses, write/debug code, execute simulations, and verify plots.
- **Replica Benchmark & Paper:** *"Training AI Scientists to Replicate Research"* (Damon Falck et al., Aug 2026, arXiv).
- **Task Structure:** Defines **310 figure-replication tasks** across **100 ML and AI-for-science papers** where agents must reproduce a redacted target figure from text methods under a capped compute budget.
- **SOTA Result:** Inherent reports the 27B RL-tuned **Faraday** agent outperformed frontier general-purpose models (e.g., Claude Opus 4.8, OpenAI GPT-5.5) on held-out paper-replication tasks via more principled experimental iteration.

### Public vs. Undisclosed

| Dimension | Publicly Disclosed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models & RL** | Faraday 27B on Qwen base + long-horizon RL directing coding tools | Exact RL reward-shaping algorithms, training trajectories, curriculum schedules |
| **Benchmarks** | *Replica* (310 tasks / 100 papers) design & headline eval comparisons | Private evaluation splits for wet-lab biology and chemistry domains |
| **DFT / MD & Wet Lab** | Currently centered on in-silico computational replication via code execution | Future automated wet-lab/chemistry instrumentation plans and partner labs |
| **ELN / LIMS & Patents** | Research-lab PBC model; not an ELN/LIMS SaaS vendor | No public patents disclosed; proprietary agent weights and RL infra |

## 3. Competitive Moat & What It Takes to Build It

### Core Defensibility
- **Verifiable Scientific RL Environment:** Turning 100+ published papers into programmatic figure-replication tasks (*Replica*) creates an objective, scalable reward signal without expensive human preference labeling.
- **Small-Model RL Economics:** Showing a 27B specialist beats giant frontier models dramatically lowers inference cost per multi-step hypothesis rollout.
- **DeepMind Open-Endedness Pedigree:** Founding researchers bring core multi-agent RL and open-ended learning expertise directly from Google DeepMind.

### What It Takes to Build a Competing Stack
- **Verifiable Experiment Corpus:** Hundreds of containerized, deterministic paper and simulation environments with automated figure/metric verifiers.
- **Long-Horizon RL Infrastructure:** Multi-turn code-execution sandboxes with strict compute-budget enforcement and trajectory replay.
- **Sim-to-Wet-Lab Bridge:** Extending clean computational replication (ML/code) to noisy chemistry/biology simulations and physical assays.
- **Failure & Negative-Result Memory:** Persistent structured logs so agents avoid repeating falsified experimental branches.
- **Compute-Efficient Post-Training:** Curated open-weight RL recipes keeping per-rollout inference viable across thousands of iterations.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Materials & Electrolyte Domain:** Provides concrete domain tasks where hypothesis-driven experimentation matters.
- **40 Deterministic Calculators:** High-value deterministic tools that can immediately serve as verifiable RL/agent action primitives.
- **Benchling / LIMS Exports & Postgres RLS:** Ready persistence and multi-tenant isolation for tracking structured experiment records.

### Missing Platform Primitives

| Primitive | Priority | Gap Description |
| :--- | :--- | :--- |
| **Ephemeral Compute Sandbox** | **P0** | Budget-capped container runner for autonomous agent code, simulation, and plotting |
| **Calculator & Dataset RL Gym** | **P0** | Wrap SDL-OS's 40 calculators and historical runs into deterministic pass/fail eval tasks |
| **Hypothesis & Falsification Ledger** | **P1** | Postgres trajectory store: hypothesis -> tool call -> stderr/artifacts -> reward/outcome |
| **Automated Result Diffing** | **P1** | Curve, spectrum, and figure similarity verifiers for closed-loop replication checks |
| **Budget-Aware Experiment Planner** | **P2** | Cost/time-bounded scheduler balancing exploration vs. wet-lab assay cost |

### Concrete SDL-OS Integration Path
- **Calculator Gym:** Expose SDL-OS's 40 deterministic calculators as standardized MCP/tool environments with unit-tested ground-truth assertions.
- **Sandboxed Execution:** Run autonomous hypothesis-testing scripts inside ephemeral, resource-capped containers with deterministic seed logging.
- **Institutional Memory:** Persist failed runs and falsified hypotheses in Postgres RLS so multi-step agents avoid redundant exploration.
- **Replication Benchmarks:** Build an internal materials/electrolyte *Replica*-style eval suite from published battery/formulation papers to grade agent quality.
- **Human-in-the-Loop Gate:** Require verifier pass + cost check before promoting agent-proposed experiments to Benchling/LIMS queues.

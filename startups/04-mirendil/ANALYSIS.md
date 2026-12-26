# 04 · Mirendil — Self-Accelerating Frontier AI R&D Neo-Lab

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#04` · `04-mirendil` |
| **Funding & Stage** | `$1B` Series A at `~$5B` val (Nov 2026); `$1.2B` total raised (incl. `$200M` Seed at `$1B` val, June 2026) |
| **Domain** | Autonomous AI R&D, self-accelerating model training, long-context coding & experiment orchestration |
| **Founders & Team** | Behnam Neyshabur (CEO; ex-Anthropic, Google/DeepMind Blueshift/Gemini), Harsh Mehta (CTO; ex-Anthropic, Google); ex-xAI/OpenAI/MIT |
| **Lead & Key Investors** | Kleiner Perkins, Clearlake Capital (Series A); a16z, Kleiner Perkins (Seed); Google, Nvidia, Battery, Doerr Capital, Pear VC, S32, M13 |
| **Website / Sources** | [mirendil.com](https://www.mirendil.com); Dealroom, alphaXiv, AI Weekly, Securities.io, StartupResearcher |
| **Public Disclosure** | Founders, `$1.2B` funding/valuations, `Mirendil-Base` (`<$10M` / `3.5 mo`), `Fern 0.1` (`10M` context), `Lor` beta |
| **Not Publicly Disclosed** | Model weights & exact architectures, standardized benchmark scorecards, `Lor` pricing, patents, enterprise customer list |

## 2. What They Do & Technical Approach

### Core Thesis & Neo-Lab Stack
- **Democratizing Frontier R&D:** Extracts the internal AI-research automation tooling previously hoarded inside mega-labs and packages it for universities, hospitals, and scientific teams.
- **Agentic Pretraining Proof:** Demonstrated end-to-end model efficiency by having `1` human researcher working alongside AI agents pretrain `Mirendil-Base` from scratch in `3.5 months` for `<$10M` compute.
- **Multi-Day Swarm Execution:** `Lor` coordinates hundreds of parallel agents across machines to write code, provision GPUs, run continuous experiments, and recover from failures over multi-day horizons.

| Component | Technical Mechanism & SOTA Claim | Disclosure Status |
| :--- | :--- | :--- |
| **Mirendil-Base** | Foundational model pretrained from scratch in `3.5 months` on `<$10M` compute by `1` researcher + agents | Milestone public; weights & training recipe undisclosed |
| **Fern (`Fern 0.1`)** | Post-trained coding/research model supporting **10M-token context** (`~23 MB` code / `~500k` lines) | Announced on `mirendil.com`; eval tables undisclosed |
| **Lor** | Multi-agent workbench running `100s` of parallel agents across machines for multi-day experiments | Private beta; internal scheduler & pricing undisclosed |
| **Papers & Patents** | No peer-reviewed Mirendil corporate papers or granted patents publicly indexed yet | CEO co-invented `SAM`; CTO built Anthropic's v1 research platform |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Mirendil Advantage | What It Takes to Build / Replicate |
| :--- | :--- | :--- |
| **Data & Trajectory Flywheel** | `Lor` multi-day runs capture dense code-edit, GPU-recovery, and experiment-iteration traces | High-volume long-horizon RL/trajectory logging across distributed repos |
| **Compute & Capital** | `$1.2B` raised in `5` months backed by both **Google** and **Nvidia** + `<$10M` pretrain efficiency | Multi-cloud GPU provisioning and ultra-long-context KV-cache infra |
| **Evaluation Harness** | Validated internally by pretraining `Mirendil-Base` with AI agents | External academic/hospital deployments require domain-verified bio/clinical evals |
| **Lab & Human Loop** | Supervisory human-on-the-loop model: `1` researcher steers `100s` of parallel `Lor` workers | Resilient failure recovery and budget guardrails; no wet-lab robotics yet |
| **Team Pedigree** | Productizes internal research-automation tooling from Anthropic, DeepMind Blueshift, xAI, OpenAI | Rare overlap of frontier pretraining leads and distributed agent-platform architects |

### Key Technical Hurdles
- **Long-Context Coherence & Latency:** Sustaining high reasoning precision across `10M`-token (`23 MB`) repositories without attention degradation or prohibitive KV-cache inference cost.
- **Academic & Clinical Compliance:** Serving external hospitals and universities requires strict tenant isolation, IRB/HIPAA data boundaries, and auditable provenance.
- **Multi-Day Failure Recovery:** Parallel agent swarms running across days on distributed machines must survive preemption, dependency drift, and deadlocked jobs autonomously.

### Build Requirements Checklist
- **Infra:** Ultra-long-context distributed inference + resilient multi-machine GPU provisioning (`Lor`).
- **Domain Bridge:** Standardized biomedical/scientific benchmarks so `Fern` generalizes beyond coding and ML pretraining.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Fit for Mirendil |
| :--- | :--- |
| **100 MCP Tools** | Equips `Lor` agents serving universities and hospitals with grounded bio, chem, and clinical-data actions. |
| **40 Calculators** | Provides deterministic quantitative checks so `Fern` agents avoid arithmetic drift in `10M`-token chains. |
| **Blocking Human Approval Gate** | Enforces human sign-off before `Lor` workers commit high-spend cluster jobs or clinical/lab dispatches. |
| **Citation Checks** | Anchors massive `10M`-token literature and repository syntheses in verified primary publications. |
| **Offline RO-Crate Receipts** | Packages multi-day agent artifacts and parameters into auditable academic/hospital compliance bundles. |

### Missing Platform Primitives Needed to Power/Serve This Startup

| Missing Primitive | Why Mirendil Needs It |
| :--- | :--- |
| **10M-Token Artifact & Context Streaming** | Current MCP payloads assume compact JSON/files; needs chunked, indexed streaming for `23 MB+` repos/logs. |
| **Multi-Day Distributed Compute Orchestrator** | Native GPU/Slurm/cloud provisioning, worker heartbeats, and preemption recovery across `100s` of parallel agents. |
| **Tiered Autonomy Policy Engine** | Auto-approves safe sandboxed code/eval iterations while blocking only on budget caps or external lab dispatch. |
| **Live Swarm Observability & Diff Telemetry** | Real-time dashboards tracking training curves, GPU utilization, and branch divergence across `Lor` swarms. |
| **Academic / Hospital IRB & HIPAA Isolation** | Tenant-level air-gapped sandboxing for external university and hospital scientific deployments. |

### Integration Priority
- **Phase 1 (Swarm Autonomy):** Add **tiered autonomy policies** and **multi-day compute heartbeats** so `100s` of `Lor` agents can call SDL-OS tools without per-step human blocking.
- **Phase 2 (Hospital/University Delivery):** Add **chunked `10M`-token context streaming** and **IRB/HIPAA sandbox isolation** atop offline `RO-Crate` receipts.

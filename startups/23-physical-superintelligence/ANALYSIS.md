# 23 — Physical Superintelligence (PSI)

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#23` · `23-physical-superintelligence` |
| **Funding & Stage** | $58M Seed (Sept 2026, led by Breakthrough Energy Ventures) |
| **Backers** | Breakthrough Energy Ventures, Dragon Global, Robot Ventures, Susa, SV Angel, Valkyrie, Variant, AI lab scouts |
| **Domain** | AI physicists, autonomous physics research campaigns & multiphysics infrastructure optimization |
| **Founders & Structure** | Matt Pines (CEO), Alex Klokus (Pres), Dr. Alex Wissner-Gross (Chief Scientist), Dr. Alessandro Morari (CTO); PBC |
| **Website / Sources** | [psi.inc](https://psi.inc) · GitHub (`Get Physics Done`), PRNewswire, MGMT Boston, DataCentre Magazine |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Core Platform** | **Emmy** (virtual physicists: sovereign reasoning engine + curated physics simulation library + **Autonomous Campaigns**) | Proprietary Emmy reasoning model weights, internal campaign orchestration code, and simulation library contents |
| **Open-Source Tooling** | **Get Physics Done (GPD)** on GitHub: agentic physicist scoping problems, planning derivations, checking physical constraints | Exact benchmark pass rates of GPD vs. closed Emmy campaigns |
| **Formal & Theoretical Proof** | Solved 18-year-old **Aaronson-Ambainis conjecture** (with an unreleased Anthropic model), verified in **Lean** | Full internal prompt/search scaffolding used to drive the Anthropic-backed Lean proof |
| **Commercial Proving Grounds** | Terrestrial & orbital AI data center multiphysics optimization (power/cooling/compute/networking); **Fermi Explorer** Alpha Centauri mission partner | Commercial customer contracts, data center deployment metrics, and patent filings |

### Architecture, AI Physicists & SOTA Status
- **Autonomous Campaigns (`Emmy`):** Decomposes complex physical engineering or theoretical problems into trees of verifiable hypotheses, executing multi-step analytical derivations, numerical simulations, and formal checks in parallel.
- **Physical Ground-Truth Loop (`GPD`):** *Get Physics Done* enforces conservation laws, dimensional consistency, limiting cases, and numerical cross-checks as an unforgeable grading rubric—treating nature/mathematics rather than human consensus as the verifier.
- **Public Papers / Patents / SOTA:** Demonstrated SOTA AI-assisted mathematical physics via the **Lean-verified proof of the Aaronson-Ambainis conjecture** (quantum query complexity / low-degree polynomials). No issued corporate patents publicly disclosed as of Sept 2026 launch; open-sourced **GPD** on GitHub.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Verification-First Physics Loop** | Combines Lean formal proofs with multi-physics numerical sims so hypotheses fail fast against conservation/theorem gates. |
| **High-Value Commercial Wedge** | Monetizes AI data center thermal/power/compute co-design while funding long-horizon "physics takeoff" R&D. |
| **Elite Founding & Investor Network** | Breakthrough Energy Ventures + Wissner-Gross/Morari + AI lab scouts provide capital, compute access, and frontier model ties. |
| **Public Benefit Charter & Open Wedge** | Open-source **GPD** builds physicist mindshare while closed **Emmy** captures enterprise multiphysics campaigns. |

### What It Takes to Build It
- **Sovereign Reasoning + Derivation Engine:** Long-horizon tree search uniting symbolic algebra, PDE/ODE discretization, and Lean 4 formal verification.
- **Curated Multiphysics Solver Suite:** Coupled thermal, fluid, electromagnetic, power, and orbital mechanics simulators behind uniform APIs.
- **Automated Sanity & Limiting-Case Oracles:** Programmatic checks for dimensional analysis, symmetry/Noether invariants, energy conservation, and asymptotic limits.
- **Campaign Memory & Falsification:** Persistent hypothesis-tree state pruning refuted branches and prioritizing maximally informative simulations.
- **Multi-Scale Physics Connectors:** Linking quantum/material constraints up to facility-scale thermal, power, and orbital system models.
- **Model-Agnostic Frontier Routing:** Orchestrating external frontier reasoning models alongside domain-specific physics simulators and formal verifiers.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Autonomous Campaigns** | `sdl_campaign_os`, `sdl_scientist_swarm`, and `sdl_hypothesis_falsifier` run falsification-driven loops | Persistent **multi-month physics hypothesis trees** coupling analytical symbolic derivation with multiphysics sim campaigns |
| **Symbolic & Formal Checks** | `formalgen_verifier_v90.py` (unit/range contracts) & `sciml_pde.py` (1D conservation/Fourier checks) | Symbolic CAS derivation checks (Noether symmetries, asymptotic limits) + live **Lean 4** kernel proof execution |
| **Coupled Multiphysics** | `astrophysics.py`, `quantum.py`, `climate.py`, and `analog_circuits.py` cover isolated domain benchmarks | **Coupled thermal-power-compute-cooling** multiphysics solvers for terrestrial/orbital AI data centers |
| **Governance & Receipts** | `sdl_reproducibility_ledger` & `sdl_sovereign_governance` emit JCS-hashed RO-Crate receipts | Unifying derivation transcripts, solver inputs, and Lean proof certificates inside one campaign-level provenance graph |

### Summary Assessment
- **Already Strong:** PSI's *Autonomous Campaigns* and *ground-truth falsification* thesis directly mirror SDL-OS's `sdl_campaign_os`, `sdl_hypothesis_falsifier`, and `CONJECTURE_VERIFY_BENCH` architecture.
- **Primary Gaps:** SDL-OS lacks **coupled multiphysics data-center/orbital simulation packs**, **symbolic symmetry/limiting-case derivation verifiers**, and **live Lean 4 execution** (currently stubbed contracts).

### Priority SDL-OS Extensions for PSI-Class Workflows
- **GPD Constraint Oracle:** Integrate dimensional analysis, Noether symmetry, and asymptotic limiting-case checks into `sdl_verifier_suite`.
- **Live Lean 4 Proof Gate:** Replace stubbed Lean 4 contract generation in `formalgen_verifier_v90.py` with live kernel verification for theoretical derivations.
- **Data-Center Multiphysics Pack:** Add coupled thermal-cooling-power-compute optimization problems under `sdl_registry/domains/`.
- **Orbital & Mission Trajectory Pack:** Extend `astrophysics.py` with coupled radiative-thermal and orbital trajectory budget constraints.
- **Symbolic CAS Pipeline:** Add SymPy/Julia-CAS equivalence and perturbation-expansion verifiers alongside numerical PDE solvers.
- **Persistent Hypothesis Trees:** Upgrade `sdl_campaign_os` to maintain branching derivation-plus-simulation DAGs across multi-week campaigns.
- **Unified Campaign Receipts:** Link symbolic derivation steps, solver binaries, and Lean `.olean` hashes inside `sdl_reproducibility_ledger`.
- **Frontier Model Routing:** Add multi-provider reasoning dispatch with formal-verifier gating in `sdl_foundation_lab_router`.
- **Counterexample Auto-Falsifier:** Trigger fast numerical stress tests on candidate analytical conjectures before expensive Lean formalization.
- **Energy & Thermal Guardrails:** Enforce data-center PUE, thermal-margin, and radiative-cooling bounds as pre-flight FormalGen contracts.
- **Sovereign Audit Ledger:** Record complete PBC campaign lineage—prompts, derivations, solver runs, and Lean proofs—for external review.

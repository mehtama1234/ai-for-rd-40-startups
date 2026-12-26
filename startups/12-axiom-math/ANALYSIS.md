# 12 — Axiom Math

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#12` · `12-axiom-math` |
| **Funding & Stage** | $200M Series A (Menlo Ventures) following $64M Seed (B Capital, Greycroft, Madrona) |
| **Implied Valuation** | $1.6B (Series A) · up from $300M (Seed) |
| **Domain** | Formal proof models, Lean 4 automated theorem proving & "Verified AI" |
| **Founders & Key Team** | Carina Hong (Founder & CEO); Ken Ono, ex-Meta FAIR researchers |
| **Website / Sources** | [axiommath.ai](https://www.axiommath.ai) · arXiv (AXLE), Latent Space, Forbes, Dealroom |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Core Systems** | **AxiomProver** (multi-agent Lean 4 theorem prover) + **AXLE** (open-sourced Axiom Lean Engine cloud API) | Base model architectures, parameter counts, and proprietary RL training mixtures |
| **Benchmarks & Milestones** | **12/12 (120/120)** on Putnam 2025 fully verified in Lean 4 kernel (0 `sorry`); prime gap 246 bound & *Stacks Project* formalizations | Held-out internal evaluation suites on proprietary software/hardware verification tasks |
| **Verification Runtime** | Parallel Lean 4 + Mathlib compilation, metadata extraction, and binary kernel verification via **AXLE** | Internal cloud cluster scaling, compute spend per proof, and agent search budgets |
| **Commercialization** | Targeting formal verification for math, cryptography, physics, and critical software | Enterprise customer contracts, pricing, and pending patent filings |

### Architecture, Formal Proving & SOTA Status
- **Multi-Agent Prover Ensemble (`AxiomProver`):** Coordinates specialized agents for tactical proof search, subgoal decomposition, auxiliary lemma discovery, and automated proof repair directly against **Lean 4** and **Mathlib**.
- **AXLE Infrastructure:** Open-sourced cloud execution backend handling millions of parallel Lean 4 compilation requests, proof-state inspection, and zero-`sorry` verification to supply a dense, noiseless RL reward signal.
- **Public Papers / Patents / SOTA:** Technical blogs and arXiv documentation covering **AXLE** and large-scale Lean 4 formalizations (e.g., algebraic geometry *Stacks Project* and Maynard/Polymath8b 246 prime-gap bound). Putnam 2025 **12/12 kernel-verified score** (8 within competition window, 4 shortly after) sets a public SOTA for machine-checked competition and research math; no issued corporate patents publicly surfaced.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Kernel-Verified RL Flywheel** | Lean 4's deterministic binary kernel eliminates hallucination, enabling unbounded synthetic self-play without human labels. |
| **AXLE Cloud Compiler Infra** | High-throughput parallel Lean 4 / Mathlib server infrastructure turns formal compilation latency from bottleneck into RL throughput. |
| **Elite Math + FAIR Talent** | Carina Hong, Ken Ono, and ex-FAIR researchers bridge deep research math (number theory/algebraic geometry) with LLM RL. |
| **Massive Capital Cushion** | $264M total raised ($1.6B valuation) funds long-horizon formalization corpora and search-time compute scaling. |

### What It Takes to Build It
- **Distributed Proof Sandbox:** Stateless, low-latency Lean 4 / Mathlib worker pools (`AXLE`-class) supporting millions of tactic rollouts/day.
- **Autoformalization Pipelines:** High-accuracy translators mapping informal LaTeX/natural-language specs into well-typed Lean 4 theorems without semantic drift.
- **Hierarchical Search & Lemma Retrieval:** Multi-agent MCTS/tree-search planners coupled with semantic premise selection over Mathlib.
- **Zero-`sorry` Hygiene Gates:** Automated axiom-footprint auditors rejecting hidden `sorryAx`, unsound axioms, or vacuous hypotheses.
- **Long-Horizon Formal Corpora:** Large-scale formalization pipelines (e.g., *Stacks Project*) generating curated tactic/lemma training pairs.
- **Enterprise Domain Libraries:** Translating pure-math proving into cryptography, smart-contract, compiler, and physical-invariant verification specs.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Formal Contracts** | `formalgen_verifier_v90.py` emits Lean 4-style unit/range mechanism contracts (`verify_mechanism_chain`) | **Actual Lean 4 kernel execution** (`frontier_router.py` explicitly notes *"Lean 4 contract, not run through proof tool"*) |
| **Hypothesis & Conjecture Loops** | `sdl_hypothesis_falsifier` & `CONJECTURE_VERIFY_BENCH` archetype in `sdl_registry` | Multi-agent tactic search, subgoal decomposition, and Mathlib premise retrieval for formal theorem synthesis |
| **RL Evaluation & Adapters** | `sdl_eval_adapters` (`grpo_trainer`) & `sdl_verifier_suite` (`rl_eval.py`) | Zero-`sorry` compiler-backed RL reward environments (`AXLE`-style parallel Lean 4 sandbox) |
| **Audit & Provenance** | `sdl_reproducibility_ledger` signs RO-Crate `.zip` bundles with JCS SHA-256 hashes | Embedding verified Lean `.olean` / proof-term certificates and Lean toolchain versions in receipts |

### Summary Assessment
- **Already Strong:** SDL-OS already models the *contract-before-execution* paradigm (`FormalGen`), `CONJECTURE_VERIFY_BENCH` task framing, GRPO RL adapters, and signed provenance ledgers.
- **Primary Gaps:** SDL-OS's FormalGen checks are **Python unit/range assertions, not real Lean 4 kernel proofs**; it has no Lean 4 / Mathlib toolchain runner, autoformalizer, or parallel tactic search sandbox.

### Priority SDL-OS Extensions for Axiom-Class Workflows
- **Live Lean 4 Kernel Runner:** Wire a real `lean4` / AXLE-compatible verifier worker into `formalgen_verifier_v90.py` to replace stubbed contract checks.
- **Axiom-Footprint Auditor:** Enforce zero-`sorry` and allowed-axiom (`propext`, `Classical.choice`, `Quot.sound`) checks on every compiled proof.
- **Mathlib Premise Index:** Embed versioned Mathlib symbol/lemma retrieval inside `sdl_common` search and agent toolchains.
- **Tactic-Level RL Environment:** Expose incremental Lean proof-state transitions and binary compiler rewards inside `sdl_eval_adapters`.
- **Autoformalization Semantic Check:** Pair informal hypothesis specs with back-translation and counterexample falsification before proving.
- **Proof-Certificate Receipts:** Bundle `.lean` sources, `.olean` hashes, and Lean toolchain pins inside `sdl_reproducibility_ledger` RO-Crates.
- **Scientific Domain Lean Specs:** Formalize dimensional analysis, ODE conservation, and stoichiometry invariants as reusable Mathlib-compatible templates.
- **Parallel Search Scheduler:** Add high-concurrency CPU/proof-worker queues in `sdl_registry` for multi-agent theorem search.
- **Putnam/Research Eval Suite:** Track formal pass@k and zero-`sorry` verification latency inside `sdl_live_benchmarks`.
- **Verifier-Gated Synthesis:** Block downstream simulation/lab execution whenever FormalGen's live Lean 4 proof obligation fails.
- **Cross-Project Dependency Cache:** Cache compiled Mathlib `.olean` artifacts across workspaces to keep RL rollouts sub-second.

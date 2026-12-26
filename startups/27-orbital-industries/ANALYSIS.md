# 27 — Orbital Industries (formerly Orbital Materials)

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank / Slug** | `#27` / `27-orbital-industries` |
| **Funding** | **$50M Series B** (Plural, Nvidia NVentures, Radical, Compound, Fly); prior **$16M Series A** (Feb 2024, Radical, Toyota Ventures) |
| **Total Raised** | >$70M *(noted as $50M Series A in cluster prompt; public filings show $16M Series A + $50M Series B)* |
| **Domain** | Universal ML interatomic potentials (MLIPs) & vertically integrated hardware: **PFAS-free dielectric coolants**, modular data centers (**Orbital IT**) |
| **Founders & HQ** | Jonathan Godwin (ex-Senior Research Engineer, Google DeepMind) · London, UK & US commercial operations |
| **Website / Sources** | https://www.orbitalindustries.com · GitHub (`orbital-materials`), `arXiv:2410.22570`, `arXiv:2504.06231`, Matbench Discovery |

## 2. What They Do & Technical Approach

Originally founded as *Orbital Materials* to discover sorbents and battery/catalyst materials via AI, the company rebranded to **Orbital Industries** to vertically integrate AI-designed materials into physical products—chiefly **PFAS-free dielectric cooling fluids** and modular data centers for high-density GPU clusters.

### Universal MLIPs (`Orb` Family) & Published SOTA
- **Orb LINUS Pretraining:** Unsupervised denoising-diffusion pretraining over atomic configurations, fine-tuned on large DFT corpora (MPtrj, Alexandria, OMat24).
- **Orb-v2 (`arXiv:2410.22570`, Oct 2024):** *Orb: A Fast, Scalable Neural Network Potential* (Neumann et al.) — 3–6x faster inference than peer universal potentials with strong OOD MD stability.
- **Orb-v3 (`arXiv:2504.06231`, Apr 2025):** *Orb-v3: atomistic simulation at scale* (Rhodes et al.) — >10x latency reduction and >8x lower memory vs. baselines, showing non-equivariant/non-conservative models can excel on phonons and large-scale MD.
- **Matbench Discovery SOTA:** `Orb-v3` achieved ~**0.890** Combined Performance Score (CPS) and ~**0.911** discovery F1 across convex-hull stability, geometry optimization RMSD AUC, and phonon thermal conductivity ($\kappa_{\text{SRME}}$).
- **Commercial Products (Orbital IT):**
  - Engineers **PFAS-free dielectric cooling fluids** designed via Orb quantum/MD simulations to meet tightening environmental bans on "forever chemicals".
  - Builds off-site manufactured **modular data-center infrastructure** tailored for high-density GPU thermal management, compressing multi-year deployments to months.

### Public vs. Undisclosed

| Dimension | Publicly Disclosed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **MLIPs & Papers** | `Orb-v2` & `Orb-v3` arXiv papers, open weights/code (`orb-models`), LINUS pretraining concept | Commercial `Orb-v4` checkpoints and proprietary fluid/thermal DFT datasets |
| **Benchmarks** | Matbench Discovery scores (CPS ~0.890, F1 ~0.911) and latency/memory benchmarks | Internal coolant aging, fouling, and dielectric-breakdown test metrics |
| **Hardware & IP** | Focus on PFAS-free dielectric coolants and modular data-center systems | Exact coolant chemical compositions, filed/pending fluid patents, Orbital IT hardware specs |
| **ELN / LIMS** | Not an ELN/LIMS SaaS vendor; uses internal DFT-to-MD pipelines | Internal simulation orchestrator and hardware test-bench data store |

## 3. Competitive Moat & What It Takes to Build It

### Core Defensibility
- **MD Speed-Memory Pareto Frontier:** >10x lower latency enables nanosecond-scale NPT/NVT MD on large fluid cells to compute transport properties (thermal conductivity, viscosity, dielectric stability) unworkable with DFT or slower equivariant MLIPs.
- **Vertical Physical Capture:** Monetizing PFAS-free coolants and modular data-center hardware avoids pure software margin compression and shields formulation IP.

### What It Takes to Build a Competing Stack
- **Large-Scale DFT + Diffusion Pretraining:** OMat24/Alexandria-scale DFT trajectory corpus paired with `LINUS`-style denoising pretraining.
- **Fast MLIP Inference Kernels:** Optimized PyTorch/CUDA kernels wired into ASE/LAMMPS for transport-property MD.
- **Physical Thermal & Dielectric Test Rigs:** Closed-loop bench rigs to calibrate MD predictions against real fluid aging, fouling, and breakdown voltage.
- **Industrial Manufacturing & Deployment:** Partner or in-house fabrication to turn simulated fluid/thermal designs into certified hardware systems.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Materials & Electrolyte Domain:** Liquid-phase transport and dielectric/electrochemical stability map directly onto Orbital's fluid simulation domain.
- **40 Deterministic Calculators:** Baseline thermodynamic/molecular checks complement MD runs.
- **Benchling / LIMS Exports & Postgres RLS:** Ready to persist multi-tenant experiment records and lab exports.

### Missing Platform Primitives

| Primitive | Priority | Gap Description |
| :--- | :--- | :--- |
| **Managed GPU MLIP & MD Runner** | **P0** | Containerized ASE/LAMMPS service for `Orb-v3`/MACE relaxation and NPT/NVT MD |
| **MD Transport Calculators** | **P0** | Automated trajectory post-processing for $\kappa$, viscosity, diffusivity, dielectric constant |
| **Trajectory & Force-Field Lineage** | **P1** | `extXYZ`/trajectory storage pinned to exact MLIP checkpoints and DFT baselines |
| **Sim-to-Rig Calibration Loop** | **P1** | Ingest benchtop thermal-loop / electrochemical rig telemetry to re-calibrate surrogates |
| **Hardware BOM & Spec Export** | **P2** | Link fluid performance envelopes to system-level thermal/cooling engineering specs |

### Concrete SDL-OS Integration Path
- **MLIP Worker Tier:** Add an ASE-compatible GPU queue running open `Orb-v3` weights as a fast pre-DFT and MD engine inside SDL-OS.
- **Transport Pipeline:** Compute density, viscosity, diffusivity, and thermal conductivity from MD trajectories alongside existing 40 calculators.
- **Provenance & RLS:** Version every energy/force prediction against exact MLIP checkpoint hash and DFT reference functional in Postgres RLS.
- **Hardware Loop:** Map physical thermal/electrolyte test-rig measurements back onto candidate molecules to close the active-learning cycle.
- **Open-Source Leverage:** Adopt `orb-models` directly rather than training a custom universal MLIP from scratch.

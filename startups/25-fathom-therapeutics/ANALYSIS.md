# 25 · Fathom Therapeutics (formerly Atommap) — Quantum/MD Small Molecule Design

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#25` · `25-fathom-therapeutics` |
| **Funding & Stage** | `$55M` Series A extension (`$47M` initial Apr 2026 + `$8M` expansion); preclinical |
| **Domain** | Physics + AI small-molecule design (allosteric regulators, degraders, inhibitors) |
| **Lead Investors** | Sutter Hill Ventures (lead), Kos Biotechnology Partners, Lilly Ventures, Chemistry, Alexandria, NY Ventures |
| **Website & Sources** | [fathomtx.com](https://www.fathomtx.com); PRNewswire, Endpoints News, Dealroom, PatSnap |

### Public vs. Undisclosed

- **Publicly Verified:** Atommap-to-Fathom rebrand, `$55M` Series A extension (Apr 2026), founders (Huafeng Xu, Yujie Wu, Jesús Izaguirre), and *Microcosmos* "world model" claiming up to `10,000x` MD acceleration with QM-level accuracy.
- **Undisclosed / Proprietary:** *Microcosmos* neural-potential architecture and training dataset composition, internal therapeutic target pipeline, and specific international patent application numbers.

## 2. What They Do & Technical Approach

- **Core Thesis:** Static X-ray/cryo-EM structures miss cryptic pockets, allosteric conformational transitions, and metastable states in living cells; designing drugs for "undruggable" targets requires simulating atomic-resolution dynamics at quantum-mechanical accuracy.
- **Microcosmos Physics + AI Engine:**
  - Proprietary "world model" of drugs inside cells combining **quantum chemistry (QM)**, **molecular dynamics (MD)**, and **AI** to simulate protein motion and ligand binding.
  - Claims up to `10,000x` simulation acceleration over classical MD/FEP without sacrificing quantum-level energetic accuracy.
- **Founding Pedigree & Technical Lineage:**

| Leader | Role | Prior Computational Biophysics Pedigree |
| :--- | :--- | :--- |
| **Huafeng Xu, PhD** | CEO & Co-Founder | D.E. Shaw Research (Anton supercomputer), free-energy & binding physics |
| **Yujie Wu, PhD** | CTO & Co-Founder | Schrödinger, Roivant Discovery (computational chemistry & MD) |
| **Jesús Izaguirre, PhD** | Chief Computational Scientist | D.E. Shaw Research (Anton), Silicon Therapeutics |

- **Assays, Modalities & SOTA:**
  - Scaling an integrated "lab-in-the-loop" experimental validation team alongside external discovery partnerships.
  - Targets **allosteric regulators**, **cryptic-pocket binders**, **targeted protein degraders**, and inhibitors across dynamic, historically undruggable targets.
- **Papers & Patents:** Core *Microcosmos* algorithms remain trade secrets; scientific foundation builds on peer-reviewed Anton MD, free-energy perturbation (FEP), and neural-network potential (NNP) literature by Xu, Wu, and Izaguirre. International patent filings are emerging around dynamic metastable-state mapping and internal candidate series.

## 3. Competitive Moat & What It Takes to Build It

- **Speed-Accuracy Pareto Frontier:** Pure ML docking models fail out-of-distribution on induced fit and explicit water networks, whereas Anton-grade classical MD/FEP is compute-limited; a `10,000x`-accelerated QM+MD surrogate unlocks dynamic virtual screening at library scale.
- **Lab-in-the-Loop Calibration:** Synthesizing and testing designed analogs via SPR, ITC, HDX-MS, and biochemical assays directly calibrates predicted free-energy differences (`ΔΔG`) and cryptic-pocket occupancy.
- **Clinical & IND Path:** Must translate dynamic binding affinity into cellular target engagement, isoform selectivity, oral ADMET, and GLP toxicology to advance internal assets to IND.
### What It Takes to Build

| Stack Layer | Core Requirement | Operational Bottleneck |
| :--- | :--- | :--- |
| **QM/MD Compute** | GPU cluster for neural QM/MD rollouts & FEP orchestration | Preventing force-field drift during long-timescale conformational sampling |
| **Active Learning** | Uncertainty quantification routing high-value analogs to synthesis | Balancing exploration of cryptic pockets against med-chem synthesis budget |
| **Biophysical Kinetics** | SPR, ITC, HDX-MS, and cryo-EM orthogonal validation | Resolving slow `koff` / induced-fit kinetics rather than single-point IC50 |
| **Med-Chem & IND** | Rapid synthetic CRO/internal chemistry + ADMET/tox profiling | Translating dynamic pocket affinity into cellular efficacy & oral bioavailability |

- **Current SDL-OS Boundary:** SDL-OS covers single-point 3D strain (`sdl_3d_docking_strain`) and toy quantum energy curves (`vqe_h2_potential_curve`), but needs full MD ensemble provenance and biophysical kinetics fitters.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Capability Available Today |
| :--- | :--- |
| `sdl_3d_docking_strain` & `kras_3d_conformer_strain` | 3D conformer strain energy checks and docking-pose sanity gates. |
| `egfr_safe_closed_loop` & `sdl_multifidelity` | Closed-loop drug optimization and multifidelity simulation orchestration scaffolds. |
| `/workbench/` & `vqe_h2_potential_curve` | RDKit 2D checks, SciPy IC50 fitting, 96-well plate QC, and baseline quantum energy curve calculator. |
| `sdl_uncertainty_shift` & Governance | Out-of-distribution uncertainty hooks, human approval gates, and `.zip` signed dossiers. |

### Missing Platform Primitives

- **MD Trajectory & FEP `ΔΔG` Provenance:** First-class storage/QC of MD ensembles, cryptic-pocket persistence metrics, and alchemical FEP convergence diagnostics beyond single-point strain/VQE.
- **Biophysical Kinetics Fitters:** SPR sensorgram (`kon`/`koff`/`KD`), ITC thermogram, and HDX-MS deuterium-uptake curve fitting alongside SciPy IC50.
- **Active-Learning NNP Calibration Gate:** Automated drift detection comparing surrogate QM/MD predictions against wet-lab `ΔΔG` before committing synthesis spend.
- **Retrosynthesis-Cost Coupling:** Tighter `sdl_reaction_route_sim` integration scoring synthetic accessibility and building-block lead time during analog selection.
- **Explicit-Solvent & Water-Network QC:** Tracking displaced-water thermodynamics and protonation-state shifts inside dynamic binding pockets.

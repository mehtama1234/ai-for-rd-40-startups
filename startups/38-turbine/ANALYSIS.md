# Turbine — Cluster 4 Analysis

## 1. Snapshot
| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#38` · `38-turbine` |
| **HQ & Partners** | Budapest / London · Pharma partners: AstraZeneca, Bayer, MSD, Beiersdorf, top-10 immunology pharma |
| **Funding** | $25M Series B (Feb 2026; Interactive Venture Partners lead; Beiersdorf VC, MSD Global Health Innovation, Accel, Mercia) |
| **Domain** | Virtual cell assays (`vLab®`), simulated cell perturbations & Lab-in-the-Loop target/ADC discovery |
| **Website** | `https://turbine.ai` |
| **Primary Sources** | TR[AI]L research hub, *SCAPE* (`bioRxiv` 2026), *EFFECT* benchmark, ISMB posters, Series B press |

## 2. What They Do & Technical Approach
### Virtual Lab (`vLab®`) & Simulated Cell Perturbations
- Cloud no-code platform running millions of *in silico* virtual assays to predict post-perturbation RNA-seq and phenotypic responses across CRISPR knockdowns, single/double drug combos, antibody-drug conjugate (ADC) payloads, and microenvironmental shifts.
- Pairs foundational signaling-network and transcriptomic cell models with a **Lab-in-the-Loop** wet-lab feedback cycle that calibrates simulated pathways on proprietary perturbation assays.

### Published Methodologies & Benchmarks (TR[AI]L)
- **SCAPE** (*Sampling-Calibrated Adjustment of Perturbation Effects*, `bioRxiv` 2026):
  - Fits a linear model to downsampled control cells to rescale perturbation effects.
  - Eliminates **sampling-dependent distortions and cell-count bias** in Perturb-seq, improving cross-study comparability for virtual cell models.
- **EFFECT** (*Evaluation Framework for Predicting Efficacy of Cancer Treatment*):
  - Evaluates cancer drug sensitivity and gene essentiality using strict **cell-, gene-, and drug-exclusive holdout splits** plus automated bias detectors.
- **Pipeline & Indication Expansion**:
  - Genome-scale virtual combination screens in NSCLC and pancreatic cancer.
  - Series B extends `vLab` from oncology into **immunology** (top-10 pharma partnership) and **skin biology** (Beiersdorf VC).

### Public vs. Undisclosed
| Axis | Publicly Verified | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Methods & Benchmarks** | `SCAPE` (`bioRxiv` 2026), `EFFECT` holdout suite, `vLab` capabilities | Core `vLab` weights, signaling-graph wiring, internal wet-lab assay volumes |
| **Partnerships & Capital** | $25M Series B investors; AZ, Bayer, MSD, Beiersdorf, immunology pharma | Deal milestone/SaaS revenue breakdown and undisclosed partner target lists |
| **Patent Context** | Field relies on Perturb-seq (e.g., Broad/MIT/Harvard `US11214797B2`) | Turbine-owned patent serial numbers were not surfaced in public search results |

## 3. Competitive Moat & What It Takes to Build It
### Core Defensibility
- **Bias-Hardened Virtual Cell Engineering**: Directly solving Perturb-seq sampling bias (`SCAPE`) and split leakage (`EFFECT`) earns stronger pharma validation than uncalibrated models.
- **Dual SaaS + Co-Discovery Flywheel**: `vLab®` enterprise cloud software generates recurring usage while co-discovery partnerships calibrate models on proprietary payloads (e.g., ADCs).
- **Cross-Indication Generalization**: Reusing core signaling simulation architecture across oncology, immunology, and dermatology expands TAM efficiently.

### What It Takes to Build It
- Multi-year signaling-network curation and rigorous zero-leakage holdout benchmark engineering (`EFFECT`-class).
- Proprietary combinatorial perturbation wet-lab validation (drug pairs, ADC payloads, CRISPR screens).
- Enterprise SaaS cloud security, no-code biologist UX, and biopharma validation workflows.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)
### What SDL-OS Already Covers
- **Virtual-Cell & ADC Modules**: `sdl_single_cell_perturb` (epistasis pair screen), `sdl_adc_payload_lab`, `sdl_eval_adapters`, and `workbenches/07-perturbation-genomics`.
- **Audit, Bias & Reproducibility Gates**: `sdl_verifier_suite`, `sdl_uncertainty_shift`, `sdl_live_benchmarks`, and SHA-256 / PROV-O `.zip` receipts.
- **Two-Lab & Pharma Mesh**: PostgreSQL 16 workspace isolation (`66` tables), zero-shared-secret two-lab replication, and `sdl_multi_lab_federation`.

### Missing Platform Primitives
- **Sampling-Bias Normalization (`SCAPE`)**: `sdl_single_cell_perturb` lacks downsampled-control calibration to correct Perturb-seq cell-count and sampling distortions.
- **Exclusive Holdout & Leakage Gates (`EFFECT`)**: `sdl_eval_adapters` needs enforced cell-, gene-, and drug-exclusive holdout splitters blocking leaky models prior to wet-lab execution.
- **External SaaS Simulator Dispatch**: Lacks `vLab`-style remote cloud virtual-assay API connectors and physical combinatorial drug-pair plate automation.

| SDL-OS Priority | Gap to Close | Target Module |
| :--- | :--- | :--- |
| **P0** | Port `SCAPE`-style control calibration & `EFFECT`-style exclusive holdout gates | `sdl_single_cell_perturb` / `sdl_eval_adapters` |
| **P1** | Add remote virtual-assay API bridge & combinatorial ADC/drug-pair plate compiler | `sdl_adc_payload_lab` / `sdl_protocol_compiler` |
| **P2** | Add multi-indication immune/dermatology tissue-context benchmarks | `sdl_live_benchmarks` / `workbenches/07-perturbation-genomics` |

### Integration Verdict
- **Strength**: SDL-OS's `sdl_adc_payload_lab`, `sdl_single_cell_perturb`, and sealed benchmark architecture align tightly with Turbine's virtual-assay and combination-screening thesis.
- **Bottleneck**: Turbine's published `SCAPE` (sampling-bias correction) and `EFFECT` (leakage-free holdout splits) expose concrete pre-flight evaluation gates SDL-OS should enforce natively.

### Key References
- Turbine TR[AI]L: *SCAPE* (*Sampling-Calibrated Adjustment of Perturbation Effects*, `bioRxiv` 2026) & *EFFECT* benchmark suite (`turbine.ai`)
- Turbine $25M Series B announcement (`turbine.ai`, Feb 2026; Interactive Venture Partners, Beiersdorf VC, MSD GHI)
- Commercial `vLab®` & pharma collaboration disclosures (AstraZeneca, Bayer, MSD, immunology partner)
- Foundational Perturb-seq patent context: Broad Institute / MIT / Harvard (`US11214797B2`)

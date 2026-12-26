# Cluster 4 Synthesis: Virtual Cells, Bio Foundation Models, Oncology & Target Discovery

## 1. Portfolio Snapshot
| Rank | Startup | Funding | Core Modality & Model | Primary Bottleneck Solved |
| :--- | :--- | :--- | :--- | :--- |
| `#13` | **Basecamp Research** | $140M Series C | Biodiversity metagenomics (`BaseData`), `EDEN`, `BaseFold`, `ZymCTRL` | Public sequence saturation; *in vivo* gene insertion (`aiPGI`) |
| `#32` | **Orakl Oncology** | $34M Series A | 3D patient tumor organoids + clinical metadata (`SCOPE` / `O-Predict`) | Preclinical-to-clinical trial efficacy gap (mPFS/ORR) |
| `#35` | **Relation Therapeutics** | $26M Eq (+GSK deals) | Patient tissue single-cell multi-omics (`Osteomics`), `MORGAN` | Causal target discovery in fibrosis & osteoarthritis |
| `#36` | **Rivercell** | $25M Seed | Time-resolved multimodal single-cell interventions (`AIVC`) | Static snapshot bias; missing dynamic cell trajectories |
| `#38` | **Turbine** | $25M Series B | Signaling + Perturb-seq virtual assays (`vLab®`), `SCAPE`, `EFFECT` | Combinatorial target/ADC screens & Perturb-seq bias |

## 2. Shared SOTA, Key Papers & IP Landscape
- **SOTA Convergence — Interventional Data Factories + Lab-in-the-Loop**:
  - Across all 5 startups, scraping static public corpora (UniProt, GEO, LINCS L1000) has hit diminishing returns due to species bias, 2D cell-line artifacts, and batch/sampling distortion.
  - The cluster's shared frontier combines **proprietary physical data generation** (global biodiversity sampling, 3D patient organoid biobanks, automated time-resolved single-cell perturbation labs) with **active-learning closed loops** where model uncertainty selects the next wet-lab experiment.
- **Key Public Papers & Quantitative Benchmarks**:
  - **Basecamp Research**: `EDEN` / `aiPGI` (`bioRxiv` — 30-nt `attB` prompting for *de novo* Large Serine Recombinases across *DMD, F9, ATM*, etc.), `BaseFold`, and open-source `ZymCTRL` (`bioRxiv`).
  - **Orakl Oncology**: `SCOPE` (`medRxiv` Apr 2026 — retrospective 32-arm mCRC/mPDAC validation: mPFS $R^2=0.85$, MAE $0.82$ mo; ORR $R^2=0.71$; 7/8 arm-ranking accuracy).
  - **Relation Therapeutics**: `MORGAN` cellular foundation model (Jul 2026 GSK $110M deal) + academic `MORGaN` multi-relational graph masked-autoencoder preprints (`bioRxiv`) & `Osteomics` human bone atlas.
  - **Turbine**: `SCAPE` (`bioRxiv` 2026 — downsampled-control adjustment for Perturb-seq cell-count/sampling bias) + `EFFECT` (cell/gene/drug-exclusive holdout oncology benchmark).
  - **Rivercell**: Stealth-graduated Oct 2026 ($25M seed); **no** public papers, preprints, or patents indexed yet.
- **IP & Transparency Boundary**: Model weights, pretraining recipes, automated wet-lab SOPs, and active pharma target lists remain strictly **undisclosed** across the cohort. Foundational wet-lab Perturb-seq IP sits in academic patents (e.g., Broad/MIT/Harvard `US11214797B2`), pushing startups toward dataset, biobank, Nagoya/ABS treaty, and acquired effector IP (e.g., Basecamp's Tome LSR assets) moats.

## 3. Fit with SDL-OS (`ai-for-sciences-gh`) & Shared Platform Gaps
**What SDL-OS Already Covers**:
- **Biosecurity & Audit Gates**: `sdl_biosecurity_screening` (blocks ambiguous IUPAC DNA orders), `sdl_literature_contradiction`, `sdl_hypothesis_falsifier`, `sdl_verifier_suite`, `sdl_uncertainty_shift`, blocking human approvals, and tamper-evident SHA-256 / PROV-O `.zip` receipts.
- **Domain Prototypes & Federation**: `sdl_single_cell_perturb` (12-gene GRN epistasis screen), `sdl_adc_payload_lab`, `sdl_crispr_editing`, `sdl_cell_therapy_car`, `sdl_clinical_trials`, `workbenches/07–10`, `sdl_multi_lab_federation`, and zero-shared-secret two-lab replication.

**Top 3 Shared Platform Gaps (Missing Primitives in `ai-for-sciences-gh`)**:
1. **High-Dimensional Interventional & Bias-Hardened Assay Bridge**: Upgrade `sdl_single_cell_perturb` from a 12-gene deterministic toy model to AnnData/`.h5ad` multi-omic and time-resolved trajectory ($t_0 \rightarrow t_k$) ingestion, enforcing `SCAPE`-style sampling-bias normalization and `EFFECT`-style strict cell/gene/drug-exclusive holdout gates in `sdl_eval_adapters`.
2. **External Foundation-Model & Real Wet-Lab Instrument Connectors**: Standardized inference/active-learning dispatch adapters for external bio foundation models (`EDEN`, `MORGAN`, `vLab`, `AIVC`) paired with physical liquid-handler, 3D PDO imaging, and single-cell library-prep drivers (moving beyond today's OT-2/SiLA 2 rehearsal twins).
3. **Bio-Origin, Patient-Consent & Clinical-Translation Governance**: Machine-verifiable **Nagoya Protocol / ABS provenance ledgers** for biodiversity sequences, GDPR/patient-consent lineage for hospital PDO biobanks, and PDO-to-trial-arm (`mPFS`/`ORR`) calibration gates.

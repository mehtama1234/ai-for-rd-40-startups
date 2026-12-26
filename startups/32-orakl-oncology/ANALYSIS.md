# Orakl Oncology — Cluster 4 Analysis

## 1. Snapshot
| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#32` · `32-orakl-oncology` |
| **HQ & Spin-out** | Paris, France · Spun out of Gustave Roussy cancer campus (2023) |
| **Funding** | $34M Series A (Nov 2026; \$50M total raised) |
| **Lead & Backers** | Norrsken VC & Singular (co-leads), InfraVia, Serena, Bpifrance Patient Autonome, Verve, Speedinvest, HCVC |
| **Domain** | Patient-derived tumor organoids (PDOs), multimodal virtual patient cohorts & clinical trial response prediction |
| **Website** | `https://orakl-oncology.com` |
| **Primary Sources** | *SCOPE* `medRxiv` preprint (Apr 2026), Sanofi collaboration, *The HealthTech Signal*, *European Biotechnology* |

## 2. What They Do & Technical Approach
### Data Modalities ("Tumor Avatars")
- Living 3D **patient-derived tumor organoids (PDOs)** grown from consented clinical tumor biopsies to test anti-cancer agents directly on human tumor architecture.
- Pairs *ex vivo* wet-lab drug sensitivity screening with **multi-omic profiling** (genomics, transcriptomics, phenotypic imaging/readouts).
- Anchored to **longitudinal clinical histories** (prior regimens, staging, survival outcomes) to ground virtual cohorts in real patient trajectories.

### Models & Benchmarks (`SCOPE` / `O-Predict`)
- **SCOPE** (*Screening-to-Clinical Outcome Prediction Engine*, `medRxiv` Apr 2026) powers the commercial **O-Predict** decision platform.
- Simulates **synthetic patient profiles** matching published trial inclusion/exclusion criteria, maps them onto the PDO biobank, and fuses drug sensitivity with a clinical prognosis module.
- **Retrospective External Validation (32 treatment arms across 23 published mCRC & mPDAC trials)**:
  - Median Progression-Free Survival (**mPFS**): $R^2 = 0.85$, MAE = $0.82$ months ($r = 0.92, P < 0.001$).
  - Objective Response Rate (**ORR**): $R^2 = 0.71$, MAE = $7.3$ percentage points.
  - Head-to-Head Trial Ranking: Correctly selected superior treatment arm in **7 of 8 comparisons (88%)**.
- **Commercial & Indication Expansion**:
  - Multi-asset oncology evaluation agreement with **Sanofi**; reported commercial engagement across top global pharmas.
  - Series A funds 5x lab data scaling, expansion from mCRC and mPDAC into NSCLC and gastric cancers, US/UK teams, and target discovery.

### Public vs. Undisclosed
| Axis | Publicly Verified | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models & Validation** | *SCOPE* `medRxiv` framework & retrospective mCRC/mPDAC metrics | Prospective validation on novel targeted drugs; scoring weights & cohort code |
| **Data & Biobank** | Gustave Roussy lineage; PDO + multi-omics + clinical history stack | Total PDO biobank size, establishment success rates, exact assay panels |
| **Commercial & IP** | Sanofi multi-asset evaluation deal; Series A syndicate | Patent serial numbers, pharma partner targets, commercial contract terms |

## 3. Competitive Moat & What It Takes to Build It
### Core Defensibility
- **Hospital-Anchored Longitudinal Biobank**: Gustave Roussy spin-out access supplies consented longitudinal tissue and clinical outcomes inaccessible to software-only AI firms.
- **Cross-Scale Clinical Calibration**: `SCOPE` maps *ex vivo* 3D organoid pharmacology directly to human trial endpoints (mPFS, ORR), bypassing 2D cell-line artifacts.
- **Pharma Asset Flywheel**: Evaluating pharma oncology pipelines (e.g., Sanofi) expands proprietary drug-class response coverage across tumor genotypes.

### What It Takes to Build It
- Multi-hospital IRB/biobank networks and GDPR-compliant clinical outcome linkage.
- Standardized, high-throughput 3D PDO culture, automated liquid dispensing, and high-content imaging pipelines.
- Prospective multi-center clinical validation proving retrospective `SCOPE` accuracy holds on novel targeted mechanisms.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)
### What SDL-OS Already Covers
- **Virtual Trial & Survival Scaffolding**: `sdl_clinical_trials` (`virtual_cohort.py`, `survival_stats.py`, `adaptive_design.py`), `sdl_bench_to_bedside`, and `workbenches/08-clinical-trials`.
- **Audit, Citation & Reproducibility**: `sdl_reproducibility_ledger`, `sdl_verifier_suite`, `sdl_literature_contradiction`, blocking human approvals, and signed offline `.zip` dossiers.
- **Federation & Lab Mesh**: `sdl_multi_lab_federation` (Byzantine-robust federated QSAR), PostgreSQL 16 workspace isolation, and zero-shared-secret two-lab replication.

### Missing Platform Primitives
- **PDO-to-Trial Calibration Bridge**: No connector ingesting 3D organoid dose-response curves + multi-omics and matching synthetic trial eligibility criteria to predict mPFS/ORR.
- **Biobank Consent & Split-Leakage Guards**: Lacks GDPR/patient-consent provenance lineage and automated retrospective-vs-prospective trial leakage checks.
- **Organoid Robotics Drivers**: No physical 3D organoid passaging, matrix-dome dispensing, or high-content imaging instrument adapters.

| SDL-OS Priority | Gap to Close | Target Module |
| :--- | :--- | :--- |
| **P0** | Add PDO dose-response + eligibility matching schema to trial simulator | `sdl_clinical_trials` / `sdl_bench_to_bedside` |
| **P1** | Add biobank consent/GDPR lineage & trial-arm leakage gate | `sdl_clinical_federation` / `sdl_verifier_suite` |
| **P2** | Add 3D organoid imaging QC & automated passaging hardware adapters | `sdl_lab_robotics` / `workbenches/08-clinical-trials` |

### Integration Verdict
- **Strength**: SDL-OS's `sdl_clinical_trials` (`virtual_cohort.py`, `survival_stats.py`) and `sdl_bench_to_bedside` already scaffold virtual trial arm simulation and survival statistics.
- **Bottleneck**: Needs 3D organoid pharmacology ingestion, synthetic eligibility-matching contracts, and prospective-vs-retrospective split guards to operationalize `SCOPE`/`O-Predict` workflows.

### Key References
- Orakl Oncology, *SCOPE: Screening-to-Clinical Outcome Prediction Engine*, `medRxiv` preprint (Apr 2026)
- Series A ($34M) & Sanofi evaluation disclosures (`orakl-oncology.com`, *The HealthTech Signal*, *European Biotechnology*, Nov 2026)
- Gustave Roussy spin-out & `O-Predict` commercial platform overview (`orakl-oncology.com`)

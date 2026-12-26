# Relation Therapeutics — Cluster 4 Analysis

## 1. Snapshot
| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#35` · `35-relation-therapeutics` |
| **HQ & Backers** | London, UK · DCVC, NVIDIA NVentures, Khosla Ventures, GSK |
| **Equity & Deal Funding** | $26M Equity + **\$45M upfront / \$300M+ potential** 2024 GSK deals + **\$110M** Jul 2026 GSK data/model deal |
| **Domain** | Lab-in-the-Loop single-cell multi-omics, patient tissue atlases & cellular foundation models for target discovery |
| **Website** | `https://relationrx.com` |
| **Primary Sources** | GSK deal announcements (Dec 2024, Jul 2026), *Osteomics* study disclosures, *MORGAN* / *MORGaN* `bioRxiv` preprints |

## 2. What They Do & Technical Approach
### Data Modalities (Patient-First Single-Cell Multi-Omics)
- **Osteomics**: Proprietary clinical observational study and functional single-cell atlas of human bone tissue.
- Integrates single-cell RNA-seq, proteomics, spatial genomics, imaging, and patient clinical phenotypes directly from human tissue.
- Generates standardized, batch-controlled perturbation data in-house to eliminate noise and batch effects pervasive in legacy public corpora (e.g., LINCS L1000).
- Anchors target hypotheses in primary human disease microenvironments rather than immortalized cancer cell lines.

### Lab-in-the-Loop & Foundation Model (`MORGAN`)
- **MORGAN** (*Multi-Omic Regulatory Genomics using Artificial Neural Networks*, unveiled Jul 2026): Cellular biology foundation model trained on **time-resolved, automated genetic and pharmacological perturbation data** to predict human cellular responses across disease contexts.
- **Graph ML Literature (`MORGaN`)**: Academic `bioRxiv` preprints (*MORGaN*: self-supervised multi-relational graph learning / masked auto-encoders on heterogeneous multi-omic networks) detail computational prioritization of druggable targets.
- **GSK Commercial Alliances**:
  - *Dec 2024 ($300M+ potential)*: Two parallel target-discovery programs in **fibrotic diseases** and **osteoarthritis** ($45M upfront incl. $15M equity, up to $63M success payments, ~$200M/target milestones).
  - *Jul 2026 ($110M expansion)*: Upfront + milestone partnership dedicated to **petascale human cellular perturbation data generation** for training `MORGAN`.

### Public vs. Undisclosed
| Axis | Publicly Verified | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models & Methods** | `MORGAN` launch purpose; `MORGaN` graph masked-autoencoder preprints (`bioRxiv`) | `MORGAN` parameter count, multi-omic fusion architecture, weights & benchmarks |
| **Data & Wet Lab** | *Osteomics* bone atlas concept; automated time-resolved sc-perturbation loop | Exact cell/perturbation counts, wet-lab assay SOPs, spatial/proteomic panels |
| **Pipeline & IP** | GSK fibrosis/OA disease focus & deal economics; international patent filings | Specific GSK-nominated targets, preclinical validation hits, exact patent numbers |

## 3. Competitive Moat & What It Takes to Build It
### Core Defensibility
- **Data-Generation Factory as Moat**: Owns both clinical tissue sourcing (*Osteomics*) and automated perturbation wet labs producing ML-native petascale multi-omics.
- **Closed-Loop Active Learning**: Couples automated wet-lab perturbations directly to `MORGAN` inference so each experimental cycle maximizes target-discovery information gain.
- **Non-Dilutive Pharma Capital**: >$150M in GSK upfront/milestone commitments funds high-cost single-cell sequencing while preserving platform equity.

### What It Takes to Build It
- Clinical tissue collection pipelines (*Osteomics*-style observational cohorts) with standardized patient phenotyping.
- Automated cell culture, genetic/chemical perturbation robotics, and single-cell multi-omic library prep at petascale.
- Active-learning orchestration software and NVentures-class GPU compute to continuously retrain `MORGAN`.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)
### What SDL-OS Already Covers
- **Causal & Perturbation Prototypes**: `sdl_single_cell_perturb` (epistasis pair screen), `sdl_causal_discovery`, `sdl_causal_experiment_planner`, `workbenches/07-perturbation-genomics`, and `workbenches/10-spatial-omics`.
- **Audit, Citation & Safety Gates**: `sdl_hypothesis_falsifier`, `sdl_literature_contradiction`, blocking human sign-off queue, and PROV-O / SHA-256 `.zip` receipts.
- **Two-Lab & Federation Mesh**: Zero-shared-secret two-lab replication, `sdl_multi_lab_federation`, and simulated OT-2 / SiLA 2 protocol compiler.

### Missing Platform Primitives
- **Multi-Omic Tensor Ingestion**: `sdl_single_cell_perturb` is a 12-gene toy GRN; lacks `.h5ad`/AnnData multi-omic (scRNA + proteomics + spatial) and time-resolved perturbation schemas.
- **Batch & Donor-Confounder Audit Gates**: No automated statistical gate checking donor covariates or batch-effect leakage before promoting target nominations.
- **Physical Single-Cell Automation Drivers**: Lacks hardware adapters for automated tissue culture, single-cell microfluidics, and petascale async wet-lab queues.

| SDL-OS Priority | Gap to Close | Target Module |
| :--- | :--- | :--- |
| **P0** | Support AnnData/`.h5ad` multi-omic perturbation tensors & `MORGAN`-style graph adapters | `sdl_single_cell_perturb` / `workbenches/07-perturbation-genomics` |
| **P1** | Add donor-confounder/batch audit gates & causal target-evidence grading | `sdl_causal_discovery` / `sdl_verifier_suite` |
| **P2** | Add single-cell microfluidics/culture drivers & petascale async wet-lab scheduling | `sdl_lab_robotics` / `sdl_campaign_os` |
| **P3** | Add spatial-omics registration QC across bone/fibrotic tissue slides | `workbenches/10-spatial-omics` |

### Integration Verdict
- **Strength**: SDL-OS's `sdl_causal_experiment_planner`, `sdl_hypothesis_falsifier`, and `workbenches/07` & `10` mirror Relation's closed-loop causal discovery architecture.
- **Bottleneck**: Must scale beyond 12-gene synthetic GRN tables to patient-derived multi-omic tensors (scRNA + proteomics + spatial), batch-confounder gates, and automated cell-perturbation hardware.

### Key References
- Relation Therapeutics & GSK collaborations (Dec 2024 $300M+ fibrosis/OA; Jul 2026 $110M *MORGAN* deal), `relationrx.com`
- *MORGaN* self-supervised multi-relational graph learning preprints (`bioRxiv`)
- *Osteomics* human bone single-cell multi-omic clinical study disclosures (`relationrx.com`)
- Investor & platform disclosures: DCVC, NVIDIA NVentures, Khosla Ventures (*FierceBiotech*, *BioSpace*, *GlobeNewswire*)

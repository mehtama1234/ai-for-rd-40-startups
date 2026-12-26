# 06. Chai Discovery

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank** | #6 (AI-for-R&D Top 40) |
| **Funding** | $400M Series C (Jul 2026; Index Ventures, Kleiner Perkins, Sequoia, Baillie Gifford, General Catalyst, Menlo, OpenAI) |
| **Prior Capital** | $30M Seed, Series A, $130M Series B ($1.3B valuation); >$600M total raised |
| **Post-Money Valuation** | $3.8B (Jul 2026 Series C) |
| **Domain** | Foundation models for biomolecular co-folding & *de novo* antibody/binder design |
| **Headquarters / Founded** | San Francisco, CA; founded 2024 |
| **Website** | `https://www.chaidiscovery.com` |
| **Primary Sources** | GitHub (`chaidiscovery/chai-lab`), bioRxiv *Chai-2* preprints, FierceBiotech, Multiples.vc, SynBioBeta |

## 2. What They Do & Technical Approach

- **Business Model:** Pairs permissive open-weight structural prediction (*Chai-1*) with gated commercial *de novo* therapeutic design models (*Chai-2*, *Chai-3*) deployed through multi-target pharma discovery deals.
- **Model Progression:**
  - **Chai-1 (2024, Apache 2.0):** Multi-modal co-folding model predicting 3D structures of proteins, small molecules, DNA, RNA, and modifications (`bfloat16` A100/H100 80GB recommended; RTX 4090 viable for small runs).
  - **Chai-2 (Proprietary):** Zero-shot *de novo* generative antibody, nanobody, and miniprotein binder design conditioned on target antigen epitopes.
  - **Chai-3 (Jul 2026):** Next-generation scaling release announced with Series C to increase multi-target hit rates and affinities.
- **Public SOTA & Benchmarks (bioRxiv *Chai-2* Preprint):**
  - **Zero-PDB Target Scope:** Tested on **52 diverse protein antigens** lacking prior PDB antibody/nanobody complexes, including hard multi-pass membrane GPCRs.
  - **Wet-Lab Hit Rates:** Achieved **16% average hit rate** for *de novo* antibodies/nanobodies and **68%** for miniproteins (>100x over prior baselines), finding >=1 binder on **50% of targets** from <=20 designs/target in **<2 weeks**.
  - **IgG1 & Cryo-EM Validation:** Retained binding when converted from scFv to full-length IgG1; cryo-EM confirmed atomic accuracy (**0.4–1.7 Å RMSD**).

| Disclosure Boundary | Status |
| :--- | :--- |
| **Public** | *Chai-1* inference code/weights (Apache 2.0 via `chaidiscovery/chai-lab`), *Chai-2* bioRxiv wet-lab hit rates and cryo-EM RMSDs, partner names. |
| **Undisclosed** | *Chai-2* and *Chai-3* weights/architectures, GPU cluster sizing, patent filings, and financial terms of pharma partnerships. |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Reality & Build Requirements |
| :--- | :--- |
| **Structural & Assay Data** | Built on PDB/MSA corpora plus proprietary wet-lab binder screening data across 52+ hard antigens (GPCRs) and scFv-to-IgG1 conversion readouts. |
| **GPU Training & Inference** | Requires A100/H100 80GB (`bfloat16`) multi-node clusters for all-atom diffusion training and high-throughput CDR generative sampling. |
| **Wet-Lab Validation Loop** | Rapid **<2-week** dry-to-wet cycle screening <=20 designs/target, backed by IgG1 functional assays and cryo-EM structural verification. |
| **Pharma Partnerships** | Commercial discovery alliances with **Eli Lilly**, **Pfizer**, **Novartis**, and **argenx**; early strategic investment from **OpenAI**. |

- **Replication Threshold:** Rebuilding Chai's edge requires pairing open-benchmark co-folding accuracy with a <14-day synthesis-to-IgG1 assay pipeline on undrugged membrane/GPCR epitopes and cryo-EM ground-truth loops.

### Build Requirements Breakdown
- **Compute Infrastructure:** Multi-node A100/H100 (80GB `bfloat16`) training clusters for diffusion transformers; single-GPU A100/H100 (or RTX 4090 for small complexes) for *Chai-1* inference.
- **Data Engineering:** Public PDB/MSA corpora augmented by proprietary multi-pass membrane protein (GPCR) structural targets and negative-design failure logs.
- **Wet-Lab Loop:** High-speed gene synthesis, mammalian IgG1 expression, scFv-to-IgG1 functional conversion validation, and cryo-EM structural confirmation (<=20 designs/target in <2 weeks).
- **Commercial Funnel:** Open-weight *Chai-1* drives ecosystem adoption while gated *Chai-2/3* power multi-target alliances (Eli Lilly, Pfizer, Novartis, argenx).

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Co-Folding & Biologics Scaffolds (`workbenches/09-cofolding-biodesign`, `packages/sdl_biologics_lab`, `packages/sdl_structural_biologics`):** Manages complex structure specs, `ipTM`/`pTM` scoring, 3Dmol.js rendering, and PROV-O dossiers.
- **Biosecurity & Approval Gates (`packages/sdl_biosecurity_screening`, `/workbench/`):** Screens candidate sequences pre-synthesis and requires human approval before wet-lab dispatch.
- **Sealed Evaluation Harness (`workbenches/05-hypothesis-factory`):** Provides sealed-forecast scoring adaptable for comparing *de novo* binder hit rates across model versions.

### Missing Platform Primitives Needed to Power This Startup

| Gap Area | Current SDL-OS State | Missing Primitive Needed |
| :--- | :--- | :--- |
| **Hosted Diffusion Runner** | Static spec emission only | A100/H100 `bfloat16` GPU worker executing `chai-lab` and epitope-conditioned sampling |
| **IgG1 Developability Suite** | Generic protein stability (`protein_stability_ddg_design`) | IMGT/Chothia CDR numbering, scFv-to-IgG1 reformatting, humanness/aggregation checks |
| **2-Week Assay & Cryo-EM ETL** | Generic CSV/JSON file export path | Automated LIMS ingestion for SPR/BLI kinetics (KD/kon/koff), GPCR assays, cryo-EM RMSD |
| **Active-Learning Registry** | Rule-based next-experiment bounded proposal | Pipeline turning <=20-design hit/miss batches into preference/fine-tuning datasets |

### SDL-OS Readiness Summary
- **Ready Today:** Sequence biosecurity screening, human sign-off gates, 3Dmol.js inspection, sealed eval arena.
- **Build Priority:** Add native `chai-lab` GPU inference workers and an IMGT/IgG1 developability + SPR/BLI LIMS connector.
- **Target Integration Workflow:**
  1. Define target antigen + epitope hotspots (including GPCRs) in `09-cofolding-biodesign`.
  2. Sample <=20 *de novo* binders via live `bfloat16` GPU workers and screen sequences via `sdl_biosecurity_screening`.
  3. Run IMGT CDR numbering + scFv-to-IgG1 developability checks before human synthesis sign-off.
  4. Ingest 2-week SPR/BLI & cryo-EM RMSD readouts into `05-hypothesis-factory` active-learning registry.

# 16. Aureka Biotechnologies

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank** | #16 (AI-for-R&D Top 40) |
| **Funding** | $100M Series B (Aug 2026; Granite Asia, HighLight Capital, MPCi, NRL Capital, strategic investor) |
| **Prior Capital** | Series A (late 2025; 5Y Capital, Qiming), ~$35M Series A+ (early 2026; HSG); ~$200M total raised |
| **Domain** | Closed-loop AI foundation models + automated wet-lab evolution for antibody therapeutics |
| **Founders / Origin** | Dr. Weian Zhao (CEO), Dr. Alon Wellner (CIO); UC Irvine spin-out (2023) |
| **Website** | `https://www.aurekabio.com` |
| **Primary Sources** | Aureka press releases, GitHub/arXiv (`OpenDDE`), *Nature Biotechnology* (AIntibody), *Nature Chem. Biol.* (2021 AHEAD) |

## 2. What They Do & Technical Approach

- **Business Model:** TechBio advancing internal antibody therapeutics (cardiometabolic, immunology/inflammation) via a vertically integrated dry-lab AI and automated wet-lab "Generate-Test-Learn-Optimize" flywheel.
- **Core Models & Agentic Stack:**
  - **OpenDDE / OpenDDE-v2 (Open Source):** 1B-parameter all-atom biomolecular foundation model for antibody-antigen co-folding and *de novo* binder design, featuring accelerated kernels and constraint-guided inference.
  - **AuraIDE / AuraBind (Proprietary):** In-house generative antibody design and affinity maturation model orchestrated with LLM reasoning agents (*OpenDDE-Harness*).
- **Public SOTA & Benchmarks:**
  - **AIntibody Competition (*Nature Biotechnology*):** Blinded wet-lab validated benchmark; *AuraBind* won **1st place in Challenge 1** (in-silico affinity maturation), achieving **94.7 pM** affinity (~2,000x gain over parental) and 3 of the top 5 spots.
  - **Ab-Ag Co-Folding SOTA:** *OpenDDE-v2* reports leading antibody-antigen complex accuracy across **FoldBench-AB**, **PXMeter-AB**, and **2026ARK-AB**.

| Disclosure Boundary | Status |
| :--- | :--- |
| **Public** | *OpenDDE* / *OpenDDE-v2* open-source model/harness, *AIntibody* wet-lab benchmark results, UCI *AHEAD* yeast hypermutation lineage. |
| **Undisclosed** | *AuraIDE* proprietary weights, internal co-evolution dataset size, specific patent numbers, and undisclosed strategic Series B investor/targets. |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Reality & Build Requirements |
| :--- | :--- |
| **Co-Evolution & Evolution Data** | Proprietary protein co-evolution corpora plus continuous affinity-maturation lineage data captured from yeast hypermutation and single-cell sorting. |
| **GPU Training & Kernels** | Custom accelerated kernels for 1B+ parameter all-atom co-folding (*OpenDDE-v2*), constraint-guided sampling, and LLM reasoning harnesses. |
| **Wet-Lab Validation Loop** | Primary moat: automated synthetic biology, **AHEAD** (Autonomous Hypermutation Yeast Surface Display), and high-throughput single-cell functional screening. |
| **Pharma Partnerships** | Focused on wholly-owned internal cardiometabolic and immunology pipelines; external pharma co-development deals are not publicly disclosed. |

- **Replication Threshold:** Open-sourcing *OpenDDE-v2* shifts Aureka's moat squarely to its proprietary AHEAD continuous yeast hypermutation + single-cell screening data flywheel, which generates millions of sequence-affinity pairs unavailable in public PDB.

### Build Requirements Breakdown
- **Compute Infrastructure:** Custom accelerated GPU kernels for 1B-parameter all-atom co-folding (*OpenDDE-v2*), constraint-guided inference, and LLM agentic harnesses (*OpenDDE-Harness*).
- **Data Engineering:** Proprietary internal protein co-evolution databases merged with high-throughput paired VH/VL repertoire sequencing from sorted yeast/single-cell libraries.
- **Wet-Lab Loop:** Automated synthetic biology + UCI-origin **AHEAD** orthogonal DNA replication/hypermutation yeast display + single-cell functional screening.
- **Pipeline Focus:** Wholly-owned internal therapeutic antibody assets in cardiometabolic disease and immunology/inflammation powered by closed-loop retraining.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Governed Closed-Loop Execution (`/workbench/`, `packages/sdl_autonomous_lab`, `packages/sdl_campaign_os`):** Implements the Design -> Make -> Test -> Analyze loop with human sign-off gates and bounded next-experiment proposals.
- **Agentic Eval Harness (`workbenches/05-hypothesis-factory`, `packages/sdl_verifier_suite`):** Provides sealed-benchmark scoring and verifiable tool execution analogous to *OpenDDE-Harness*.
- **Co-Folding & Biologics (`workbenches/09-cofolding-biodesign`, `packages/sdl_biologics_lab`):** Tracks structural complex specs and tamper-evident PROV-O experiment records.

### Missing Platform Primitives Needed to Power This Startup

| Gap Area | Current SDL-OS State | Missing Primitive Needed |
| :--- | :--- | :--- |
| **Single-Cell & NGS Ingestion** | Variant VCF/bulk parsers (`02-variant-intelligence`) | Paired VH/VL NGS repertoire parsing, FACS gate metadata, enrichment-ratio ETL |
| **Automated Model Retraining** | Bounded parameter proposal calculators only | Trigger pipeline converting wet-lab affinity tables into LoRA/full-weight retraining |
| **Yeast / Cytometry Drivers** | OT-2 / SiLA 2 liquid-handler rehearsal twins | Physical drivers for automated hypermutation passaging, FACS sorters, Octet/SPR |
| **Constraint-Guided Sampler** | Unconstrained co-folding spec emission | Native epitope/paratope constraint enforcement + accelerated CDR sampling kernels |

### SDL-OS Readiness Summary
- **Ready Today:** Governed Design-Make-Test-Analyze state machine, sealed agentic harness, human approval gates, PROV-O lineage.
- **Build Priority:** Add paired VH/VL NGS + FACS sorting ingestion and automated model retraining hooks into `sdl_autonomous_lab`.
- **Target Integration Workflow:**
  1. Orchestrate constraint-guided antibody proposals via agentic harness (`05-hypothesis-factory` + `09-cofolding-biodesign`).
  2. Dispatch DNA synthesis/yeast transformation protocols through `sdl_protocol_compiler` after biosecurity screening.
  3. Ingest FACS gate populations and paired VH/VL NGS enrichment scores from AHEAD evolution rounds.
  4. Trigger automated `OpenDDE-v2` fine-tuning updates gated by sealed *FoldBench-AB* regression checks.

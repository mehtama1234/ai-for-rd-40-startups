# 19 — BigHat Biosciences

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#19` · `19-bighat-biosciences` |
| **Funding & Stage** | $75M Series B (July 2022; subsequent $75M Series C financing also reported) |
| **Domain** | AI/ML-guided cell-free antibody and multi-specific therapeutic engineering (`Milliner™`) |
| **Leadership** | Mark DePristo (Co-founder & CEO), Peyton Greenside (Co-founder & CSO) |
| **Location** | San Mateo, CA |
| **Backers** | Section 32 (Series B lead), Amgen Ventures, Bristol Myers Squibb, et al. |
| **Website / Sources** | [bighatbio.com](https://www.bighatbio.com/), [bighatbio.com/publications](https://www.bighatbio.com/publications), WIPO/Google Patents, ICLR/NeurIPS/arXiv |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Platform** | **Milliner™** lab-in-the-loop engine running ~1-week design-build-test cycles | Exact weekly variant capacity and internal workcell utilization metrics |
| **Expression Core** | In-house bioreactor-grown bacterial **Cell-Free Protein Synthesis (CFPS)** on barcoded plates | Proprietary extract lysate composition, additives, and redox folding recipes |
| **Assays & Robotics** | Automated liquid handling paired with **Octet Bio-Layer Interferometry (BLI)** for $K_D$ kinetics | Specific liquid-handler OEMs, deck layouts, and custom scheduler internals |
| **Software Stack** | **Reccy™** (LIMS++ data control plane) and **RADS** (Reccy Antibody Design Studio) | Internal Reccy schema definitions, orchestration DSL, and compute budget |
| **IP & Research** | Peer-reviewed ML papers (ICLR, NeurIPS, ICML/PMLR); PCT/US antibody filings (BHB810, BHB299) | Undisclosed preclinical pipeline targets and proprietary model weights |

### Architecture, Assays & SOTA Status
- **Cell-Free Speed Advantage:** Expresses thousands of antibody variants overnight in single-use barcoded CFPS plates, bypassing multi-week mammalian cell culture for primary screening across ~1-week design-build-test cycles.
- **Multimodal Active Learning:** *Reccy* couples automated plate prep and Octet BLI binding measurements directly into Bayesian optimization and generative sequence-structure models in *RADS*.
- **Clinical Pipeline Translation:** Uses Milliner to advance proprietary multi-specific and ADC programs toward clinical candidates while maintaining biopharma collaborations.
- **Key Public Papers (ICLR/NeurIPS/PMLR):**
  - *Generative Humanization for Therapeutic Antibodies* (ICLR) and *Improved Therapeutic Antibody Reformatting through Multimodal Machine Learning* (NeurIPS).
  - *Bayesian Optimization of Antibodies Informed by a Generative Model of Evolving Sequences* (ICLR) and *Accelerating Bayesian Optimization for Biological Sequence Design with Denoising Autoencoders* (PMLR).
  - *Guided Sequence-Structure Generative Modeling for Iterative Antibody Optimization* (ICLR) and *A Unification of Discrete, Gaussian, and Simplicial Diffusion* (ICLR).
- **Patents:** PCT/US filings covering engineered therapeutic candidates including humanized anti-CDH17 antibodies (**BHB810** ADC) and pH-selective anti-CD3 antibodies (**BHB299** T-cell engager).

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **CFPS Biomanufacturing** | Scaling consistent, low-endotoxin bacterial extract across bioreactors into single-use barcoded assay plates is non-trivial. |
| **Closed-Loop Throughput** | ~1-week turnaround generates dense multi-property labeled data (affinity, stability, expression failures) for active learning. |
| **Hardware Integration** | Orchestrating liquid handlers, thermal/incubation steps, and Octet BLI sensor regeneration without manual plate handoffs. |
| **Safety & QC** | DNA biosecurity screening, BLI baseline/drift controls, and mammalian re-expression validation (CFPS lacks human glycosylation). |
| **Capex** | Requires combined wet-lab robotics, bioreactor/extract production suite, and BLI analytical fleet plus ML engineering team. |

### What It Takes to Build It
- **Automated Extract QA:** Lot-to-lot CFPS expression calibration controls on every barcoded plate to prevent batch drift from poisoning ML labels.
- **High-Throughput Kinetic Fitting:** Automated curve-fitting of Octet BLI association/dissociation sensorgrams with strict $R^2$ and non-specific binding rejection.
- **Failure-Aware BO Loops:** Modeling censoring/missingness when designed variants fail to express in CFPS before assaying binding.
- **Clinical Translation Bridge:** Seamless handoff from CFPS hits to mammalian CHO/HEK293 production and developability panels.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Device & Protocol Layer** | `protocol_dsl.py` (`dispense`, `mix`, `incubate`, `measure`), `capabilities.py`, SiLA 2/gRPC registry, OT-2 adapter | Native **Octet BLI** instrument adapters (sensor-tip dipping, baseline/association/dissociation/regeneration sequences) and thermal/DLS readers |
| **Safety & Authorization** | Volume/phase envelope checks, DNA check, blocking schedule-bound human sign-off (`authorization.py`) | CFPS extract lot-expiration / endotoxin interlocks and BSL/sequence-risk tiering for high-volume antibody libraries |
| **Execution Durability** | `DeviceExecutionLedger` replay and manual-reconciliation halt on disconnect | Multi-instrument plate-hotel/robotic-arm transport recovery across liquid handlers and BLI readers |
| **Data, QC & Provenance** | PROV-O RDF/SHA-256 lineage (`provenance.py`), LinkML validation, Benchling exports, plate absorbance QC | Time-series **BLI sensorgram schema**, automated $k_{on}/k_{off}/K_D$ fitting QC, and barcode-to-sequence-to-batch CFPS lineage |
| **Optimization & Learning** | Multi-objective optimization and preference alignment | Sequence-structure batched Bayesian optimization primitives with expression-failure censoring |

### Summary Assessment & Priority Extensions
- **Already Strong:** Liquid-handling DSL primitives (`dispense`, `mix`, `incubate`), DNA sequence screening, Benchling export hooks, and schedule-bound human authorization (`authorization.py`) map cleanly onto CFPS plate preparation.
- **Priority Extensions:**
  - **BLI / Kinetic Reader Adapter:** Add a native Octet BLI SiLA/driver adapter supporting sensor-dipping, baseline, association, dissociation, and regeneration steps.
  - **Sensorgram QC Schema:** Ingest time-series BLI traces into the normalized observation plane with automated $k_{on}/k_{off}/K_D$ curve-fitting and $R^2$ rejection rules.
  - **CFPS Batch & Endotoxin Gating:** Track bioreactor extract lot numbers, expiration windows, and calibration controls inside `provenance.py` / `protocol_dsl.py`.
  - **Sequence-Structure Active Learning:** Add batched Bayesian optimization primitives with expression-failure censoring so non-expressing variants inform round-to-round proposals.
  - **Plate-Hotel Recovery:** Extend `DeviceExecutionLedger` to coordinate robotic plate transfers between liquid handlers, incubators, and BLI readers.
  - **Bidirectional Benchling Sync:** Round-trip antibody chain annotations, plasmid barcodes, and $K_D$ assay tables between `provenance.py` and Benchling registries.
  - **Cross-Assay Developability Gates:** Compose thermal stability, aggregation, and polyspecificity thresholds into multi-objective candidate promotion rules.

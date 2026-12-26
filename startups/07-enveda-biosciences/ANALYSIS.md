# 07 · Enveda Biosciences — Nature-Derived Small Molecule Discovery

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#07` · `07-enveda-biosciences` |
| **Funding & Stage** | `$311M` Series E (total `>$845M` raised; ~$2B valuation); clinical stage |
| **Domain** | Nature-derived small molecules, metabolomics, inflammation & metabolic disease |
| **Lead Investors** | Catalio Capital Management, Durable Capital Partners, ICONIQ, Lightspeed, T. Rowe Price |
| **Website & Sources** | [enveda.com](https://www.enveda.com); PRISM disclosures, MS2Mol ChemRxiv, FierceBiotech, BioSpace |

### Public vs. Undisclosed

- **Publicly Verified:** PRISM scale (`1.2B` spectra / `85B` tokens), `MS2Mol` ChemRxiv preprint, `ENV-294` Ph1b EASI readouts (`68%` Day 28 / `85%` Day 42), `ENV-308` Ph1 healthy-volunteer update, and `ENV-6946` IBD Ph1 status.
- **Undisclosed / Proprietary:** PRISM model weights and training code, full patent claim text, plant/microbe collection taxonomy, and exact molecular target IDs for LOCKTAC assets.

## 2. What They Do & Technical Approach

- **Core Thesis:** Decode "dark chemical space" in plants and microbes directly from tandem mass spectra (MS/MS) before isolating every constituent, turning complex natural extracts into oral small-molecule therapeutics.
- **PRISM Foundation Model (2024):**
  - *Pretrained Representations Informed by Spectral Masking* — BERT-style transformer trained via masked peak modeling on `>1.2B` small-molecule mass spectra (`~85B` tokens; Microsoft Azure compute partnership).
  - Learns fragmentation syntax without prior library annotations, yielding `+7–16%` property-prediction improvement and `~23%` *de novo* structure accuracy boost on unknown spectra.
- **MS2Mol (ChemRxiv, mid-2023):** Sequence-to-structure transformer mapping raw MS/MS fragments directly to candidate chemical structures in unannotated natural-product space.
- **Pipeline & Clinical SOTA:**

| Asset | Modality / Mechanism | Indication | Clinical Status & Key Readout |
| :--- | :--- | :--- | :--- |
| **ENV-294** | Oral once-daily molecular glue / non-degrading LOCKTAC | Atopic dermatitis, asthma | Ph1b: `68%` mean EASI drop Day 28, `85%` Day 42; entering Ph2 |
| **ENV-308** | Oral exercise-mimetic metabolite modulator | Weight maintenance post-GLP-1 | Positive Ph1 healthy-volunteer data |
| **ENV-6946** | Oral multi-pathway anti-inflammatory small molecule | Inflammatory bowel disease | Advancing through Ph1 development |

- **Papers & Patents:**
  - Public `MS2Mol` ChemRxiv preprint, PRISM technical whitepapers, and *Briefings in Bioinformatics* comparisons alongside community models like *DreaMS*.
  - Patent portfolio covers automated natural-matrix spectral library generation, spectral masking / vector quantization / relative mass-difference attention, and MS/MS-to-bioassay Development Candidate (DC) nomination.

## 3. Competitive Moat & What It Takes to Build It

- **Proprietary Spectral & Bioactivity Flywheel:** Public MS/MS repositories (GNPS, NIST, MassBank) cover only a tiny fraction of natural products; Enveda's physical botanical/microbial extract library + standardized LC-MS/MS + bioassays creates a non-replicable `1.2B+` spectrum dataset.
- **Isolation-to-Synthesis Bridge:** Natural scaffolds carry complex stereocenters and supply constraints; Enveda pairs *in silico* elucidation with medicinal chemistry analoging and chiral total/semi-synthesis for oral drug-like PK.
- **Clinical & IND Execution:** Demonstrated IND-to-Ph1b translation across 3 oral assets (`ENV-294`, `ENV-308`, `ENV-6946`), requiring GLP toxicology, scalable CMC for natural-derived scaffolds, and translational immunology/metabolic biomarkers.
### What It Takes to Build

| Stack Layer | Core Requirement | Operational Bottleneck |
| :--- | :--- | :--- |
| **Sample & Extraction** | Automated botanical/microbial fractionation robotics | Reproducible extract prep across diverse plant/soil matrices |
| **Analytical MS/MS** | Multi-vendor LC-MS/MS fleet + `.mzML`/spectral tokenization | Standardizing fragmentation energies & adduct libraries at billion-spectrum scale |
| **Assay & Med-Chem** | High-throughput cellular screens + chiral analog synthesis | Bridging *in silico* structure calls to scalable SAR & oral PK |
| **Clinical & CMC** | GLP toxicology, natural-scaffold CMC, Ph1/2 immunology ops | Batch consistency and biomarker-driven patient stratification |

- **Current SDL-OS Boundary:** SDL-OS (`ai-for-sciences-gh`) executes computational calculators and dry-run/simulator OT-2/SiLA 2 loops, so connecting live LC-MS/MS and fractionation hardware requires supervised vendor adapters and calibration records.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Capability Available Today |
| :--- | :--- |
| `sdl_ms2_elucidation` / `04-metabolomics-ms2` | MS2 dark-matter bridge and gated spectroscopy purity loop (`run_gated_loop`). |
| `/workbench/` Drug Study Instruments | Live RDKit 2D molecule inspection, `kinase_admet_lead_opt`, SciPy IC50 curve fitting, and 96-well plate QC. |
| `sdl_pbpk_dosing` & `sdl_reaction_route_sim` | Baseline oral PK/dosing calculators and reaction-route simulation modules. |
| `sdl_hardware_in_the_loop` & Governance | Blocking human sign-off queue, Benchling/SiLA 2/OT-2 exports, and tamper-evident `.zip` receipts. |

### Missing Platform Primitives

- **Vendor-Native LC-MS/MS Ingestion:** Direct `.mzML`/`.raw` streaming, retention-time alignment, adduct deconvolution, and feature-table provenance beyond flat CSV/JSON export.
- **Fractionation-to-Well Lineage Graph:** Tracking parent extract → HPLC/SPE fraction → MS2 peak → bioassay hit across split-pool daughter plates.
- **Spectral Foundation Model Router:** Inference/embedding adapter for masked-peak transformers (`PRISM`/`DreaMS`-class) with applicability-domain confidence gates.
- **Natural-Product SAR & Dereplication:** Chiral stereoisomer enumeration and automated dereplication against GNPS/COCONUT before synthesis sign-off.
- **Clinical Biomarker & CMC Provenance:** Linking Ph1b/Ph2 PD readouts (e.g., EASI scores) and extract-to-synthetic-API batch lineage in `sdl_clinical_trials`.

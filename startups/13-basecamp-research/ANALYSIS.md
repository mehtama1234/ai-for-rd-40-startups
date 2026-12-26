# Basecamp Research — Cluster 4 Analysis

## 1. Snapshot
| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#13` · `13-basecamp-research` |
| **HQ & Founded** | UK & US · Founded 2019 (CEO/co-founder Glen Gowers) |
| **Funding** | $140M Series C (Sep 2026; ~\$1B valuation) |
| **Lead & Backers** | S32 (lead), NVIDIA, Menlo Anthology Fund, Rockefeller Foundation, NATO Innovation Fund, True Ventures, André Hoffmann |
| **Domain** | Biodiversity-sourced biological foundation models, programmable gene insertion (`aiPGI`), *in vivo* cell therapy |
| **Website** | `https://basecamp-research.com` |
| **Primary Sources** | `bioRxiv` preprints (`EDEN`, `BaseFold`, `ZymCTRL`), NeurIPS, *Endpoints News*, *PRNewswire* |

## 2. What They Do & Technical Approach
### Data Modalities (`BaseData`, formerly BaseGraph / Trillion Gene Atlas)
- Multi-continent environmental metagenomic field expeditions across biodiversity hotspots on 7 continents.
- Sequences uncultured microbial and eukaryotic diversity with paired evolutionary, structural, and biochemical metadata.
- Governed by sovereign Access and Benefit-Sharing (ABS) agreements rather than unattributed public-web scraping.

### Models, Therapeutic Pivot & SOTA
- **EDEN** (*Environmentally-Derived Evolutionary Network*): Flagship genomic/protein foundation model family trained on `BaseData`.
- **AI-Programmable Gene Insertion (`aiPGI`)**:
  - `EDEN` generates *de novo* **Large Serine Recombinases (LSRs)** prompted with ~30 nt of genomic `attB` target DNA.
  - Inserts large DNA payloads without double-stranded breaks, avoiding CRISPR indel and translocation liabilities.
  - Preprints report functional hits across safe harbors and disease loci: *ATM, DMD, F9, FANCC, GALC, IDS, P4HA1, PHEX, RYR2, USH2A*.
- **BaseFold** (early 2024): Augments AlphaFold2-style structure prediction for large complex proteins and small-molecule complexes underrepresented in PDB.
- **ZymCTRL** (with Ferruz Lab, IBMB-CSIC): Open-source conditional protein language model generating functional enzymes from EC tags without seed sequences.
- **Internal Therapeutic Pipeline**: Transitioned to wholly-owned *in vivo* CAR-T (oncology/autoimmune) and metabolic gene therapy (PKU), bolstered by Tome Biosciences LSR IP acquisition.

### Public vs. Undisclosed
| Axis | Publicly Verified | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models & Code** | `ZymCTRL` open weights/code; `EDEN`/`aiPGI` & `BaseFold` `bioRxiv` methods | `EDEN` parameter counts, training compute, tokenization & loss recipes |
| **Data & IP** | ABS compliance model; Tome LSR IP integration; international patent filings | Total `BaseData` sequence volume, exact patent numbers, royalty schedules |
| **Therapeutics** | Target locus panel (*DMD, F9*, etc.); *in vivo* CAR-T & PKU indications | Lead LSR/payload sequences, preclinical *in vivo* PK/PD & IND timelines |

## 3. Competitive Moat & What It Takes to Build It
### Core Defensibility
- **Irreplicable Evolutionary Corpus**: Public sequence databases (UniProt, MGnify) saturate on model-organism homologs; field metagenomics unlocks dark enzyme and recombinase diversity.
- **Sovereign ABS Supply Chain**: Negotiating Nagoya Protocol benefit-sharing treaties across dozens of jurisdictions takes years of legal and expedition infrastructure.
- **Model-to-Effector Integration**: Combining `EDEN` generative design with acquired Tome LSR IP and mammalian integration assays turns foundation models into clinical payloads.

### What It Takes to Build It
- $140M+ Series C-scale capital for global sampling expeditions, sequencing, and NVIDIA-scale pretraining compute.
- Dedicated mammalian gene-insertion wet labs and LSR off-target/integration-efficiency assay pipelines.
- End-to-end ABS/Nagoya provenance tracking linking field samples to downstream therapeutic candidates.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)
### What SDL-OS Already Covers
- **Biosecurity & Pre-Flight Gates**: `sdl_biosecurity_screening` (blocks ambiguous IUPAC DNA synthesis orders), `sdl_literature_contradiction`, and blocking human sign-off queues.
- **Biodesign & Perturbation Prototypes**: `sdl_crispr_editing`, `sdl_cell_therapy_car`, `sdl_structural_biologics`, `sdl_single_cell_perturb` (12-gene GRN toy screen), and `workbenches/09-cofolding-biodesign`.
- **Signed Receipts & Replication**: JCS SHA-256 provenance, tamper-evident `.zip` dossiers, PostgreSQL 16 isolation (`66` tables), Part-11-style sign-off trails (unaudited), and zero-shared-secret two-lab replication.

### Missing Platform Primitives
- **Nagoya Protocol / ABS Provenance Ledger**: No schema tracking sovereign sample origin, MTA terms, or downstream benefit-sharing obligations per engineered sequence.
- **External Foundation-Model Connectors**: No inference/scoring adapter for `EDEN`/`BaseFold` or 30-nt `attB` target-site LSR integration efficiency validation.
- **Physical Wet-Lab Telemetry**: OT-2/SiLA 2 layer is currently a rehearsal twin; lacks physical NGS/long-read sequencing and mammalian transfection instrument drivers.

| SDL-OS Priority | Gap to Close | Target Module |
| :--- | :--- | :--- |
| **P0** | Add ABS/Nagoya origin & license fields to provenance records | `sdl_reproducibility_ledger` / `sdl_biosecurity_screening` |
| **P1** | Add external genomic/LSR model adapter & `attB` off-target safety gate | `sdl_crispr_editing` / `sdl_eval_adapters` |
| **P2** | Integrate mammalian integration-efficiency & long-read NGS parsers | `sdl_cell_therapy_car` / `sdl_lab_robotics` |

### Integration Verdict
- **Strength**: SDL-OS already enforces DNA synthesis biosecurity (`sdl_biosecurity_screening`) and cryptographic study receipts (`JCS SHA-256`) that directly guard `aiPGI` payload design.
- **Bottleneck**: Without an ABS/Nagoya compliance ledger and `EDEN`/`BaseFold` inference adapters, biodiversity-derived biologics cannot be traced from field collection to IND-enabling wet-lab runs.

### Key References
- Basecamp Research, *Designing AI-programmable therapeutics with the EDEN family of foundation models* (`bioRxiv` / `basecamp-research.com`)
- Ferruz Lab & Basecamp Research, *ZymCTRL* (`bioRxiv`); *BaseFold* technical disclosures (2024); *Endpoints News* Series C & Tome IP report (Sep 2026)
- Access & Benefit-Sharing (ABS) & `BaseData` (formerly BaseGraph / Trillion Gene Atlas) technical disclosures (`basecamp-research.com`)

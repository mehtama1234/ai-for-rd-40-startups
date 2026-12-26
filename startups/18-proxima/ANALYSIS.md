# 18 · Proxima (formerly VantAI) — Proximity Therapeutics & XL-MS AI

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#18` · `18-proxima` |
| **Funding & Stage** | `$80M` oversubscribed Seed (rebranded from VantAI in early 2026); preclinical / pharma-partnered |
| **Domain** | Proximity-based drugs (molecular glues, PROTACs, induced protein-protein interactions) |
| **Lead Investors** | DCVC (lead), NVentures (NVIDIA), Braidwell, Roivant, AIX Ventures |
| **Website & Sources** | [proximabio.com](https://www.proximabio.com); BusinessWire, Endpoints News, BioPharmaTrend |

### Public vs. Undisclosed

- **Publicly Verified:** VantAI-to-Proxima rebrand (`2026`), `$80M` Seed (DCVC/NVentures), `NeoLink` XL-MS paradigm, `Neo-1` foundation model launch (Mar 2025), Juri Rappsilber SAB, and pharma deals (J&J, BMS, Blueprint/Sanofi, Halda).
- **Undisclosed / Proprietary:** `Neo-1` parameter count and architecture specifics, `NeoLink` total cross-link corpus size, partnered ternary complex targets, and unpublished patent claims.

## 2. What They Do & Technical Approach

- **Core Thesis:** Rational design of proximity therapeutics (molecular glues and heterobifunctional PROTACs) fails with static crystal structures because induced ternary interfaces are transient, flexible, and context-dependent inside living cells.
- **NeoLink Structural Proteomics Platform:**
  - High-throughput **cross-linking mass spectrometry (XL-MS)** capturing native, in-cell structural "snapshots" and atom-to-atom distance restraints across endogenous protein complexes.
  - Builds large-scale "black-box" interactomics datasets mapping protein surface geometry and E3-ligase–target proximity inside intact cells.
- **Neo-1 Foundation Model (March 2025):**
  - Atomic-level multimodal generative AI model unifying 3D ternary structure prediction and *de novo* small-molecule design.
  - Trained directly on proprietary NeoLink XL-MS distance restraints rather than PDB crystal structures alone, targeting PPI interfaces where apo folding models struggle.
- **Pharma Collaborations & SOTA:**

| Partner | Scope & Focus | Strategic Signal |
| :--- | :--- | :--- |
| **Johnson & Johnson** | Multi-target proximity therapeutics | Large-scale big-pharma validation of induced-PPI design |
| **Bristol Myers Squibb** | Undruggable oncology/immunology targets | Extends BMS molecular-glue ecosystem beyond IMiDs |
| **Blueprint Medicines (Sanofi)** | Targeted protein degradation | Co-development of selective degrader/glue candidates |
| **Halda Therapeutics** | Proximity-induced modalities | Cross-platform validation in bifunctional drug discovery |

- **Papers & Patents:** Leadership (Luca Naef, Michael Bronstein) and SAB (XL-MS pioneer Juri Rappsilber) publish widely in geometric deep learning and cross-linking proteomics, whereas **Neo-1** and **NeoLink** are commercial platforms disclosed via technical whitepapers rather than peer-reviewed papers or open patent filings.

## 3. Competitive Moat & What It Takes to Build It

- **Proprietary In-Cell Distance Restraint Corpus:** The PDB holds `~200k` static structures with scarce ternary glue complexes; NeoLink generates proteome-wide native distance restraints in live cells that competitors training only on public PDB/AF3 priors cannot replicate.
- **Closed-Loop Ternary Validation:** Connects XL-MS distance maps → generative linker/glue design → modular degrader synthesis → cooperativity (`α`), E3 recruitment, and proteome-wide degradation selectivity.
- **Clinical & IND Path:** Beyond-Rule-of-5 (bRo5) PK/permeability hurdles for PROTACs and neosubstrate off-target degradation profiling require rigorous proteome-wide safety gating before IND-enabling tox; pharma partnerships co-fund clinical translation.
### What It Takes to Build

| Stack Layer | Core Requirement | Operational Bottleneck |
| :--- | :--- | :--- |
| **In-Cell XL-MS Prep** | Automated whole-cell cross-linking + Orbitrap/timsTOF MS | Capturing transient, low-abundance endogenous PPIs without lysis artifacts |
| **Distance-Restraint AI** | FDR-controlled XL search + equivariant co-folding (`Neo-1`) | Converting noisy `Cα–Cα` cross-links into reliable ternary pose priors |
| **Ternary Wet-Lab Loop** | Modular glue/PROTAC synthesis + HiBiT/TR-FRET/TMT screens | Measuring cooperativity (`α`), hook effect, and proteome-wide selectivity |
| **bRo5 Translation** | Oral permeability/chameleonicity & neosubstrate safety tox | Balancing ternary potency against `>500 Da` PK and off-target degradation |

- **Current SDL-OS Boundary:** SDL-OS already scaffolds `sdl_protac_design` and `09-cofolding-biodesign` in simulation, but lacks live Orbitrap/timsTOF XL-MS ingestion and ternary cooperativity/hook-effect curve fitters.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Capability Available Today |
| :--- | :--- |
| `sdl_protac_design` & `09-cofolding-biodesign` | Baseline PROTAC/ternary design and co-folding biodesign workbench scaffolds. |
| `sdl_3d_docking_strain` & `sdl_structural_biologics` | 3D conformer strain evaluation and structural biology model checks. |
| `/workbench/` & `sdl_ms2_elucidation` | RDKit 2D checks, SciPy IC50 fitting, 96-well plate QC, and MS2 elucidation hooks. |
| `sdl_hardware_in_the_loop` & Governance | Blocking human sign-off, SiLA 2 / OT-2 / Benchling adapters, and tamper-evident `.zip` receipts. |

### Missing Platform Primitives

- **XL-MS Restraint Ingestion & FDR Gate:** Parsing cross-linked peptide spectra (`XiSearch`/`MS Annika`-class), decoy FDR validation, and exporting `Cα–Cα` distance bounds to co-folding gates.
- **Ternary Cooperativity & Hook-Effect Fitters:** Native `α`-factor, ternary `KD`, and biphasic hook-effect curve fitting beyond monotonic Hill/IC50 curves.
- **Proteomics Off-Target Differential QC:** Volcano-plot / TMT quantitative proteomics gating to flag unintended neosubstrate degradation before DC nomination.
- **bRo5 Chameleonicity & Permeability:** 3D polar surface area (PSA) and intramolecular hydrogen-bond scoring for oral PROTAC optimization.
- **Partner-Federated Data Partitioning:** Multi-sponsor target isolation built on `sdl_multi_lab_federation` for big-pharma alliance IP firewalls.

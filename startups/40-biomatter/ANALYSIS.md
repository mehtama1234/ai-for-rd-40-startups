# 40 · Biomatter — Generative AI De Novo Enzyme Design

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#40` · `40-biomatter` |
| **Funding & Stage** | `$18M` oversubscribed Series A (Nov 2026); commercial & enterprise-partnered |
| **Domain** | *De novo* enzyme engineering for biopharma, mRNA/diagnostics, agriculture, and industrial biotech |
| **Lead Investors** | Astanor (lead), UVC Partners, Inventure, Metaplanet |
| **Website & Sources** | [biomatter.ai](https://biomatter.ai); *Nature Machine Intelligence* (2021), Tech.eu, BioXconomy, Vestbee |

### Public vs. Undisclosed

- **Publicly Verified:** `$18M` Series A (Nov 2026), *ProteinGAN* paper (*Nat. Mach. Intell.* 2021), *Intelligent Architecture* & *LYNX* platforms, Thermo Fisher *SuperScript V* RT, AZ/BASF/Sanofi deals, `2,000 m²` Vilnius facility.
- **Undisclosed / Proprietary:** Post-ProteinGAN diffusion/physics model weights, internal enzyme kinetic datasets, and specific patent family numbers across enterprise partner programs.

## 2. What They Do & Technical Approach

- **Core Thesis:** Rather than incrementally mutating natural enzyme templates (which yields fragile "Frankenstein" proteins), custom catalysts should be generated *de novo* from the target chemical reaction mechanism using generative AI plus physics.
- **ProteinGAN & Intelligent Architecture™:**
  - **ProteinGAN** (developed 2019; published in ***Nature Machine Intelligence***, 2021): Self-attention Generative Adversarial Network trained on natural sequence diversity to generate highly distant yet catalytically active synthetic enzymes (e.g., malate dehydrogenase).
  - **Intelligent Architecture™ & LYNX Enzyme Optimization™:** Proprietary platform fusing generative AI with physics-based active-site and stability modeling to design enzymes from scratch for industrial temperature, pH, oxidation, and solvent constraints.
- **Commercial Deployments & SOTA:**

| Partner / Product | Enzyme Application | Commercial Proof |
| :--- | :--- | :--- |
| **Thermo Fisher Scientific** | *Invitrogen™ SuperScript™ V Reverse Transcriptase* | Engineered for oxidation resistance & room-temperature storage |
| **mRNA Vaccine Manufacturing** | Specialized capping/transcription/process enzymes | Deployed in biopharma manufacturing workflows |
| **AstraZeneca, BASF, Sanofi** | Custom biopharma, agrochemical & industrial enzymes | Multi-sector enterprise co-development; `2,000 m²` Vilnius facility |

- **Papers & Patents:**
  - Anchor peer-reviewed publication: Repecka et al., *"Expanding functional protein sequence spaces using generative adversarial networks"* (*Nature Machine Intelligence*, 2021).
  - *ProteinGAN* demonstrated active synthetic malate dehydrogenase variants with low sequence identity to natural templates.
  - Patent strategy leverages *de novo* sequence distance from natural homologs to secure clean freedom-to-operate (FTO) and composition-of-matter IP.

## 3. Competitive Moat & What It Takes to Build It

- **Freedom-to-Operate via Sequence Novelty:** Generating active enzymes at low sequence identity (`<50–60%`) to wild-type templates avoids crowded directed-evolution patent estates while unlocking non-natural thermostability and solvent tolerance.
- **Expression-to-Kinetics Feedback Loop:** Computational designs must express solubly in *E. coli*/yeast/cell-free hosts and clear Michaelis-Menten kinetics (`kcat`, `Km`), thermostability (`Tm`), and process-stress benchmarks.
- **Regulatory & GMP Path:** Commercial biopharma/diagnostic enzymes bypass human IND trials in favor of GMP reagent/process-enzyme qualification (host-cell protein/DNA clearance, endotoxin limits, lot-to-lot consistency).
### What It Takes to Build

| Stack Layer | Core Requirement | Operational Bottleneck |
| :--- | :--- | :--- |
| **Reaction-First AI** | Generative sequence/structure models + active-site physics | Preserving catalytic geometry (`<1 Å` transition-state alignment) at `<60%` identity |
| **Molecular Biology** | Automated gene cloning, colony picking & host expression | Eliminating insoluble inclusion bodies across *E. coli*/yeast/cell-free hosts |
| **Kinetics & Stability** | Plate UV-Vis/fluorescence/LC-MS kinetics + nanoDSF (`Tm`) | Measuring true `kcat`/`Km` and solvent/oxidation stability rather than single-point activity |
| **GMP & IP/FTO** | Sequence-novelty patent screening + bioprocess fermentation | Meeting host-cell protein/DNA clearance and endotoxin specs for diagnostic/mRNA use |

- **Current SDL-OS Boundary:** SDL-OS covers baseline `ΔΔG` stability (`protein_stability_ddg_design`), biosecurity screening, and fed-batch bioreactor models, but lacks enzyme kinetics fitters, transition-state geometry gates, and FTO checks.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Capability Available Today |
| :--- | :--- |
| `sdl_structural_biologics` & `protein_stability_ddg_design` | Baseline protein stability (`ΔΔG`) design and structural biology evaluation hooks. |
| `sdl_biosecurity_screening` | Pre-synthesis DNA/sequence screening blocking ambiguous IUPAC codes and hazardous orders. |
| `/workbench/` & `sdl_bioreactor_fedbatch` | 96-well plate QC, SiLA 2 / OT-2 adapters, fed-batch bioreactor calculators, and human approval gates. |
| `sdl_reproducibility_ledger` & Governance | Tamper-evident `.zip` signed dossiers supporting enterprise tech transfer and IP provenance. |

### Missing Platform Primitives

- **Enzyme Kinetics Curve Fitting:** Dedicated Michaelis-Menten (`Vmax`, `Km`, `kcat/Km`), substrate-inhibition, and Arrhenius/thermal-inactivation fitters beyond SciPy IC50.
- **Transition-State & Catalytic Geometry Gates:** Active-site distance/angle restraint checks and QM/MM or MD catalytic-competence verification before gene synthesis.
- **Sequence-Novelty / FTO Screening:** Automated BLAST/MMseqs2 identity checks against patented enzyme databases paired with biosecurity screening.
- **DSF & Expression-Titer Ingestion:** Automated parsing of nanoDSF (`Tm`, `Tagg`) and SDS-PAGE/CE/SPR titer QC into closed-loop model retraining.
- **Host-Expression & Cell-Free Protocol Templates:** Standardized cloning, induction, and lysis-to-purification protocol recipes in `sdl_protocol_compiler`.

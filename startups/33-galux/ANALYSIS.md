# 33. Galux

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank** | #33 (AI-for-R&D Top 40) |
| **Funding** | $29M Series B (KRW 42B; KDB, InterVest, DAYLI Partners, PATHWAY, Yuanta, SL, Korea Inv. & Sec., Mirae Asset) |
| **Total Capital** | ~$47M (KRW 68B) total raised |
| **Domain** | Physics-informed AI *de novo* therapeutic antibody design |
| **Founder / Origin** | Prof. Cha-ok Seok (CEO, Seoul National University computational structural biology) |
| **Website** | `https://www.galux.co.kr` |
| **Primary Sources** | Galux press releases, bioRxiv *GaluxDesign* preprints, FirstWordPharma, Korea Biomedical Review, BusinessWire |

## 2. What They Do & Technical Approach

- **Business Model:** South Korean AI biologics company advancing internal monoclonal, multi-specific, and ADC pipelines alongside joint R&D agreements with global and Korean pharma partners.
- **Core Platform (*GaluxDesign*):**
  - Proprietary *de novo* antibody design engine combining deep learning structural/CDR modeling with physics-informed molecular energy refinement.
  - Performs zero-shot epitope-targeted design directly from scratch without relying on stochastic library panning or natural antibody sequence templates.
- **Public SOTA & Benchmarks (bioRxiv & Cryo-EM Disclosures):**
  - **Multi-Target De Novo Validation:** Generated functional *de novo* binders across **PD-L1, HER2, EGFR mutants, FZD7, ACVR2A/2B, ALK7, CD98hc, and IL-11** (including targets lacking prior experimental structures).
  - **Low-N Precision & Affinity:** Achieved **picomolar** binding affinities from minimal synthesis sets (**~50 AI designs per epitope**); cryo-EM of *de novo* anti-PD-L1 confirmed **~1.1 Å interface RMSD** despite low sequence identity to natural antibodies.

| Disclosure Boundary | Status |
| :--- | :--- |
| **Public** | *GaluxDesign* bioRxiv preprints, cryo-EM structural validation data (~1.1 Å RMSD), target list, and pharma partnership names. |
| **Undisclosed** | *GaluxDesign* model architecture/weights (closed), GPU training scale, patent serial numbers, and milestone financials for pharma deals. |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Reality & Build Requirements |
| :--- | :--- |
| **Structural & Physics Data** | Rooted in decades of SNU structural refinement/docking research (Seok lab CASP heritage) plus proprietary cryo-EM antibody-antigen complexes. |
| **GPU & Physics Compute** | Capital-efficient compute (~$47M raised) combining neural loop/structure generation with physics-based scoring and energy refinement. |
| **Wet-Lab Validation Loop** | Low-N deterministic validation (~50 designs/epitope) using recombinant expression, binding affinity assays, and cryo-EM structural confirmation. |
| **Pharma Partnerships** | **Celltrion** (multi-specifics), **Boehringer Ingelheim**, **AstraZeneca**, **LG Chem**, **GC Biopharma**, **Dong-A ST**, **HanAll**, **ISU Abxis**, **Y-Biologics**. |

- **Replication Threshold:** Replicating Galux's capital efficiency requires deep physics-based side-chain/loop refinement expertise coupled to neural *de novo* generators, plus trusted clinical co-development alliances across major pharma.

### Build Requirements Breakdown
- **Compute Infrastructure:** Capital-efficient GPU clusters pairing neural *de novo* antibody structure/sequence generation (*GaluxDesign*) with parallel physics-based scoring and loop refinement.
- **Data Engineering:** Seoul National University structural biology priors (Seok lab CASP refinement heritage) augmented by proprietary *de novo* cryo-EM antibody-antigen datasets.
- **Wet-Lab Loop:** Focused low-N deterministic validation (~50 designs/epitope) with recombinant IgG expression, SPR/BLI affinity measurements, and cryo-EM structural verification.
- **Commercial Funnel:** Joint R&D and clinical handoff partnerships (Celltrion multi-specifics, Boehringer Ingelheim, AstraZeneca, LG Chem, GC Biopharma, Dong-A ST, HanAll, ISU Abxis, Y-Biologics).

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **ADC & Biologics Calculators (`packages/sdl_adc_payload_lab`, `packages/sdl_biologics_lab`, `packages/sdl_structural_biologics`):** Baseline domain models aligned with Galux's expansion into monoclonals, multi-specifics, and ADCs.
- **Low-N Governed Design Loops (`/workbench/`, `packages/sdl_reproducibility_ledger`):** Supports bounded small-batch testing (~50 designs) with human approval gates and tamper-evident PROV-O dossiers.
- **Cross-Border Partner Federation (`packages/sdl_multi_lab_federation`, `deploy/docker-compose.prod.yml`):** Zero-shared-secret two-lab replication suited for joint R&D handoffs with Celltrion, LG Chem, or Boehringer Ingelheim.

### Missing Platform Primitives Needed to Power This Startup

| Gap Area | Current SDL-OS State | Missing Primitive Needed |
| :--- | :--- | :--- |
| **De Novo CDR-H3 Generator** | Workbench 09 emits protein-ligand co-folding specs | Epitope-conditioned *de novo* CDR loop generation and paratope scoring |
| **Physics Refinement Coupler** | RDKit ligand conformer strain only | Integrated side-chain packing + MD energy refinement coupled to neural proposals |
| **Multi-Specific & ADC Schema** | Separate `sdl_adc_payload_lab` & SMILES/chain schemas | Unified structural/developability representation for bispecifics & ADC linker-payloads |
| **Cryo-EM Map Verification** | 3Dmol.js static visualization only | Automated density-to-model validation (interface RMSD, buried surface area) |

### SDL-OS Readiness Summary
- **Ready Today:** Two-lab federated replication, bounded low-N design governance, ADC/biologics baseline calculators, PROV-O dossiers.
- **Build Priority:** Add *de novo* CDR-H3 generative hooks, physics refinement coupling, and cryo-EM interface RMSD verification.
- **Target Integration Workflow:**
  1. Specify target epitope and format (mAb, multi-specific, or ADC) via `09-cofolding-biodesign` + `sdl_adc_payload_lab`.
  2. Generate ~50 *de novo* candidates per epitope and run physics-based side-chain/loop refinement before wet-lab selection.
  3. Gate physical synthesis through human approval and record SPR/BLI + cryo-EM (~1.1 Å RMSD) validation in `sdl_reproducibility_ledger`.
  4. Replicate validated candidate dossiers across partner workspaces (`sdl_multi_lab_federation`) for clinical handoff.

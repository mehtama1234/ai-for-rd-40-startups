# 30 · Capable (Capable Labs) — Autonomous AI Peptide Drug Design

## 1. Snapshot

| Field | Detail |
| :--- | :--- |
| **Rank & Slug** | `#30` · `30-capable` |
| **Funding & Stage** | `$38M` Seed (late 2026; `$50M` total raised); preclinical IND-enabling |
| **Domain** | AI-designed peptide & nucleotide therapeutics via autonomous closed-loop lab |
| **Lead Investors** | Cathay Innovation & Abstract Ventures (co-leads), Fifty Years, HOF; angels incl. Andrej Karpathy, Fidji Simo, Joe Betts-LaCroix |
| **Website & Sources** | [capable.com](https://www.capable.com); Cathay Innovation, Dealroom, Wowtale, Ashby |

### Public vs. Undisclosed

- **Publicly Verified:** Founders (Isaak Freeman, Helena Rosengarten), `$38M` Seed (`$50M` total), `22,500 sq ft` Mission Bay lab, 24h design-to-data claim, and `CAPABLE-002` wakefulness peptide (`180g` batch synthesized).
- **Undisclosed / Proprietary:** AI agent orchestration architecture, peptide sequences and biological targets for `CAPABLE-002`, specific SPPS/HPLC hardware vendors, and unpublished papers or patent filings.

## 2. What They Do & Technical Approach

- **Core Thesis:** Compressing the `~4.5`-year discovery-to-candidate timeline down to months requires vertically integrating AI agent design, automated peptide synthesis, purification, cellular assays, and *in vivo* mouse testing under one roof.
- **Agentic AI & Peptide Design Stack:**
  - In-house **AI research agents** dynamically orchestrate specialized sequence/structure and potency predictors (drawing on diffusion architectures, graph neural networks, and property models) to propose modified or macrocyclic peptides.
  - Claims **24-hour** turnaround from digital peptide design to wet-lab experimental data.
- **Autonomous Wet Lab & Preclinical Pipeline (SOTA):**

| Component / Program | Demonstrated Capability or Milestone | Status |
| :--- | :--- | :--- |
| **Mission Bay Facility** | `22,500 sq ft` automated lab (SF, near UCSF) uniting synthesis, purification, cell assays & mouse testing | Operational |
| **CAPABLE-002** | Novel **wakefulness peptide** safely reducing sleep need / extending alertness; `180g` multi-species batch synthesized | IND-enabling safety/tox |
| **Exploratory Programs** | Exercise-mimetic peptides and additional metabolic/neurological modalities | Preclinical discovery |

- **Papers & Patents:**
  - No peer-reviewed papers or published patent families disclosed yet under Capable Labs.
  - Agent routing, automated SPPS hardware integration, and `CAPABLE-002` sequence/receptor target details are held as trade secrets or pending filings.
  - Design methodology draws broadly on open peptide-diffusion, GNN potency-prediction, and automated SPPS literature rather than public in-house preprints.

## 3. Competitive Moat & What It Takes to Build It

- **Vertical Design-Make-Test Speed:** Eliminating external CRO synthesis handoffs (typically weeks per peptide library) lets AI agents train on real proteolysis, permeability, and *in vivo* PK/PD feedback in days.
- **Automated Synthesis & Scale-Up:** Mastering parallel SPPS, non-canonical amino acids, head-to-tail/disulfide cyclization, automated preparative HPLC, and multi-hundred-gram preclinical batch scale (`180g` already demonstrated).
- **Clinical & IND Path:** Peptides face rapid renal clearance, protease degradation, immunogenicity, and CNS blood-brain-barrier delivery challenges; IND requires multi-species tox, PK/PD modeling, and CMC impurity profiling.
### What It Takes to Build

| Stack Layer | Core Requirement | Operational Bottleneck |
| :--- | :--- | :--- |
| **Automated SPPS** | Parallel peptide synthesizers + cleavage/cyclization stations | Coupling efficiency & epimerization control for non-canonical/macrocyclic chains |
| **Purification & QC** | Automated preparative HPLC + analytical LC-MS gating | Clearing `>95%` purity thresholds within 24h without human manual peak picking |
| **Cell & *In Vivo* Loop** | Robotic receptor assays + rodent behavioral/sleep telemetry | Synchronizing multi-day *in vivo* readouts with rapid *in vitro* agent iterations |
| **IND & CMC Scale** | `100g+` batch synthesis, impurity profiling, multi-species tox | Solving short plasma half-life, proteolytic instability, and CNS delivery |

- **Current SDL-OS Boundary:** SDL-OS already enforces biosecurity IUPAC checks and compiles OT-2/SiLA 2 protocols in simulation, but lacks SPPS/HPLC hardware drivers, HELM peptide graphs, and *in vivo* telemetry ingestion.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers

| SDL-OS Primitive | Capability Available Today |
| :--- | :--- |
| `sdl_peptide_macrocycle` & `sdl_biosecurity_screening` | Baseline peptide macrocycle design scaffolds and IUPAC/sequence pre-synthesis screening. |
| `sdl_protocol_compiler` & `sdl_hardware_in_the_loop` | Protocol compilation, physical-mistake checks, and OT-2/SiLA 2 rehearsal twins. |
| `/workbench/` & `sdl_pbpk_dosing` | 96-well plate QC, SciPy EC50/IC50 curve fitting, and baseline PBPK dosing models. |
| `sdl_autonomous_lab` & Governance | Governed choose-run-record cycles, blocking human approval, and `.zip` signed dossiers. |

### Missing Platform Primitives

- **SPPS & Preparative LC-MS Purity Gate:** Instrument adapters for automated peptide synthesizers, cleavage/cyclization recipes, and automated LC-MS purity gating before bioassay.
- **Non-Canonical Sequence Chemistry:** HELM / monomer-library representation beyond standard 20-AA strings (D-amino acids, stapling, PEG/lipid conjugation) in RDKit/workbench UI.
- **Peptide ADME & *In Vivo* Telemetry:** Plasma half-life/protease stability fitters and rodent sleep/EEG or behavioral telemetry ingestion into `sdl_reproducibility_ledger`.
- **24h Closed-Loop Scheduler:** Multi-instrument dependency DAGs coupling synthesis queue → LC-MS QC → cell assay → next-round agent budget automatically.
- **Batch Scale-Up & Impurity Lineage:** Linking discovery well-level QC to `100g+` GLP toxicology batch analytical profiles.

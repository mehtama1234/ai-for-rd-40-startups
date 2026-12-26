# Cluster 03 Synthesis · Small Molecules, Nature-Derived Drugs, Peptides & Enzymes

## 1. Portfolio Snapshot

| Rank | Startup | Funding | Modality / Core Bet | Primary Validation Loop |
| :--- | :--- | :--- | :--- | :--- |
| `#07` | **Enveda Biosciences** | `$311M` Series E | Natural-product small molecules (`PRISM`, `MS2Mol`) | Plant/microbe extracts → LC-MS/MS → bioassays → Ph1/2 |
| `#18` | **Proxima** *(ex-VantAI)* | `$80M` Seed | Proximity drugs / glues / PROTACs (`NeoLink`, `Neo-1`) | In-cell XL-MS restraints → ternary design → degradation |
| `#25` | **Fathom Therapeutics** | `$55M` Series A | Dynamic small molecules (`Microcosmos` QM+MD+AI) | 10,000x MD/QM rollouts → cryptic pockets → lab-in-the-loop |
| `#30` | **Capable** | `$38M` Seed | Autonomous peptide therapeutics (`CAPABLE-002`) | AI agents → automated SPPS/purification → *in vivo* (24h) |
| `#40` | **Biomatter** | `$18M` Series A | *De novo* enzymes (`ProteinGAN`, `Intelligent Architecture`) | Generative + physics design → expression/kinetics → GMP |

## 2. Shared State of the Art (SOTA), Papers & Patents

- **Shift from Static PDB to Native Dynamic & Experimental Priors:** All 5 startups reject static crystal-structure-only AI. They anchor generative models in richer physical observables:
  - **MS/MS spectral tokenization:** Enveda's `PRISM` (`>1.2B` spectra / `85B` tokens) and `MS2Mol` (ChemRxiv 2023), running alongside academic benchmarks like *DreaMS*.
  - **In-cell cross-linking distance restraints:** Proxima's `NeoLink` XL-MS proteomics feeding `Neo-1` (March 2025) to resolve transient ternary E3–target complexes.
  - **QM-calibrated MD trajectories:** Fathom's `Microcosmos` (Anton/Schrödinger/Silicon lineage) targeting `10,000x` speedup over classical MD/FEP for cryptic pockets and allostery.
  - **Autonomous wet-lab compression:** Capable's 22,500 sq ft closed-loop SPPS-to-mouse pipeline claiming 24h design-to-data turnaround.
  - **Reaction-first sequence + physics co-design:** Biomatter's `ProteinGAN` (*Nature Machine Intelligence*, 2021) and `Intelligent Architecture` / `LYNX`.
- **Public vs. Trade-Secret Disclosure:** Only Enveda (`MS2Mol` ChemRxiv, PRISM disclosures) and Biomatter (`ProteinGAN`, Repecka et al. 2021) anchor in peer-reviewed/preprint publications. Proxima, Fathom, and Capable treat model weights, proprietary datasets (XL-MS, neural potentials, SPPS agent recipes), and early patent claims as trade secrets until clinical or pharma-partner milestones.
- **Commercial & Clinical Proof:** Natural-product and enzyme plays already show downstream traction (`ENV-294` Ph1b 85% EASI reduction; Thermo Fisher *SuperScript V* RT & mRNA enzymes), while proximity/dynamics/autonomous-peptide platforms secure major pharma alliances (J&J, BMS, Sanofi, Halda) or preclinical scale (`CAPABLE-002` `180g` batch).

## 3. Common Platform Needs & SDL-OS (`ai-for-sciences-gh`) Fit

### What SDL-OS Already Covers
- **Cheminformatics & Assay QC (`/workbench/`):** RDKit 2D checks, SciPy IC50 fitting, 96-well plate QC, `sdl_pbpk_dosing`, and `sdl_biosecurity_screening`.
- **Domain Scaffolds:** `sdl_ms2_elucidation` (`04-metabolomics-ms2`), `sdl_protac_design` (`09-cofolding-biodesign`), `sdl_3d_docking_strain`, `sdl_peptide_macrocycle`, `sdl_structural_biologics`, and `protein_stability_ddg_design`.
- **Execution & Governance:** `sdl_protocol_compiler`, OT-2 / SiLA 2 rehearsal twins, Benchling exports, blocking human approval gates, and tamper-evident `.zip` signed dossiers.

### Top Shared Platform Gaps Across Cluster 03
1. **Rich Analytical Instrument Adapters (Beyond CSV/Plate Readers):** All 5 depend on high-dimensional analytical readouts—LC-MS/MS `.mzML`/`.raw` (Enveda), XL-MS distance restraints & TMT proteomics (Proxima), SPR/HDX-MS/ITC kinetics (Fathom), preparative LC-MS peptide purity (Capable), and nanoDSF/Michaelis-Menten kinetics (Biomatter). SDL-OS needs native parsers, FDR/purity gates, and non-Hill curve fitters (`kcat/Km`, hook-effect `α`, `kon/koff`, `Tm`).
2. **Dynamic & Restraint-Driven Modeling Provenance:** Current SDL-OS chemistry/protein checks are largely single-conformer (`ddG`, conformer strain, 2D RDKit). Cluster 03 needs first-class tracking for MD ensembles and FEP `ΔΔG` convergence, experimental XL-MS/MS2 distance or fragment restraints, catalytic transition-state geometry gates, and non-canonical peptide monomer graphs (HELM).
3. **Multi-Stage Synthesis-to-Assay Lineage & Closed-Loop Scheduling:** From botanical extract fractionation (Enveda) and parallel SPPS/HPLC (Capable) to gene cloning/expression (Biomatter), workflows span multi-day synthesis → purification → QC → bioassay DAGs. SDL-OS needs split-pool sample lineage graphs and active-learning calibration gates before committing automated synthesis spend.

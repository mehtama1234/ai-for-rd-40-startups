# 02. Isomorphic Labs

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank** | #2 (AI-for-R&D Top 40) |
| **Funding** | $5.0B Series C (Nov 2026; Greenoaks, Sequoia, a16z, Alphabet) |
| **Prior Capital** | $2.1B Series B (May 2026), $600M external round; >$7.7B total raised |
| **Estimated Valuation** | ~$50B reported estimate (Pharmaphorum) |
| **Domain** | AI-first small-molecule & biologics rational drug design |
| **Leadership / Origin** | Sir Demis Hassabis (CEO); Google DeepMind spin-out |
| **Website** | `https://www.isomorphiclabs.com` |
| **Primary Sources** | *Nature* (AF3, May 2024), *IsoDDE Technical Report* (Feb 2026 PDF), FierceBiotech, Pharmaphorum |

## 2. What They Do & Technical Approach

- **Business Model:** Advances wholly-owned internal oncology/immunology pipelines alongside multi-target pharma co-development alliances rather than selling SaaS or API access.
- **Core Architecture (AlphaFold 3 -> IsoDDE):**
  - **AlphaFold 3 (May 2024, *Nature*):** Unified diffusion architecture co-folding proteins, DNA, RNA, small-molecule ligands, ions, and covalent modifications.
  - **IsoDDE (Isomorphic Drug Design Engine, Feb 2026):** Proprietary simulation and generative suite extending beyond AlphaFold 3 to generalize out-of-distribution, model induced-fit receptor flexibility, and open cryptic pockets.
- **Public SOTA & Benchmarks (*IsoDDE Technical Report*, Feb 2026):**
  - **Out-of-Distribution Docking:** More than doubles AlphaFold 3 pose accuracy on the *Runs N' Poses* protein-ligand generalization benchmark.
  - **Cryptic Pockets:** Predicts novel ligandable binding pockets directly from amino acid sequence alone without prior bound-ligand templates.
  - **Biologics & Antibodies:** Sets SOTA on *FoldBench* antibody-antigen interface docking and CDR-H3 loop conformation prediction.
  - **Binding Affinity:** Reports small-molecule affinity predictions exceeding traditional physics-based Free-Energy Perturbation (FEP) baselines.

| Disclosure Boundary | Status |
| :--- | :--- |
| **Public** | AlphaFold 3 *Nature* paper (DeepMind non-commercial code/weights), *IsoDDE Technical Report* PDF (`storage.googleapis.com/isomorphiclabs-website-public-artifacts/isodde_technical_report.pdf`), Lilly/Novartis deal headlines. |
| **Undisclosed** | IsoDDE model weights/architecture, training data mix, TPU/GPU cluster sizing, internal drug candidate structures, and specific preclinical patent filings. |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Reality & Build Requirements |
| :--- | :--- |
| **Structural & Training Data** | Combines public PDB/MSA corpora with Alphabet-scale synthetic conformational ensembles, physics trajectories, and pharma partner assay feedback. |
| **GPU / TPU Training Scale** | Requires massive multi-node Alphabet TPU and H100-class clusters to train all-atom diffusion transformers and affinity predictors at scale. |
| **Wet-Lab Validation Loop** | Hybrid execution: internal preclinical chemistry/biology labs plus partner assay generation (exact internal robotic throughput is undisclosed). |
| **Pharma Partnerships** | **Eli Lilly** ($45M upfront, up to $1.7B milestones); **Novartis** ($37.5M upfront, up to $1.2B milestones, expanded 2025); alliances with **J&J** and **Merck & Co**. |

- **Replication Threshold:** Rebuilding an IsoDDE-class moat requires >$500M+ in compute/talent, automated MD/FEP synthetic trajectory generation for out-of-distribution generalization, and multi-target pharma co-development feedback loops.

### Build Requirements Breakdown
- **Compute Infrastructure:** Multi-node Alphabet TPU v5p/Trillium or NVIDIA H100/B200 clusters with high-bandwidth NVLink/ICI for all-atom diffusion training.
- **Data Engineering:** Automated PDB curation, MSA pipelines (MMseqs2/Jackhmmer), and synthetic molecular-dynamics trajectories covering induced-fit/cryptic conformations.
- **Wet-Lab Loop:** Medicinal chemistry synthesis + biophysical SPR/ITC affinity + X-ray/cryo-EM co-crystal determination across oncology and immunology targets.
- **IP & Clinical Governance:** Clean separation between proprietary candidate IP (oncology/immunology) and milestone-bearing co-development programs (Lilly, Novartis, J&J, Merck).

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Co-Folding Specs & Strain Pre-Check (`workbenches/09-cofolding-biodesign`):** Emits AlphaFold 3 JSON and Boltz-2 YAML specs, runs RDKit ETKDGv3/MMFF94 ligand strain checks, and stores `ipTM`/`pTM`/`pKd` scores.
- **Small-Molecule SAR & Safety (`workbenches/01-drug-discovery`, `packages/sdl_biosecurity_screening`, `packages/sdl_3d_docking_strain`):** RDKit activity cliffs, MMPA, Murcko scaffolds, biosecurity gate, and tamper-evident PROV-O/zip dossiers.
- **Enterprise Isolation & Auditability (`packages/sdl_reproducibility_ledger`, Postgres 16 RLS):** `66` RLS-isolated tables and 21 CFR Part 11-oriented sign-off trails suited for multi-partner pharma programs.

### Missing Platform Primitives Needed to Power This Startup

| Gap Area | Current SDL-OS State | Missing Primitive Needed |
| :--- | :--- | :--- |
| **Live GPU Co-Folding** | Emits static AF3 JSON / Boltz-2 YAML + surrogate score | Slurm/K8s GPU scheduler executing all-atom diffusion co-folding live |
| **Cryptic Pocket & FEP Loop** | RDKit conformer strain only (`compute_conformer_strain_rdkit`) | Live OpenMM/FEP simulation engine + induced-fit ensemble active learning |
| **Physical Assay Ingestion** | OT-2 / SiLA 2 rehearsal twins; manual CSV/JSON upload | Automated CRO/internal robotics drivers for SPR/ITC, ADMET, and cryo-EM |
| **Partner IP Partitioning** | Single-workspace RLS (`66` tables) | Structure-level IP ledger segregating internal hits vs. Lilly/Novartis/J&J IP |

### SDL-OS Readiness Summary
- **Ready Today:** Pre-flight biosecurity/SMILES gating, RDKit SAR triage, AF3/Boltz spec export, PROV-O audit bundles.
- **Build Priority:** Wire `sdl_multifidelity` and `sdl_foundation_lab_router` to live multi-node GPU co-folding + OpenMM/FEP queues.
- **Target Integration Workflow:**
  1. Ingest target UniProt + candidate ligand series into `01-drug-discovery` & `09-cofolding-biodesign`.
  2. Dispatch live co-folding + cryptic pocket jobs to external GPU cluster via `sdl_foundation_lab_router`.
  3. Escalate top-scoring poses to OpenMM/FEP verification and human-approved synthesis/SPR queues.
  4. Partition resulting assay labels by partner workspace (`sdl_reproducibility_ledger`) for model calibration.

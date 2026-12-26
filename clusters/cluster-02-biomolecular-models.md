# Cluster 02: Biomolecular, Protein & Antibody Foundation Models

**Scope:** #02 Isomorphic Labs ($5B Series C), #06 Chai Discovery ($400M Series C), #15 Boltz ($110M Series A), #16 Aureka Biotechnologies ($100M Series B), #33 Galux ($29M Series B).

## 1. Shared SOTA & Technical Trajectory

| Dimension | Industry SOTA Across Cluster 02 |
| :--- | :--- |
| **Structure -> Affinity** | Shifted from static co-folding (*AlphaFold 3*, *Chai-1*, *Boltz-1*) to joint structure + binding affinity & cryptic pocket modeling (*IsoDDE*, *Boltz-2* at >1,000x FEP speed). |
| **Zero-Shot De Novo Antibodies** | Epitope-conditioned *de novo* CDR design now achieves picomolar affinities and atomic cryo-EM accuracy (0.4–1.7 Å RMSD) from tiny wet-lab batches (<=20–50 designs/target: *Chai-2*, *GaluxDesign*, *AuraBind*). |
| **Open Core vs. Closed IP** | Base co-folders are open-licensed (*Boltz-1/2* MIT, *Chai-1* Apache 2.0, *OpenDDE-v2* open source), while *de novo* antibody generators and affinity engines (*IsoDDE*, *Chai-2/3*, *AuraIDE*, *GaluxDesign*) remain closed/gated. |
| **Wet-Dry Loop Split** | Two distinct archetypes: (1) low-N deterministic validation + pharma co-dev (Chai, Galux, Isomorphic) and (2) high-throughput automated yeast evolution / single-cell loops (Aureka AHEAD). |

## 2. Key Public Papers, Releases & IP Posture

- **Isomorphic Labs:** *AlphaFold 3* (*Nature*, May 2024); *IsoDDE Technical Report* (Feb 2026 PDF — >2x AF3 on *Runs N' Poses*, *FoldBench* Ab-Ag SOTA, FEP-exceeding affinity). Internal pipeline/engine patents undisclosed.
- **Chai Discovery:** `chaidiscovery/chai-lab` (*Chai-1*, Apache 2.0); *Chai-2* bioRxiv preprints (52 zero-PDB antigens including GPCRs, 16% Ab/Nb hit rate, 68% miniproteins, cryo-EM 0.4–1.7 Å RMSD). *Chai-2/3* weights closed.
- **Boltz:** `jwohlwend/boltz` (*Boltz-1* Nov 2024, *Boltz-2* Jun 2025 with Recursion, MIT License; CASP16 & MF-PCBA SOTA). Commercial *BoltzMol-1* / *BoltzProt-1* closed; customer-owned output IP.
- **Aureka Biotechnologies:** *OpenDDE* / *OpenDDE-v2* (GitHub/arXiv, *FoldBench-AB* SOTA); *AIntibody* Challenge 1 winner (*Nature Biotechnology*, 94.7 pM *AuraBind*); UCI *AHEAD* yeast hypermutation (*Nature Chem. Biol.* 2021).
- **Galux:** *GaluxDesign* bioRxiv preprints (zero-shot *de novo* binders across PD-L1, HER2, EGFR, IL-11, ALK7; ~1.1 Å cryo-EM interface RMSD); deep pharma co-dev roster (Celltrion, Boehringer Ingelheim, AstraZeneca, LG Chem).

## 3. Common Platform Needs vs. SDL-OS (`ai-for-sciences-gh`)

SDL-OS already provides strong **pre-flight governance, spec generation, and chem-bio guardrails** (`09-cofolding-biodesign` Boltz-2/AF3 spec emitters, `01-drug-discovery` RDKit SAR/MMPA, `sdl_biosecurity_screening`, PROV-O/zip tamper-evident dossiers, Postgres 16 RLS multi-tenancy, and `05-hypothesis-factory` sealed evals). However, powering any Cluster 02 startup requires closing **five shared platform gaps**:

1. **Managed Multi-Node GPU Inference & Training Mesh:** Replace static YAML/JSON spec generation with live `bfloat16` A100/H100 orchestration (Slurm/K8s) for `boltz`, `chai-lab`, `OpenDDE-v2`, and fast ColabFold/MMseqs2 MSA caching.
2. **Epitope-Conditioned Antibody & Biologics Tooling:** Add IMGT/Chothia CDR numbering, *de novo* CDR-H3 sampling, scFv-to-IgG1 reformatting, humanness/aggregation developability scoring, and multi-specific/ADC conjugation schemas.
3. **Physics-Coupled Refinement & FEP Escalation:** Wire `sdl_multifidelity` to live OpenMM/MD side-chain refinement, cryptic-pocket sampling, and automated FEP verification for high-priority affinity candidates.
4. **Physical Wet-Lab Assay & Structural Ingestion:** Extend beyond OT-2/SiLA 2 rehearsal twins to ingest SPR/BLI kinetics (KD/kon/koff), FACS/single-cell VH-VL NGS (AHEAD loops), and cryo-EM/X-ray interface RMSD verification.
5. **Closed-Loop Active-Learning & IP Partitioning:** Automate wet-lab hit/miss conversion into LoRA/fine-tuning datasets while enforcing workspace-level chemical/sequence IP isolation across pharma partnerships.

# 15. Boltz

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank** | #15 (AI-for-R&D Top 40) |
| **Funding** | $110M Series A (Bessemer Venture Partners, a16z, Amplify, Zetta, Obvious, Greycroft, F-Prime, Hummingbird, Benchling) |
| **Total Capital** | ~$138M total raised |
| **Domain** | Open-core biomolecular structure + affinity foundation models & managed discovery API |
| **Founders / Origin** | Gabriele Corso, Jeremy Wohlwend, Saro Passaro; MIT CSAIL & Jameel Clinic spin-out (Boltz PBC) |
| **Website** | `https://boltz.bio` |
| **Primary Sources** | GitHub (`jwohlwend/boltz`), MIT / Jameel Clinic releases, Recursion *Boltz-2* release, Finsmes, Takeda news |

## 2. What They Do & Technical Approach

- **Business Model:** Public-benefit AI platform provider (**Boltz Lab** UI + usage-based API) plus enterprise pharma collaborations; explicitly guarantees customers retain **100% IP ownership** of generated molecules.
- **Model Evolution (Open Core + Commercial Extensions):**
  - **Boltz-1 (Nov 2024, MIT License):** First fully open-source (code, weights, training pipeline) model matching AlphaFold 3 structural accuracy across proteins, RNA, DNA, modified residues, and ligands.
  - **Boltz-2 (Jun 2025, MIT License, co-developed with Recursion):** Jointly predicts 3D complex structures *and* small-molecule binding affinities in a single forward pass.
  - **Commercial Pipelines (2026):** Proprietary **BoltzMol-1** (small-molecule hit discovery) and **BoltzProt-1** (protein binder design) delivered via *Boltz Lab* with LLM agentic harnesses.
- **Public SOTA & Benchmarks:**
  - **FEP-Class Affinity at Scale:** *Boltz-2* approaches physics-based Free-Energy Perturbation (FEP) correlation while running **>1,000x faster** (seconds vs. hours).
  - **CASP16 & Screening:** Top-tier experimental affinity correlation on the **CASP16** challenge (>140 complexes) and **MF-PCBA** retrospective virtual screening, beating classical docking and standard ML scoring.

| Disclosure Boundary | Status |
| :--- | :--- |
| **Public** | *Boltz-1* and *Boltz-2* code, weights, and training pipelines (MIT License on GitHub), CASP16/MF-PCBA benchmarks, customer IP ownership policy. |
| **Undisclosed** | *BoltzMol-1* and *BoltzProt-1* architectures/weights, internal GPU cluster capacity, and proprietary affinity datasets beyond public/Recursion sets. |

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Reality & Build Requirements |
| :--- | :--- |
| **Structural & Affinity Data** | Built on public PDB/ChEMBL/BindingDB/PCBA corpora plus co-development calibration data (e.g., **Recursion**) for experimental affinity modeling. |
| **GPU Training & Serving** | Requires multi-node GPU training for joint structure-affinity diffusion and low-latency batched GPU serving for high-throughput virtual screening APIs. |
| **Wet-Lab Validation Loop** | Asset-light internal wet lab; validates via strategic data/compute partners (Recursion, top-20 pharma) and blinded benchmarks (CASP16, MF-PCBA). |
| **Pharma Partnerships** | Commercial contracts with multiple top-20 pharma companies including **Pfizer**, **GSK**, **Takeda**, and **Bristol Myers Squibb**; backed by **Benchling**. |

- **Replication Threshold:** Because Boltz-1/2 are MIT-licensed, the defensible moat shifts to low-latency batched GPU serving, MSA caching, Recursion-scale affinity calibration, and enterprise Benchling/pharma workflow lock-in.

### Build Requirements Breakdown
- **Compute Infrastructure:** Multi-node GPU training clusters for joint structure-affinity modeling plus autoscaling batched inference workers for *Boltz Lab* API SLAs.
- **Data Engineering:** Standardized public binding corpora (PDB, ChEMBL, BindingDB, MF-PCBA) paired with Recursion-scale experimental affinity calibration sets.
- **Wet-Lab Loop:** Asset-light internal wet lab; empirical validation runs through Recursion co-development, CASP16 blinded benchmarks, and pharma partner pipelines.
- **Enterprise Distribution:** Usage-based *Boltz Lab* SaaS/API (`boltz.bio`) integrated with Benchling and pharma discovery stacks (Pfizer, GSK, Takeda, BMS) with customer-owned IP.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Boltz-2 Spec Emitter (`workbenches/09-cofolding-biodesign`):** Generates Boltz-2 YAML files directly from UniProt IDs + ligand SMILES, paired with RDKit conformer strain checks and PROV-O provenance dossiers.
- **Virtual Screening Triage (`workbenches/01-drug-discovery`, `packages/sdl_common`):** PubChem/ChEMBL clients, Murcko scaffold diversity, MMPA, and activity cliffs for downstream hit selection.
- **Agentic & Zero-Retention Governance (`packages/sdl_sovereign_governance`, `packages/sdl_sdk`):** 100 MCP tools and BYOD workspace isolation align directly with Boltz PBC's customer-owned IP guarantees.

### Missing Platform Primitives Needed to Power This Startup

| Gap Area | Current SDL-OS State | Missing Primitive Needed |
| :--- | :--- | :--- |
| **Live Boltz-2 GPU Batch Runner** | Workbench 09 writes YAML specs + surrogate `pKd` | Live GPU worker queue executing `boltz predict` at 10^4–10^6 ligand scale |
| **Fast MSA Cache / Target Vault** | UniProt ID lookup only; no MSA generation | Pre-computed ColabFold/MMseqs2 MSA caching for second-scale screening SLAs |
| **FEP Escalation Router** | `packages/sdl_multifidelity` not wired to MD/FEP | Automated escalation of top Boltz-2 `pKd` hits to OpenMM/FEP verification |
| **Metered SaaS & Benchling Sync** | Benchling export exists in `/workbench/` | Bidirectional Benchling registry sync + per-workspace GPU/token metering |

### SDL-OS Readiness Summary
- **Ready Today:** Boltz-2 YAML generation, RDKit conformer strain pre-checks, ChEMBL/PubChem SAR, zero-retention BYOD governance.
- **Build Priority:** Mount live `boltz` GPU batch inference + MMseqs2 MSA cache behind Workbench 09's `/api/cofold/predict` endpoint.
- **Target Integration Workflow:**
  1. Generate and validate Boltz-2 YAML specs + RDKit conformer strain in `09-cofolding-biodesign`.
  2. Resolve target MSAs from cached MMseqs2 vault and fan out batched `boltz predict` GPU jobs.
  3. Filter `ipTM` + `pKd` hits through `01-drug-discovery` Murcko/MMPA triage and escalate top hits to FEP.
  4. Sync customer-owned molecules to Benchling with metered workspace billing and PROV-O receipts.

# Cluster 06 Synthesis — Materials Discovery, Chemistry R&D Platforms & Bio-AI Labs

## 1. Cluster Roster & Capital Concentration

| Rank | Startup | Focus | Funding | Core Artifact / SOTA |
| :--- | :--- | :--- | :--- | :--- |
| **#05** | **CuspAI** | Inverse materials / MOFs (DAC, PFAS) | $450M Series B ($2.6B val) | **MIRA** + MOFGEN diffusion-LLM-MD cascade; OpenDAC |
| **#24** | **Albert Invent** | Chemistry-native ELN/LIMS & formulation AI | $55M Series B | **Valence** retrieval (45x on **FormBench**), **Breakthrough** DoE |
| **#27** | **Orbital Industries** | Universal MLIPs -> PFAS-free cooling & DCs | $50M Series B ($16M Series A) | **Orb-v2/v3** (`arXiv:2410.22570`, `2504.06231`), LINUS pretraining |
| **#28** | **Inherent** | Self-improving AI scientist agents | $50M Seed | **Faraday 27B** RL agent; **Replica** (310 paper-replication tasks) |
| **#37** | **Converge Bio** | Generative biologics & single-cell AI | $25M Series A | **ConvergeAB** (biobetter Cetuximab), **ConvergeCELL**, Patent Extractor |

## 2. Shared Technical SOTA & Public Papers / Artifacts

1. **Diffusion + MLIP Acceleration over Raw DFT:** CuspAI (MOF diffusion + MD screening) and Orbital (`Orb-v2/v3`, Matbench Discovery ~0.911 F1, >10x latency drop via LINUS diffusion pretraining) replace slow ab initio DFT loops with MLIP/diffusion pre-filters before high-cost quantum or wet-lab verification.
2. **Domain-Specific Retrieval & Patent Mining:** Both Albert Invent (*FormBench* arXiv + *Valence* for 0.1% formulation deltas) and Converge Bio (*Patent Extractor* for US/EP/WO antibody CDRs & assays) prove generic LLM embeddings fail on dense chemical/patent data; structured multimodal extraction is table stakes.
3. **Long-Horizon Agentic RL & Closed-Loop Verification:** Inherent (*Replica* 310-task benchmark, *Faraday 27B* RL) and CuspAI's agentic synthesis routing (A*STAR) treat scientific workflows as verifiable multi-step loops rather than single-shot Q&A.
4. **Verticalization & Workflow Capture:** Orbital (selling physical PFAS-free cooling hardware) and Albert (owning the ELN/LIMS/SDS system of record) capture high-margin physical/enterprise budgets rather than pure API tokens.

## 3. Public vs. Undisclosed Patterns

- **Public:** Foundation MLIP weights/papers (Orb-v2/v3), retrieval/replication benchmarks (*FormBench*, *Replica*), preprints (*ConvergeAB*/*ConvergeCELL*), and open datasets (`OAS-unpaired`, OpenDAC).
- **Undisclosed:** Commercial formulation datasets (Albert enterprise tenants), proprietary generative weights (CuspAI MIRA, ConvergeAB, Orb-v4), RL reward-shaping recipes (Inherent), and filed industrial patents (PFAS-free coolants, DAC sorbents).

## 4. Common Platform Needs & SDL-OS (`ai-for-sciences-gh`) Gap Map

SDL-OS already provides strong foundations—**materials/electrolyte domain coverage, 40 deterministic calculators, Benchling/LIMS exports, and multi-tenant Postgres RLS**—but all 5 startups expose shared missing primitives:

| Shared Platform Primitive | Startups Requiring It | Current SDL-OS Gap & Build Priority |
| :--- | :--- | :--- |
| **1. GPU Simulation & Generative Runner (MLIP / Diffusion / pLM)** | CuspAI, Orbital, Converge Bio | **P0:** Add containerized ASE/GPU microservice for universal MLIPs (`Orb-v3`), 3D crystal/antibody diffusion, and trajectory caching. |
| **2. Chemistry/Bio-Native Patent & Literature Evidence Graph** | Albert Invent, Converge Bio, CuspAI | **P0:** Build OCR/table-aware patent & PDF extractor indexing formulations (wt%), Markush/CDRs, and numeric assay tables. |
| **3. Verifiable Agent Sandbox & Hypothesis/RL Ledger** | Inherent, CuspAI, Albert Invent | **P1:** Add ephemeral code/calc execution sandboxes, negative-result ledgers, and verifiable reward/benchmark harnesses. |
| **4. Mixture/Process Ontology & Active-Learning DoE** | Albert Invent, Orbital, CuspAI | **P1:** Extend schema beyond single SMILES/CIFs to multi-component recipes, processing conditions, lot lineage, and constrained Bayesian DoE. |
| **5. External Foundry / Test-Rig Telemetry Protocol** | CuspAI, Orbital, Converge Bio | **P2:** Standardize async dispatch & return-payload ingestion (XRD/BET, thermal-rig, ELISA/SPR) with partner-scoped RLS enclaves. |

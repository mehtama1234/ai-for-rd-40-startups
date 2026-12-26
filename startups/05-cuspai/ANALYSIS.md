# 05 — CuspAI

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank / Slug** | `#05` / `05-cuspai` |
| **Funding** | **$450M Series B** at **$2.6B valuation** |
| **Lead Investors** | Kleiner Perkins, NEA (co-leads) |
| **Additional Investors** | Bezos Expeditions, Lux Capital, AMD Ventures, Glade Brook Capital Partners, Temasek |
| **Domain** | Inverse AI materials discovery: DAC/CO2 capture, PFAS water remediation, semiconductors |
| **Founders & HQ** | Dr. Chad Edwards (CEO, ex-Quantinuum/BASF), Prof. Max Welling (CTO, UvA/ex-MSR AI4Science) · Cambridge, UK |
| **Advisors & Partners** | Advisors: Geoffrey Hinton, Yann LeCun · Partners: Meta (*OpenDAC*), Kemira, Samsung, Hyundai, NVIDIA, A*STAR |
| **Website / Sources** | https://cusp.ai · Company press releases, OpenDAC/Kemira/A*STAR disclosures, MOF diffusion lineage |

## 2. What They Do & Technical Approach

CuspAI builds an "AI search engine for the material world" (**MIRA** platform) paired with a global **AI Materials Foundry** linking GPU compute, atomistic simulation, and autonomous synthesis labs.

### Inverse-Design & Screening Pipeline
- **Property Query:** Users specify target binding affinity, selectivity, porosity, or thermal/chemical stability.
- **LLM Scoping:** Language models propose candidate metal nodes, organic linkers, and MOF chemical families.
- **3D Crystal Diffusion (`MOFGEN`-style):** Generative diffusion models assemble primitive MOF topologies and 3D crystal lattices.
- **Quantum & MD Filtering:** Automated agentic layers screen candidates for structural validity, MD thermodynamic stability, and synthetic accessibility.
- **Industrial Scale:** Screened virtual spaces up to **300 trillion** structures (Kemira PFAS program) before routing top hits to autonomous synthesis (A*STAR Singapore).

### Public vs. Undisclosed

| Dimension | Publicly Disclosed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models** | MIRA/Foundry framing, MOFGEN diffusion+LLM loop concepts, Welling equivariant/VAE lineage | Commercial MIRA & MOFGEN weights, training corpora, filter thresholds |
| **DFT / MD Sim** | Physics-based MD/QM screening; *OpenDAC* collaboration with Meta | Exact DFT functionals, force-field choices, GCMC adsorption parameterization |
| **ELN / LIMS** | Orchestrates external partner SDLs rather than selling standalone ELN SaaS | Internal Foundry orchestration schemas and lab handoff APIs |
| **Papers & Patents** | Academic precursors in MOF generative diffusion & LLM+GNN property screening | Private patent applications held corporately or under bilateral JVs |

## 3. Competitive Moat & What It Takes to Build It

### Core Defensibility
- **Closed-Loop Foundry Network:** Co-development JVs (Meta, Samsung, Hyundai, Kemira, A*STAR) convert virtual candidates into proprietary wet-lab adsorption and stability data.
- **Compute-Scale Filtering:** Pruning $10^{14}$ virtual MOFs requires tightly coupled diffusion samplers, NVIDIA/AMD GPU clusters, and low-latency stability gates.
- **Scientific Credibility:** Combines industrial chemistry/quantum execution (Edwards) with foundational generative ML authority (Welling, Hinton, LeCun).

### What It Takes to Build a Competing Stack
- **Multi-Stage Generative + MLIP Funnel:** Cheap relaxation and energy-above-hull filters to reject hallucinated/unstable CIFs prior to DFT.
- **High-Throughput Adsorption & SA Scorers:** Automated GCMC gas/solute uptake and MOF synthetic-accessibility pipelines.
- **Autonomous Wet-Lab Access:** Contracted or in-house synthesis, XRD crystallography, BET surface-area isotherms, and breakthrough testing.
- **Multi-Party IP Isolation:** Cryptographic and tenant boundaries so competing enterprise partners trust proprietary target queries.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Materials & Electrolyte Domain:** Existing domain schema patterns transfer cleanly to porous sorbents and solid-state materials.
- **40 Deterministic Calculators:** Strong baseline for physical/thermodynamic property checks once extended to periodic crystals.
- **Benchling / LIMS Exports:** Existing export plumbing handles downstream experimental record handoff.
- **Multi-Tenant Postgres RLS:** Enforces strict tenant isolation required for enterprise JV/Foundry deployments.

### Missing Platform Primitives

| Primitive | Priority | Gap Description |
| :--- | :--- | :--- |
| **3D Crystal Diffusion + MLIP Gate** | **P0** | GPU-backed periodic diffusion and universal MLIP relaxation ahead of DFT |
| **Porous-Material Calculators** | **P0** | Pore-limiting diameter (PLD), accessible surface area, GCMC uptake, MOF SA score |
| **CIF-Native Provenance Graph** | **P1** | Track prompt -> MLIP relax -> DFT/GCMC -> physical XRD/isotherm result |
| **Federated SDL Dispatch API** | **P1** | Bidirectional synthesis-order submission and characterization payload ingestion |
| **JV Enclave Governance** | **P2** | Cross-tenant project sharing for bilateral industrial co-development deals |

### Concrete SDL-OS Integration Path
- **Ingestion:** Store generated CIFs, space groups, and linker/node IDs in Postgres RLS tables alongside existing molecule/electrolyte schemas.
- **Screening Funnel:** Run deterministic pore/geometry calculators first, followed by GPU MLIP relaxation, before queuing DFT/GCMC jobs.
- **Closed-Loop Export:** Extend Benchling/LIMS export hooks to emit synthesis tickets and ingest BET/XRD assay tables for active-learning re-ranking.
- **Verification:** Enforce strict audit trails separating public *OpenDAC*-style datasets from partner-private JV runs.

# 24 — Albert Invent

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank / Slug** | `#24` / `24-albert-invent` |
| **Funding** | **$55M Series B** (Oct 2026) |
| **Lead & Key Investors** | TCV (lead); Delta-v, Socium, HighSage, Coral, Legion, Coatue, Index, J.P. Morgan Growth Equity, Applied Ventures |
| **Domain** | Chemistry-native R&D OS: formulation AI, unified ELN/LIMS, DoE, and SDS/regulatory compliance |
| **Enterprise Adoption** | Thousands of scientists globally at **Henkel, AkzoNobel, Avient, INX International** |
| **Market Focus** | Specialty chemicals, coatings, adhesives, polymers, CPG, and formulated materials |
| **Website / Sources** | https://albertinvent.com · arXiv *FormBench* paper, Albert product docs, MCP/SDK announcements |

## 2. What They Do & Technical Approach

Albert Invent replaces disconnected spreadsheets and legacy ELNs with **Albert OS**, a chemistry-native system of record connecting formulation design, bench execution, inventory, and compliance.

### Key Workflows & Platform Integrations
- **Valence & Ask Albert:** *Ask Albert* is an agentic R&D assistant backed by **Valence**, a chemistry-native retrieval model engineered to disambiguate subtle formulation details (e.g., 0.1 wt% shifts, catalyst vs. byproduct roles) across patents and lab history.
- **FormBench (arXiv Benchmark):** Published evaluation suite (*"FormBench: A Benchmark for Fine-Grained Retrieval in Formulation Patents"*) with tens of thousands of queries over ~1M patent passages and proximate distractors.
- **Retrieval SOTA Claim:** Albert reports **45x higher retrieval accuracy** for Valence on FormBench compared with general-purpose enterprise embeddings.
- **Breakthrough™ Engine:** GNNs trained on millions of molecular structures predict physicochemical properties; active-learning **Design of Experiments (DoE)** simulates hundreds of thousands of virtual formulations to propose optimal physical runs.
- **Unified ELN / LIMS / SDS:** Captures ingredient lots, multi-step mixing/cure recipes, test assays, and automated Safety Data Sheet (SDS) authoring.
- **Developer Ecosystem:** Exposes Python SDK, open REST APIs, and **prebuilt MCP connectors** for custom laboratory automation.

### Public vs. Undisclosed

| Dimension | Publicly Disclosed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Retrieval & SOTA** | *FormBench* benchmark design (~1M passages); Valence 45x accuracy claim | Valence architecture, weights, and full training corpus |
| **Formulation ML** | Breakthrough GNN property prediction + active-learning virtual DoE | Exact surrogate/UQ internals and multi-tenant transfer mechanics |
| **DFT / MD Sim** | Minimal public focus; relies on empirical/GNN ML + lab DoE | Any custom QM integrations built for enterprise accounts |
| **ELN / LIMS & Patents** | Full SaaS ELN/LIMS/SDS workflows, Python SDK, MCP connectors | Proprietary platform patent filings and customer formulation IP |

## 3. Competitive Moat & What It Takes to Build It

### Core Defensibility
- **Formulation-First Ontology:** Unlike bio ELNs centered on sequences/samples, Albert models multi-component *mixtures* (wt%/mol% ratios, lot purity, mixing order, cure/shear conditions) plus negative experimental results.
- **Daily Bench-to-Plant Lock-In:** Combining ELN, LIMS, raw-material inventory, and GHS/SDS regulatory compliance embeds Albert across R&D, QA, and manufacturing.
- **Enterprise Data Flywheel:** Digitizing decades of historical lab notebooks at Henkel, AkzoNobel, and Avient yields rare negative-and-positive formulation signal absent from literature.

### What It Takes to Build a Competing Stack
- **Mixture-and-Process Schema:** Model recipes as constrained multi-ingredient graphs with processing steps rather than single-molecule rows.
- **Stoichiometry-Aware RAG:** Table- and patent-native retrieval handling numeric tolerances and composition deltas.
- **Constrained Multi-Objective DoE:** Bayesian optimization balancing performance, viscosity, VOC, and raw-material cost.
- **Compliance & ERP Plumbing:** Automated GHS/SDS hazard rollups plus lab-instrument and ERP connectors.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Electrolyte & Materials Domain:** Electrolyte formulations naturally involve multi-component mixtures (salts, solvents, additives), aligning directly with Albert's core abstraction.
- **40 Deterministic Calculators:** Provides strong single-component and baseline property calculation primitives.
- **Benchling / LIMS Exports:** Already supports structured downstream lab data exchange.
- **Multi-Tenant Postgres RLS:** Enterprise-ready tenant isolation for proprietary formulation IP.

### Missing Platform Primitives

| Primitive | Priority | Gap Description |
| :--- | :--- | :--- |
| **Versioned Mixture & Process Schema** | **P0** | First-class BOMs, wt%/mol% constraints, mixing steps, cure profiles, lot genealogy |
| **Chemistry-Native Retrieval (`Valence`)** | **P0** | Patent + ELN RAG distinguishing 0.1% composition deltas and negative results |
| **Mixture-Space Bayesian DoE** | **P1** | Constrained multi-objective recipe proposer over blend/process variables |
| **Blend & Compliance Calculators** | **P1** | Mixture viscosity, flash point, cost-per-kg rollup, and automated GHS/SDS export |
| **Instrument & ERP Connectors** | **P2** | Automated raw-material spec sync and rheological/thermal bench test ingestion |

### Concrete SDL-OS Integration Path
- **Electrolyte Synergy:** Extend existing electrolyte formulation tables into general multi-component BOMs with wt%/mol% sum constraints and lot IDs.
- **Calculator Expansion:** Pair SDL-OS's 40 single-component calculators with mixture-rule aggregators and GHS hazard classifiers.
- **Retrieval Upgrade:** Index historical lab runs and patent passages with numeric-tolerance and unit-normalized composition metadata.
- **Ecosystem Compatibility:** Expose formulation DoE proposals via MCP tools and Benchling/LIMS bidirectional sync so chemists stay in one loop.

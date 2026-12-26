# 29 — Adaptyv Biosystems

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#29` · `29-adaptyv-biosystems` |
| **Funding & Stage** | $40M Series A (August 2026) |
| **Domain** | Automated cloud protein testing foundry (cell-free expression + microfluidic SPR via API/MCP) |
| **Founders** | Julian Englert (Co-founder & CEO), Daniel Nakhaee-Zadeh Gutierrez, Moustafa Houmani (EPFL roots) |
| **Location** | Lausanne, Switzerland (expanding with new lab & office in London) |
| **Backers** | Highland Europe (Series A lead), Ace Ventures, byFounders, Y Combinator |
| **Website / Sources** | [adaptyvbio.com](https://www.adaptyvbio.com/), Y Combinator, StartupTicker, Finsmes, bioRxiv (EGFR), ICLR (RBX1) |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Core Workflow** | In-house DNA synthesis -> **Cell-Free Protein Synthesis (CFPS)** -> **microfluidic SPR** binding QC | Proprietary nanofluidic chip geometry, surface chemistry, and internal CFPS mix |
| **Developer Interface** | Web portal, REST API, and **MCP (Model Context Protocol)** servers callable by AI agents (e.g., Claude) | Internal scheduler, multi-tenant batching heuristics, and per-sequence unit cost |
| **Customers & Users** | Pharma (Roche, Novo Nordisk) and bio-AI labs (Chai Discovery, Boltz, Cradle) | Commercial contract volumes and custom assay SLA terms |
| **Roadmap** | 3× lab capacity by end of 2027; London expansion; expanding to peptides, ADCs, degraders, cell assays | Specific cell-based hardware vendors and assay turnaround targets |
| **IP & Research** | Open EGFR (bioRxiv), RBX1 (ICLR 2026), and Anthropic × Adaptyv protein design competitions; corporate IP under *Adaptyv Biosystems SA* | Exact patent numbers/claims and internal automated microfluidic blueprints |

### Architecture, Microfluidics & SOTA Status
- **Microfluidic / Nanofluidic Miniaturization:** Replaces macro-scale 96-well protein purification with in-house DNA synthesis and nanoliter-scale CFPS coupled directly to automated **Surface Plasmon Resonance (SPR)** chips for real-time binding kinetics ($K_d$, $k_{on}$, $k_{off}$).
- **Agent-Native Foundry (MCP):** Exposes wet-lab experimentation as programmatic REST API and **MCP** tools so autonomous AI agents (e.g., Anthropic Claude workflows, Chai Discovery, Boltz, Cradle) can submit protein sequences, receive normalized QC and binding readouts, and iterate end-to-end.
- **Scaling Roadmap:** $40M Series A funds 3× physical capacity expansion by end of 2027, a new London facility, and harder modalities (peptides, ADCs, degraders, developability profiling, and cell-based assays).
- **Open Benchmarking (SOTA):**
  - **EGFR Binder Competition** (late 2024, bioRxiv dataset) benchmarking de novo binders against commercial controls.
  - **RBX1 Target Competition** (ICLR 2026) generating de novo binders for a difficult undrugged target.
  - **Anthropic × Adaptyv Protein Design Competition** (late 2026) evaluating autonomous Claude agent loops in the foundry, feeding community datasets such as Proteinbase.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Nanoliter Cost Curve** | Coupling in-house DNA assembly, nanoliter CFPS, and multiplexed microfluidic SPR drastically lowers cost per tested variant. |
| **Agentic Ecosystem Lock-In** | Early MCP + API adoption across Chai, Boltz, Cradle, and Anthropic positions Adaptyv as the default physical eval backend. |
| **Closed-Loop Throughput** | Multi-thousand-variant kinetic characterization in days creates cross-model calibration data unavailable to dry-lab-only teams. |
| **Safety & QC** | Automated DNA biosecurity screening on external submissions, SPR negative/positive control normalization, and carryover prevention. |
| **Capex** | Requires custom microfluidic fabrication/integration, DNA synthesis capacity, SPR optics fleets, and multi-site expansion (Lausanne + London). |

### What It Takes to Build It
- **Microfluidic Chip Reliability:** Preventing clogging, bubble nucleation, and non-specific surface fouling across thousands of crude CFPS lysates.
- **Automated Kinetic QC:** Separating true 1:1 Langmuir binding from aggregation, mass-transport limitation, or expression drop-out.
- **Multi-Tenant Biosecurity:** Automated sequence screening, customer isolation, and policy-gated escalation before synthesizing arbitrary agent-submitted DNA.
- **Async Agent Callbacks:** Queueing, batching, and webhook delivery so external AI agents treat multi-day wet-lab runs like async compute jobs.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Device & Protocol Layer** | `protocol_dsl.py` (supports `nl`/`ul`/`ml`), MCP 2.x server (`prepare_protocol`), SiLA 2/gRPC registry | **Microfluidic valve/pressure-controller drivers** and **SPR chip/flow-cell assay primitives** (immobilization, analyte injection, regeneration) |
| **Safety & Authorization** | DNA check, physical volume/capacity limits, schedule-bound human sign-off (`authorization.py`) | **Policy-tiered multi-tenant biosecurity triage** (auto-approve vetted targets vs. blocking sign-off on flagged sequences) and cross-tenant wash/carryover gates |
| **Execution Durability** | `DeviceExecutionLedger` idempotent execution and halt-on-disconnect | Microfluidic bubble/clog fault detection and automated flow-cell rerouting or chip-lane quarantine |
| **Data, QC & Biosecurity** | PROV-O RDF/SHA-256 lineage (`provenance.py`), LinkML validation, Benchling exports, plate absorbance QC | **SPR sensorgram time-series schema**, chip-regeneration drift tracking, and automated $K_D$ / non-specific-binding QC flags |
| **Optimization & Learning** | Constrained scheduling (`scheduler.py`) and multi-objective optimization | **Multi-tenant async webhooks**, reagent-quota/billing metering, and cross-campaign external agent batching |

### Summary Assessment & Priority Extensions
- **Already Strong:** SDL-OS's MCP 2.x planning server (`mcp_server.py`), nanoliter unit support (`protocol_dsl.py`), DNA checks, and PROV-O lineage align closely with Adaptyv's agentic cloud-foundry model.
- **Priority Extensions:**
  - **Microfluidic & SPR Drivers:** Add pressure/valve flow-routing controls and SPR chip immobilization/analyte/regeneration assay primitives to `capabilities.py`.
  - **Sensorgram Time-Series QC:** Normalize SPR sensorgrams, chip-regeneration drift metrics, and non-specific-binding / aggregation flags in PROV-O observations.
  - **Policy-Tiered Multi-Tenant Biosecurity:** Pair automated DNA screening with risk-tiered triage (auto-queuing vetted scaffolds while blocking flagged sequences via `authorization.py`).
  - **Cross-Tenant Carryover Guards:** Enforce automated wash/blank verification steps between external customer runs on shared microfluidic channels.
  - **Async Agent Callbacks:** Add multi-tenant job queueing, quota metering, and webhook notifications for external MCP clients (e.g., Claude, Chai, Boltz).
  - **Benchmark Dataset Packaging:** Export standardized sequence-to-kinetics tables (compatible with Proteinbase/public challenges) directly from `provenance.py` bundles.
  - **Complex Modality Primitives:** Extend `protocol_dsl.py` beyond monomer binding to support ADC conjugation, degrader ternary complexes, and cell-based assay workflows.

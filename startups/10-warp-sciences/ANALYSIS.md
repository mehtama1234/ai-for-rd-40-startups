# 10 — Warp Sciences

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#10` · `10-warp-sciences` |
| **Funding & Stage** | $215M Series A (emerged from stealth Oct 22, 2026) |
| **Implied Valuation** | $865M (Series A, Oct 2026) |
| **Domain** | Automated medicinal chemistry CRO; U.S. preclinical lead-optimization analog synthesis |
| **Founding Team** | Kevin Weil (CEO), Manohar "Mano" Paluri (CTO), Solomon "Sol" Reisberg (CSO), DJ Patil (COO) |
| **Location** | South San Francisco, CA |
| **Backers** | Lightspeed Venture Partners (lead), IVP, Mayfield, Lux Capital, Premji Invest, Menlo Ventures, tech/AI angels |
| **Website / Sources** | `warpsciences.com` / `warp.bio` (official domain unconfirmed in summaries); TechCrunch, Business Wire, LSVP, Pulse 2.0 |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Stealth |
| :--- | :--- | :--- |
| **Mission** | Domestic U.S. robotics-first CRO for preclinical lead-optimization analog synthesis | Specific commercial SLA pricing, turnaround times, and customer roster |
| **Supply Chain Angle** | Reshoring synthesis away from overseas CROs (e.g., WuXi AppTec) amid BIOSECURE & IP pressures | Exact facility square footage, hood count, and regional expansion plans |
| **Data Capture** | Human medicinal chemists wear cameras & pressure-sensor gloves to capture fine-motor traces | Sensor hardware BOM, sampling rates, and dataset size/labeling pipeline |
| **Automation Stack** | Custom robotic arms, automated reaction setup, and sample purification workcells | Robot OEMs, chromatography/purification models, and internal DSL/compiler |
| **IP & Research** | Recruiting robotics talent from Genesis, Skild AI, and 1X; compounding empirical data loop | Peer-reviewed papers, open weights, and granted patent numbers (none public) |

### Architecture, Robotics & SOTA Status
- **Lead-Optimization Focus:** Targets the labor-intensive bottleneck after hit identification—synthesizing, purifying, and testing hundreds-to-thousands of molecular analogs around a lead scaffold.
- **Reshoring Thesis:** Positioned as a secure U.S.-based domestic alternative to overseas chemistry CROs (such as WuXi AppTec) amid BIOSECURE Act supply-chain and IP-protection pressures.
- **Human-in-the-Loop Skill Capture:** Bridges the physical manipulation gap in wet chemistry by instrumenting human chemists with wearable cameras and tactile pressure-sensor gloves to train robotic manipulation policies.
- **Automated Purification & Workcells:** Pairs custom robotic workcells for reaction setup and downstream sample purification with AI planners that ingest both successful and failed reaction outcomes into a compounding empirical feedback loop.
- **Public Papers / Patents / SOTA:** No peer-reviewed papers or published patent portfolios disclosed post-stealth; core robotics, chemical data pipelines, and policy models remain trade secrets.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Embodied Chem Data** | Synchronized visual + tactile demonstrations of real bench chemistry (powders, syringes, glassware) are absent from public datasets. |
| **Hardware Integration** | Must unify solid/liquid dispensing, heating/stirring, inert atmosphere workups, and flash/prep-HPLC purification into continuous cells. |
| **Closed-Loop Throughput** | Competing with low-cost overseas manual CROs requires 24/7 workcell utilization and rapid reaction-to-purification cycle times. |
| **Safety & QC** | Exothermic/solvent hazards demand thermal/pressure interlocks; pharma buyers require verified LC-MS/NMR purity before shipping. |
| **Capex & Talent** | $215M Series A funds high wet-lab/fume-hood capex alongside rare dual-discipline robotics + medicinal chemistry talent. |

### What It Takes to Build It
- **Manipulation-to-Reaction Graph Mapping:** Reliable robotic handling of viscous reagents, solids weighing, septum piercing, and vial capping.
- **Automated Workup & Purification:** Tight coupling between crude reaction quench, phase separation, evaporation, and prep-HPLC fraction collection.
- **Failure-Aware Reaction Models:** Structured logging of negative reactions (yield 0%, side-products) to improve route selection over time.
- **Analytical Purity Gating:** Automated LC-MS and NMR spectral parsing to gate sample release without manual chemist bottlenecking.
- **Domestic Audit & IP Isolation:** Segregated client data planes and tamper-evident synthesis logs meeting U.S. biopharma BIOSECURE vendor audits.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Device & Protocol Layer** | `protocol_dsl.py` (`dispense`, `mix`, `incubate`, `measure`), `protocol_graph.py` DAGs, SiLA 2/gRPC registry, MCP 2.x gateway, OT-2 adapter | Organic synthesis & purification ops (reflux, inert purge, phase separation, rotavap, prep-HPLC) and robot-arm/VLA skill abstractions |
| **Safety & Authorization** | Volume/capacity checks, phase/sealed-container guards, OR-Tools bounded schedules, schedule-bound human sign-off (`authorization.py`) | Chemical-compatibility matrices, exothermic/pressure interlocks, fume-hood/glovebox sensors, and hazardous-waste stream guards |
| **Execution Durability** | `DeviceExecutionLedger` idempotent dispatch; halts for manual reconciliation on lost instrument contact | Mid-reaction safe-quench/vent abort recovery and multi-workcell physical vial transfer tracking |
| **Data, QC & Biosecurity** | LinkML/JSON validation, PROV-O RDF/SHA-256 lineage (`provenance.py`), Benchling exports, plate absorbance QC, DNA screening | Analytical chemistry QC pipelines (LC-MS peak purity, NMR peak validation, yield accounting) and small-molecule precursor/DEA screening |
| **Optimization & Learning** | Constrained scheduling and multi-objective optimization / preference alignment | Multimodal teleoperation telemetry ingestion (video + tactile streams linked to PROV-O steps) and reaction-failure taxonomy |

### Summary Assessment & Priority Extensions
- **Already Strong:** Fail-closed protocol validation (`protocol_dsl.py`), schedule-bound human authorization (`authorization.py`), and durable step ledgers (`DeviceExecutionLedger`) provide a sound safety core.
- **Priority Extensions:**
  - **Synthesis & Purification Verbs:** Extend `protocol_dsl.py` with reflux, inert-purge, phase-separation, evaporation, and prep-HPLC/flash chromatography primitives.
  - **Chemical Hazard & Precursor Screening:** Add reagent-compatibility matrices, thermal/pressure interlocks, and DEA/CWC precursor screening alongside DNA checks.
  - **Analytical Chemistry QC:** Normalize LC-MS purity peak integration, NMR peak lists, and isolated yield accounting inside `provenance.py`.
  - **Embodied Skill Telemetry:** Ingest wearable video/tactile traces and negative-reaction failure taxonomies linked to PROV-O reaction steps.
  - **Workcell Transfer Recovery:** Extend `DeviceExecutionLedger` to track mid-reaction safe-quench states and cross-workcell vial handoffs.
  - **Solvent & Waste Accounting:** Track bulk solvent reservoir levels and hazardous-waste carboy capacity inside `capabilities.py` pre-flight checks.

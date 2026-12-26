# 21 — Chemify

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#21` · `21-chemify` |
| **Funding & Stage** | $70M Series B ext (publicly reported >$50M oversubscribed Series B; following $43M Series A in 2023) |
| **Domain** | Digital chemistry / "Chemputation" — compiling $\chi$DL code into robotic small-molecule synthesis |
| **Founder & CEO** | Prof. Lee Cronin (University of Glasgow spin-out) |
| **Location** | Glasgow, Scotland, UK (`Chemifarm` facility) |
| **Backers** | Wing Venture Capital, Insight Partners (Series B co-leads), 8VC, Triatomic Capital, Blueyard, Rockspring, Eos |
| **Website / Sources** | [chemify.io](https://www.chemify.io/), Univ. of Glasgow, *Science*, *Nature*, *PNAS*, *Nat. Commun. Chem.*, Justia Patents |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Language & Compiler** | **$\chi$DL (XDL / Chemical Description Language)** + **Chempiler** hardware-neutral synthesis compiler | Proprietary commercial compiler optimizations and internal reaction-template library |
| **Hardware** | Modular **ChemPU / Chemputer** fluidic systems and industrial **Curie** synthesis platforms in Glasgow **Chemifarm** | Curie hardware BOM, pump/valve actuation tolerances, and maintenance MTBF |
| **AI Integration** | LLMs + agentic verification parsing literature text into executable, self-corrected $\chi$DL procedures | Model fine-tuning corpora, hallucination failure rates, and compute stack |
| **IP & Validation** | *PNAS*, *Nat. Commun. Chem.*, *Nat. Commun. Biol.* (2026); patents on air/water-sensitive apparatus & databases | Commercial synthesis yield SLAs, unit economics per molecule, and client pricing |

### Architecture, DSLs & SOTA Status
- **Chemputation Stack:** Treats chemistry as deterministic code execution: chemical intent is authored in **$\chi$DL** (`Add`, `Mix`, `Heat`, `Filter`, `Separate`) and compiled by **Chempiler** onto physical pump/valve/reactor/rotavap graphs (**ChemPUs** / **Curie**).
- **Industrial Chemifarm:** Operates its flagship Glasgow **Chemifarm** automated synthesis hub as a blueprint for scalable digital molecule manufacturing.
- **LLM-to-$\chi$DL Literature Execution:** Demonstrated agentic LLM pipelines extracting historical literature syntheses, validating chemical safety/completeness, and compiling them into autonomous robotic runs.
- **Key Public Papers:**
  - Foundational *Science* and *Nature* Chemputer/$\chi$DL papers establishing abstract extended chemical state machines and universal synthesis compilers.
  - 2026 validation trilogy: *PNAS* (universal chemical programming rules), *Nature Communications Chemistry* (LLM-augmented literature extraction & self-correction into executable synthesis), and *Nature Communications Biology* (iterative optimization of KRAS-mutant colorectal cancer candidates).
- **Patents:** International applications covering autonomous chemical reaction apparatus with air/water-sensitive controls (vacuum manifolds, anhydrous gas lines, anaerobic chambers) and digital literature-to-reaction execution databases.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Compiler + Graph Abstraction** | Decoupling chemical logic ($\chi$DL) from specific manifold plumbing lets one digital procedure target multiple ChemPU topologies. |
| **Air/Water-Sensitive Hardware** | Supporting real medicinal chemistry beyond DMSO mixing requires leak-tight vacuum, Schlenk/inert-gas, and solvent-resistant plumbing. |
| **LLM Verification Loop** | Converting ambiguous literature ("stir overnight", "work up as usual") into safe, deterministic hardware commands without human edits. |
| **Safety & QC** | Preventing incompatible reagent mixing, runaway exotherms, or vacuum/pressure faults; inline/offline analytical yield & purity QC. |
| **Capex** | Building industrial **Chemifarms** with dense manifold bays, fume extraction, solvent distribution, and analytical instruments. |

### What It Takes to Build It
- **Verified Hardware Graph Routing:** Automated pathfinding across multi-port valves, reactors, filter frits, separators, and evaporators without cross-contamination.
- **Wash & Cleaning Protocols:** Programmatic CIP (clean-in-place) cycles between reactions to preserve manifold purity and yield.
- **Thermodynamic & Compatibility Guards:** Pre-execution checks rejecting explosive mixtures, incompatible tubing solvents, or over-temp setpoints.
- **Closed-Loop Analytics:** Coupling synthesis modules with inline/at-line LC-MS, FTIR, or NMR verification.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Device & Protocol Layer** | `protocol_dsl.py`, `protocol_graph.py` topological DAGs, `capabilities.py`, SiLA 2/gRPC registry | **$\chi$DL import/export transpiler**; continuous fluidic-manifold graph routing (valves, pumps, reactors, rotavaps, filtration, phase separation) |
| **Safety & Authorization** | Fail-closed volume/phase/sealed-container validation (`protocol_dsl.py`), blocking schedule sign-off (`authorization.py`) | Reaction thermodynamics/exotherm checks, solvent-material compatibility rules, and LLM-parsed literature hazard guardrails |
| **Execution Durability** | `DeviceExecutionLedger` prevents duplicate dispatch on lost contact | Continuous telemetry loops (reactor temp, pressure, vacuum, stir torque) and automated safe-vent/quench abort state machines |
| **Data, QC & Biosecurity** | PROV-O RDF/SHA-256 lineage (`provenance.py`), Benchling exports, plate absorbance QC, DNA checks | Inline analytical spectra ingestion (FTIR, LC-MS, NMR) and chemical-weapon / regulated-precursor screening alongside DNA checks |
| **Optimization & Learning** | OR-Tools bounded scheduling (`scheduler.py`) and multi-objective optimization | Yield/purity feedback attribution across multi-step synthesis trees and automated CIP wash-cycle scheduling |

### Summary Assessment & Priority Extensions
- **Already Strong:** SDL-OS's `protocol_graph.py` DAG validation, `capabilities.py` device-limit checks, and `authorization.py` sign-off conceptually mirror Chemputation's compile-validate-execute boundary.
- **Priority Extensions:**
  - **$\chi$DL Transpiler & Manifold Router:** Map `protocol_dsl.py` / `protocol_graph.py` to/from $\chi$DL graphs and add continuous valve/pump/reactor/rotavap routing primitives.
  - **Thermodynamic & Compatibility Pre-Flight:** Reject incompatible reagent-solvent-tubing pairings and unverified LLM-parsed literature steps before schedule approval.
  - **Continuous Reactor Telemetry & Abort:** Stream temperature, vacuum, and pressure into `device_execution.py` with automated safe-vent/quench transitions on fault.
  - **Inline Analytical QC & Precursor Screening:** Add FTIR/LC-MS/NMR observation schemas plus regulated chemical-precursor screening alongside DNA checks.
  - **Automated CIP Scheduling:** Model inter-reaction clean-in-place wash cycles inside `scheduler.py` to prevent manifold cross-contamination.
  - **Literature Provenance Binding:** Record source paper DOIs, extracted text spans, and LLM verification checks inside `provenance.py` alongside compiled graph digests.
  - **Air/Water-Sensitive Envelope:** Represent inert-gas blanket pressure and vacuum-hold leak checks as pre-flight device preconditions in `capabilities.py`.

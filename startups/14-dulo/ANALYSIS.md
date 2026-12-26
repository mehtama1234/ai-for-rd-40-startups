# 14 — Dulo

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#14` · `14-dulo` |
| **Funding & Stage** | $130M Seed round (99th+ percentile for physical AI / hardware seed rounds) |
| **Implied Valuation** | Undisclosed |
| **Domain** | Foundation models for hardware design & engineering ("Engineering Superintelligence") |
| **Founders & Advisors** | Sebastian Thrun (Co-Founder; Google X/Waymo/SAIL), Adrian Aoun (Co-Founder; Forward); Carl Bass (Advisor, ex-Autodesk CEO) |
| **Backers** | DST Global, Construct Capital, Lowercarbon Capital, Eric Schmidt, John Doerr, Marc Benioff, Yuri Milner, Ram Shriram |
| **Website / Sources** | Minimal placeholder via `robots.stanford.edu` (Dulo Technologies); Pulse 2.0, Business Insider, Dealroom |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Stealth |
| :--- | :--- | :--- |
| **Mission** | "Engineering Superintelligence" for "manufacturing at lightspeed" | Concrete product workflows, GUI/API specs, and release timeline |
| **Target Hardware** | Cars, aircraft, robotics, complex industrial systems | Initial beachhead subsystem or named OEM pilot customers |
| **Data Modalities** | 3D geometry, materials, tolerances, safety standards, simulations, failure modes | Training data sources, dataset scale, and proprietary CAD corpus |
| **Team & Lineage** | Alumni from Waymo, Google Brain, and Stanford SAIL; Carl Bass advising | Exact model architecture, parameter scale, and compute cluster specs |
| **IP & Papers** | None published under Dulo | Corporate patents, internal benchmarks, and trade-secret designs |

### Architecture, Simulation & SOTA Status
- **Hardware Foundation Models:** Aims to do for physical hardware what code-generation LLMs did for software, while handling non-modular physical constraints where local edits cascade system-wide.
- **Cross-Subsystem Constraint Propagation:** Intended to couple mechanical geometry, materials science, electrical dependencies, physical tolerances, and failure modes so designs remain physically feasible.
- **Software-to-Factory Loop:** Targets automating design iteration, physics validation, and manufacturability checks prior to factory tooling.
- **Public Papers / Patents / SOTA:** Zero Dulo-authored papers, open benchmarks, or publicly indexed corporate patents exist yet; all technical IP remains trade-secret protected.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Seed Compute War Chest** | $130M Seed specifically funds massive GPU training clusters and elite SAIL/Waymo/Brain talent pre-revenue. |
| **CAD / PLM Advisory Edge** | Former Autodesk CEO **Carl Bass** provides strategic insight into CAD feature trees, DFM constraints, and PLM workflows. |
| **Unified Multi-Domain State** | Moat depends on coupling MCAD geometry, ECAD/harness routing, FEA/CFD outcomes, and BOM tolerances in one representation. |
| **DFM & Failure Signoff** | Must verify generated designs against GD&T tolerances, ISO/ASME standards, and FMEA failure modes—not just plausible meshes. |

### What It Takes to Build It
- **Paired Engineering Corpora:** Curating scarce datasets linking parametric CAD, GD&T tolerances, FEA/CFD runs, and real-world failure logs.
- **Constraint-Preserving Generation:** Geometry synthesis models wired directly to physics and Design-for-Manufacturing (DFM) rule engines.
- **Pre-Tooling Verification Loops:** Closed-loop tolerance stack-up and safety signoff gates rejecting infeasible assemblies before factory handoff.
- **Subsystem Change Propagation:** Graph representations linking mechanical mounts, thermal envelopes, wire harnesses, and embedded firmware constraints.
- **Manufacturing Process Models:** Cost, cycle-time, and tooling-feasibility estimators covering CNC machining, casting, sheet metal, and composites.
- **Standards & Safety Auditing:** Automated checks against ISO/ASME tolerancing, automotive/aerospace safety factors, and supplier capability limits.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Constraint Gating** | `sdl_verifier_suite` and FormalGen enforce exact unit, range, and policy checks pre-run | Parametric B-rep/feature-tree representation, GD&T tolerance stack-up, and DFM manufacturability gates |
| **Multi-Domain Coupling** | `sdl_campaign_os` orchestrates Design-Make-Test-Analyze campaigns with budgets | Cross-domain MCAD + ECAD + FEA dependency graph propagating geometry changes across subsystems |
| **Simulation & Robotics** | `sdl_mujoco_workcell` (`arm_sim2real_gauntlet`), `sciml_pde.py`, `analog_circuits.py` | Unified physical-hardware digital twin coupling structural, thermal, electrical, and assembly tolerances |
| **Failure & Safety** | Blocking human sign-off queue and safety gates before high-risk execution | Automated Failure Modes and Effects Analysis (FMEA) and fault-tree verification primitives |
| **Audit & Provenance** | `sdl_reproducibility_ledger` emits offline-verifiable `.zip` / RO-Crate receipts | PLM/BOM revision lineage linking generated CAD parts to simulation pass/fail receipts |

### Summary Assessment
- **Already Strong:** Pre-flight FormalGen unit/range gating, human approval queues, and MuJoCo workcell twins mirror Dulo's constraint-first software-to-factory goals.
- **Primary Gaps:** Needs parametric CAD/GD&T tolerance graphs, cross-domain MCAD/ECAD/FEA coupling, and automated FMEA reliability gates.

### Priority SDL-OS Extensions for Dulo-Class Workflows
- **Parametric CAD & GD&T Graph:** Add B-rep feature-tree metadata, tolerance stack-up analyzers, and CNC/sheet-metal/injection-molding DFM checks.
- **Cross-Subsystem Coupling:** Link `analog_circuits.py`, `sciml_pde.py`, and `materials.py` via shared geometry-material-thermal constraint edges.
- **Automated FMEA Gate:** Introduce Failure Modes and Effects Analysis (FMEA) severity/occurrence/detection checks into `sdl_verifier_suite`.
- **PLM-to-Factory Lineage:** Bind CAD revision hashes, simulation passes, and `sdl_mujoco_workcell` assembly checks into one RO-Crate receipt.
- **Material-Process Compatibility:** Verify selected alloys/polymers against thermal/load limits and supplier manufacturing capability tables.
- **Tolerance Sensitivity Checks:** Propagate worst-case and Monte Carlo GD&T variations through structural and kinematic clearance verifiers.
- **ECAD-MCAD Co-Design Gate:** Validate PCB keep-out zones, connector clearances, and harness bend radii alongside mechanical enclosure CAD.
- **Safety Factor FormalGen:** Enforce ASME/ISO structural safety factors and fatigue life floors prior to releasing generative designs.
- **Cost & Lead-Time Policy:** Extend `sdl_cost_carbon_scheduler` with machining/tooling cost and manufacturability scoring gates.
- **Human Engineering Signoff:** Require named-engineer approval in `sdl_governance_cert` before releasing DFM-verified files to factory CAM.

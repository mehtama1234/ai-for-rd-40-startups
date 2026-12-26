# 26 — Medra

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#26` · `26-medra` |
| **Funding & Stage** | $52M Series A (~$63M total raised) |
| **Domain** | "Physical AI" & "Continuous Science" — autonomous robotic wet labs operating standard benchtop equipment |
| **Founder & CEO** | Dr. Michelle A. Lee (PhD Stanford AI Lab; ex-NVIDIA Robotics Lab & SpaceX) |
| **Location** | San Francisco, CA (`Medra Lab 001` / ML001) |
| **Backers** | Human Capital (lead), Lux Capital, Neo, NFDG, Menlo Ventures, Catalio Capital Management, 776, Fusion Fund |
| **Website / Sources** | [medra.ai](https://www.medra.ai/), Business Wire, SynBioBeta, Stanford/ICRA publications |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Product** | **Continuous Science Platform** & **Medra Lab 001 (ML001)** autonomous lab fleet | Internal lab throughput metrics, per-assay pricing, and SLA terms |
| **Hardware Strategy** | General-purpose robots operating ~75% of standard off-the-shelf lab instruments physically | Exact robot arm, mobile base, and tactile/gripper OEM hardware |
| **AI Architecture** | Dual-layer **Physical AI** (vision-language-lab-action models) + **Scientific AI** (protocol planner/analyst) | Model parameter sizes, VLA training dataset scale, and internal DSL/IR |
| **Customers** | Production deployments/partnerships with Genentech, Cultivarium, Addition Therapeutics, BMS | Contract scopes, specific assay modalities, and uptime/error-recovery rates |
| **IP & Research** | Founder's Stanford AI Lab papers on multimodal vision-touch manipulation (ICRA Best Paper) | Medra-specific VLA papers, open benchmarks, and granted patents (none public) |

### Architecture, Robotics & SOTA Status
- **Physical AI (Action Layer):** Rather than requiring SiLA 2 or custom APIs for every benchtop device, Medra's vision-language-action robots visually monitor experiments, manipulate tubes/plates/pipettors, and press buttons/open doors on ~75% of standard lab instruments.
- **Scientific AI (Reasoning Layer):** Parses natural-language protocols, designs experiments, ingests multimodal telemetry and assay results, and iteratively proposes next experiments in a continuous closed loop.
- **Biopharma Production Fleet:** Deploys *Medra Lab 001* (ML001) in live drug-discovery workflows with partners including Genentech, Cultivarium, Addition Therapeutics, and Bristol Myers Squibb.
- **Founder Research Heritage (SAIL):**
  - *Making Sense of Vision and Touch: Self-Supervised Learning of Multimodal Representations for Contact-Rich Tasks* (**ICRA Best Paper Award**).
  - *See, Hear, and Feel: Smart Sensory Fusion for Robotic Manipulation* (vision, audio, and tactile sensory fusion).
  - *Variable Impedance Control in End-Effector Space* (action spaces for contact-intensive RL).

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Legacy Instrument Coverage** | Physically operating ~75% of standard benchtop equipment avoids multi-year vendor driver/SiLA-2 integration bottlenecks. |
| **Contact-Rich Multimodal Control** | Pipetting, decapping, plate sealing, and centrifuge loading require vision + force/tactile fusion and impedance control. |
| **Closed-Loop Telemetry** | Continuous camera + sensor streams catch physical faults (dropped tips, spills, unseated plates) before assays fail silently. |
| **Safety & QC** | Demands real-time kinematic collision envelopes, force-torque limits, bio/chemical containment, and human-escalation fallbacks. |
| **Capex** | High upfront capex for robot-arm cells, vision rigs, benchtop instrumentation fleets, and VLA training infrastructure. |

### What It Takes to Build It
- **Generalizable Lab Skill Primitives:** Policies robust to lighting changes, transparent labware (glass vials, clear 384-well plates), and varied bench layouts.
- **Physical Post-Condition Verification:** Vision/tactile checks confirming pipette tip attachment, cap removal, and liquid meniscus height after every step.
- **Graceful Human Takeover:** Seamless pause, alert, and teleoperation/manual recovery when a physical grasp or instrument state diverges.
- **Audit-Grade Provenance:** Linking video/force telemetry clips directly to protocol steps for pharma QA/regulatory sign-off.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Device & Protocol Layer** | `protocol_dsl.py`, `capabilities.py`, SiLA 2/gRPC registry, MCP 2.x `prepare_protocol`, OT-2 adapter | **Embodied VLA / robot-skill adapter** mapping logical steps (`mix`, `incubate`, `measure`) to physical pick/place, decapping, and UI-button actuation on non-API tools |
| **Safety & Authorization** | Physical capacity/envelope validation, OR-Tools scheduling, blocking schedule-bound human sign-off (`authorization.py`) | Real-time **3D kinematic collision envelopes**, force/torque limits, vision-based spill/tip-drop watchdogs, and mid-run human pause/teleop handoff |
| **Execution Durability** | `DeviceExecutionLedger` blocks duplicate dispatch on lost contact for manual reconciliation | Vision-verified **physical post-conditions** (tip seated, lid closed, meniscus verified) required before advancing ledger state |
| **Data, QC & Biosecurity** | PROV-O RDF/SHA-256 lineage (`provenance.py`), Benchling exports, plate absorbance QC, DNA checks | Synchronization of **high-frequency video, pose, and tactile telemetry** into PROV-O evidence bundles |
| **Optimization & Learning** | Constrained scheduling (`scheduler.py`) and multi-objective optimization | Closed-loop VLA failure-recovery replay and physical execution-time variance modeling inside OR-Tools windows |

### Summary Assessment & Priority Extensions
- **Already Strong:** Hardware-neutral protocol graphs (`protocol_graph.py`), schedule-bound human authorization (`authorization.py`), and durable execution ledgers align well with Medra's two-layer separation.
- **Priority Extensions:**
  - **Embodied Skill Adapter:** Map logical protocol operations to VLA/robot manipulation skills (pick/place, decapping, door/button actuation) for non-API benchtop tools.
  - **Vision-Verified Post-Conditions:** Require camera/tactile confirmation (tip seated, cap removed, plate docked) before advancing `DeviceExecutionLedger`.
  - **Kinematic & Spill Watchdogs:** Add real-time 3D collision envelopes, force-torque limits, and mid-run human pause/teleop takeover hooks.
  - **Multimodal PROV-O Bundles:** Link high-frequency camera clips, end-effector poses, and force traces directly to PROV-O provenance artifacts.
  - **Variance-Aware Scheduling:** Model non-deterministic physical manipulation durations inside `scheduler.py` OR-Tools time windows.
  - **Instrument UI Calibration Registry:** Store per-benchtop-device visual landmarks and button/door affordances inside `capabilities.py` metadata.
  - **Cross-Lab Policy Portability:** Separate hardware-neutral `protocol_dsl.py` intent from cell-specific calibration offsets so runs replay across ML001 bays.

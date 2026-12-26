# 09 — Vinci

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#09` · `09-vinci` |
| **Funding & Stage** | Seed (Eclipse); $46M Series A (Dec 2025); $250M Series B (Oct 2026) |
| **Implied Valuation** | $1.5B (Series B, Oct 2026) |
| **Domain** | Physics-driven AI simulation for semiconductors, 2.5D/3D IC thermal & warpage, hardware |
| **Founders** | Hardik Kabaria (Co-Founder & CEO, Stanford PhD), Sarah Osentoski (Co-Founder & CTO) |
| **Backers** | Advent International, Temasek, Xora Innovation, Eclipse, Khosla, Madrona, AMD, Applied Ventures |
| **Website / Sources** | [getvinci.ai](https://www.getvinci.ai) · BusinessWire, SiliconANGLE, Stanford PhD thesis (Kabaria) |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Beachhead Vertical** | Semiconductor 2.5D/3D IC & HBM thermal, thermo-mechanical stress, warpage | Specific foundry PDK partners and commercial customer contract terms |
| **Expansion Scope** | System-level physics, aerospace/satellite hardware, electromagnetics | Electromagnetics solver benchmarks and multi-physics roadmap timelines |
| **Speed & Fidelity** | Up to **1,000x** speedup (days/weeks → seconds/minutes) without homogenization | Internal accuracy error distributions vs. Ansys/Cadence signoff decks |
| **Security Model** | Firewall-isolated / air-gapped deployment; **zero customer training data required** | On-premise container packaging and model compression internals |
| **Academic / IP Lineage** | Kabaria's Stanford *Universal Meshes* PhD papers (with Adrian Lew, 2015) | Proprietary neural-physics coupling architecture and corporate patents |

### Architecture, Simulation & SOTA Status
- **No-Homogenization Multi-Scale Resolution:** Legacy FEA/CFD buckles on modern AI chips (nanometer features on centimeter substrates, billions of DoFs), forcing coarse homogenization that misses thermal hotspots. Vinci resolves native CAD geometry directly.
- **Physics-Grounded Guardrails:** Constrains and verifies neural predictions using fundamental conservation PDEs and solver guardrails rather than unconstrained generative guessing.
- **Zero-Customer-Data Pre-Training:** Trained internally on petabyte-scale physics/simulation corpora, enabling immediate drop-in deployment behind customer firewalls without exposing sensitive chip layouts.
- **Public Papers / Patents / SOTA:** Kabaria's Stanford dissertation introduced **Universal Meshes**—conforming tetrahedral meshing for complex immersed/moving boundaries in FEA and fluid-structure interaction.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Multi-Scale Meshing DNA** | *Universal Meshes* heritage tackles the 6+ order-of-magnitude length-scale gap that stalls legacy EDA/CAE tools. |
| **Semiconductor Strategic Backers** | Investment from **AMD Ventures** and **Applied Ventures** validates urgency in AI chiplet thermal and warpage bottlenecks. |
| **Air-Gapped IP Protection** | Zero-customer-training-data deployment clears strict fabless, foundry, and defense security gates. |
| **EDA & Foundry Signoff** | Must parse GDSII/OASIS, ODB++, and STEP stacks and match Ansys Icepak/RedHawk and Cadence Celsius signoff tolerances. |

### What It Takes to Build It
- **Multi-Scale Conforming Mesher:** Automated tetrahedral/immersed-boundary meshing spanning nanometer interconnects to centimeter interposers.
- **Petabyte PDE Corpus:** Massive internal thermal, structural warpage, and fluid pre-training library eliminating need for customer IP data.
- **On-Prem Conservation Guardrails:** Embedded PDE residual verification ensuring zero hallucinated hotspots or stress violations behind air gaps.
- **EDA Stack Interoperability:** Native parsing of GDSII/OASIS, ODB++, and multi-die HBM/CoWoS layer materials without manual defeaturing.
- **Foundry & OSAT Signoff Calibration:** Tight correlation against Ansys Icepak/RedHawk, Cadence Celsius, and physical silicon thermal test vehicles.
- **Zero-Telemetry Appliance Packaging:** Hardened local GPU inference deployment meeting fabless semiconductor and defense IT security audits.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Circuit & IC Design** | `analog_circuits.py` runs 9-corner CMOS PVT checks and compiles ngspice netlists | 3D spatial thermal, CTE-mismatch warpage, and EM field coupling for 2.5D/3D IC/HBM packages |
| **PDE Conservation** | `sciml_pde.py` verifies 1D/2D heat conservation and exact residual error bounds | 3D multi-material heat conduction and thermo-elastic stress equilibrium verifiers |
| **Meshing & Formats** | Text/tabular parameter inputs and SPICE netlist generation | GDSII/OASIS, ODB++, STEP parsers and conforming/immersed-boundary tetrahedral meshers |
| **Air-Gapped Security** | Self-hosted VPC deployment (`docker-compose.prod.yml`) and offline `.zip` verification | Air-gapped GPU surrogate serving with runtime PDE conservation projection hooks |
| **Signoff Governance** | `sdl_reproducibility_ledger` & `sdl_governance_cert` track human approvals and receipts | Semiconductor packaging reliability signoff packs (JEDEC thermal/warpage corner rules) |

### Summary Assessment
- **Already Strong:** Self-hosted deployment, offline `.zip` receipt checks, CMOS PVT corners, and 1D/2D heat conservation benchmarks provide a strong governance foundation.
- **Primary Gaps:** Needs GDSII/ODB++/STEP stack parsers, multi-scale 3D thermal-warpage verifiers, and JEDEC packaging signoff rules.

### Priority SDL-OS Extensions for Vinci-Class Workflows
- **Package Stack Ingestion:** Add GDSII/OASIS, ODB++, and multi-die interposer stack schemas alongside `analog_circuits.py` ngspice netlists.
- **Thermo-Mechanical Verifier:** Extend `sciml_pde.py` with 3D conjugate heat transfer and CTE-mismatch warpage equilibrium residual checks.
- **Air-Gapped Surrogate Gate:** Provide on-premise container hooks verifying energy/momentum conservation before returning thermal hotspot maps.
- **Chiplet Signoff Policy:** Add JEDEC thermal-cycling and die-warpage threshold packs to `sdl_governance_cert` for foundry/OSAT audit trails.
- **Multi-Scale Mesh QC:** Validate aspect ratios, interface conformity, and material boundary conditions across nm-to-cm regions pre-inference.
- **Power-Thermal Coupling:** Link CMOS PVT power dissipation from `analog_circuits.py` as spatial heat-flux boundary conditions on 3D ICs.
- **Electromagnetics Extension:** Add Maxwell boundary/S-parameter conservation checks to support Vinci's expanding EM simulation roadmap.
- **Zero-Data-Leakage Receipts:** Guarantee Postgres RLS isolation and offline `.zip` receipts never persist proprietary customer GDSII layers externally.
- **Solver Correlation Gate:** Automatically benchmark surrogate predictions against Ansys Icepak/Cadence Celsius golden corners on test coupons.
- **Thermal Margin FormalGen:** Enforce exact junction temperature ($T_j$), TSV stress, and bump-fatigue range limits before tape-out approval.

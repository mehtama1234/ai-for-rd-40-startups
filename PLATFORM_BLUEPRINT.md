# Cross-Startup Platform Blueprint — Powering All 40 AI-for-R&D Startups on `SDL-OS`

## 1. The 5 Universal Laws Across $23.1B of AI-for-R&D

Analyzing all 40 startups across 8 domains reveals that **the market is not building 40 unrelated products — it is converging on 5 shared architectural laws**:

1. **Static Public Data Has Hit a Ceiling — Proprietary Interventional Data Factories Win.**
   Whether it is 25M RANS meshes (*PhysicsX*), 1.2B mass spectra (*Enveda*), 600 steerable weather balloons (*WindBorne*), 3D patient tumor organoids (*Orakl*), or 24-hour robotic peptide synthesis (*Capable*), every category leader pairs generative AI with a **closed-loop physical or solver data factory**.
2. **Domain Foundation Models Are Commoditizing at the Base, While Closed Loops & Verification Capture the Margin.**
   Base co-folders (*Boltz-1/2* MIT, *Chai-1* Apache 2.0), universal MLIPs (*Orb-v2/v3*), and proof engines (*AXLE* Lean 4) are open-sourced rapidly. The durable moat shifts to **active-learning orchestration, physical/formal verification, and enterprise workflow capture** (*Albert OS*, *Adaptyv* MCP foundry, *JuliaHub* DO-178C).
3. **Every Domain Needs a Non-LLM Ground-Truth Verifier.**
   Chatbots hallucinate silently. Across all 8 clusters, winning teams wrap generative models inside **hard deterministic or physical oracles**: Lean 4 kernels (*Axiom*, *PSI*), PDE conservation/certified solvers (*PhysicsX*, *Vinci*, *JuliaHub*), `SCAPE`/`EFFECT` anti-leakage holdouts (*Turbine*), and wet-lab SPR/BLI/LC-MS QC (*BigHat*, *Adaptyv*, *Enveda*).
4. **Long-Horizon Agents Need Tiered Autonomy — Not Binary Human Micromanagement.**
   Multi-day research swarms (*Mirendil Lor*, *Edison Kosmos*, *Quadrillion Qualia*, *Inherent Faraday*) run hundreds of speculative branches. They cannot stop for a human on every Python cell, yet they **must** freeze hard before spending $25k+, ordering DNA/precursors, or dispatching a robot.
5. **Regulated Buyers Demand Air-Gapped Isolation & Offline-Verifiable Provenance.**
   Semiconductor OEMs (*Vinci*), aerospace (*PhysicsX*, *JuliaHub*), and pharma (*Isomorphic*, *Galux*, *Orakl*) will not touch a platform that leaks IP across tenants or cannot produce an auditable, tamper-evident trail (FDA Part 11, Nagoya/ABS, GDPR, DO-178C, AS9100).

---

## 2. Our Unfair Head Start: What `SDL-OS` (`ai-for-sciences-gh`) Already Owns Today

Before writing a single new line of code, our existing **`SDL-OS`** repository already ships the **horizontal Trust, Governance & Execution Spine** that most of these 40 startups are forced to hack together ad hoc:

- **Unified Single-Origin Gateway + 100 MCP Tools:** Humans in `/workbench/` and external AI agents (Claude, Cursor, Python SDK) hit the exact same server rules — nothing can bypass a safety check.
- **Blocking Human-in-the-Loop Gate (`agent_gate_v92.py`):** Real durable `/wait` + live SSE `/stream` queue that freezes an external AI agent until a named human approves or halts it.
- **Pre-Flight Safety & Honesty Infrastructure:** Fail-closed DNA screening, exact fraction unit/range checking (`formalgen_verifier_v90.py`), citation contradiction audits, physical robot volume/temp limits, and explicit `cannot_establish` limits.
- **Zero-Trust Offline Verification & Two-Lab Federation:** W3C RO-Crate 1.1 `.zip` bundles, 100% client-side WebCrypto browser verification + standalone CLI (`offline_verifier_v92.py`), printable visual session reports, and zero-shared-secret two-lab Ed25519 replication.
- **Multi-Tenant Security & 40 Baseline Calculators:** PostgreSQL 16 `FORCE ROW LEVEL SECURITY` (66 isolated tables), backup/restore drills, live RDKit 2D SVG + SciPy IC50 + 96-well plate Z'-factor QC, and Benchling CSV / SiLA 2 XML / OT-2 exports.

---

## 3. The 6 Universal Platform Primitives to Build Next (Turning `SDL-OS` Into the Horizontal OS for All 40 Startups)

We should **NOT** try to out-spend Project Prometheus ($12B) on a monolithic physics model or out-capex Warp Sciences ($215M) on building custom synthesis buildings. Instead, we build the **6 shared platform primitives** that **every** AI-for-R&D startup needs — and plug their domain models/hardware in as modular runners:

### P0-1 · Managed GPU Simulation, MLIP & Co-Folding Runner Mesh (`sdl_compute_mesh`)
- **Unlocks Clusters:** C2 (Biomolecular), C3 (Molecules/Enzymes), C6 (Materials), C7 (3D Engineering) — **20 of 40 startups**.
- **Gap Today:** `SDL-OS` emits static Boltz-2/AF3 specs and runs CPU-only RDKit/SciPy/1D PDEs.
- **What to Build:** A containerized `bfloat16` GPU job runner (Slurm/K8s + budget caps) exposing standardized MCP/REST adapters for open-weight SOTA engines: **`Boltz-2` / `Chai-1` / `OpenDDE-v2`** (with shared MMseqs2 MSA cache), **`Orb-v3`** universal MLIP (ASE), **`OpenMM` / FEP** refinement, and 3D neural PDE operators.

### P0-2 · Real Formal & Symbolic Verification Kernel (`sdl_formal_kernel`)
- **Unlocks Clusters:** C8 (Formal Math/Twins), C7 (Engineering), C1 (Research Agents) — **15 of 40 startups**.
- **Gap Today:** `formalgen_verifier_v90.py` runs exact rational interval arithmetic and emits a Lean 4 *contract stub* (no Lean binary runs yet); `sciml_pde.py` handles 1D grids only.
- **What to Build:** Wire an **AXLE-style parallel Lean 4 / Mathlib worker** to actually compile & attest `.olean` proof certificates inside RO-Crate `.zip` bundles; add **symbolic-numeric DAE/UDE compilation** (conservation/Noether checks) and **3D solver-residual OOD gates** that auto-escalate unphysical neural predictions to certified CFD/FEA solvers.

### P0-3 · Long-Horizon Parallel Tree Orchestrator & Persistent World-Model Graph (`sdl_research_loop`)
- **Unlocks Clusters:** C1 (Research Agents), C6 (Inherent/CuspAI), C4 (Active Learning) — **15 of 40 startups**.
- **Gap Today:** Workflows are single-session linear DAGs; binary human gates would stall multi-day autonomous trees.
- **What to Build:**
  - **Stateful DAG/Tree Scheduler** with per-branch compute/token budgets, dead-end pruning, and negative-result memory graphs (*Kosmos* / *Qualia* / *Replica* pattern).
  - **Live Stateful Jupyter/Code Sandbox MCP** + **Tiered Autonomy Policy Engine**: deterministic non-LLM verifiers (anti-leakage holdouts like `EFFECT`, statistical checks, unit tests) auto-approve safe inner-loop iterations and escalate to our existing blocking human gate only on spend, safety, or wet-lab dispatch.

### P0-4 · Rich Scientific Data & Analytical Instrument Adapter Bus (`sdl_instrument_bus`)
- **Unlocks Clusters:** C3 (Enveda/Proxima/Fathom/Capable/Biomatter), C4 (Virtual Cells), C5 (Wet Labs), C7 (CAD/EDA), C8 (Weather) — **30 of 40 startups**.
- **Gap Today:** Primarily 96-well CSV plate readers, single SMILES/CIF strings, and 12-gene toy GRNs.
- **What to Build:** First-class typed schemas, parsers, and QC fitters for the real physical files scientists use:
  - **Bio/Chem Analytical:** `.mzML`/`.raw` LC-MS/MS, XL-MS distance restraints, time-series **SPR/BLI** sensorgrams (`kon`/`koff`/`KD`), Michaelis-Menten `kcat/Km`, **AnnData `.h5ad`** time-series single-cell trajectories (with `SCAPE` bias normalization), **HELM** non-canonical peptides, and multi-component **wt% mixture/BOM** recipes (*Albert Invent*).
  - **Physical/Hardware/Geo:** **STEP/B-Rep CAD**, **GDSII/ODB++** chip layouts, unstructured VTK/tetrahedral meshes, and **Zarr/GRIB2** 4D geospatial tensors.

### P0-5 · Physical Lab, Synthesis Compiler & Embodied Robotics Bridge (`sdl_physical_bridge`)
- **Unlocks Clusters:** C5 (Autonomous Wet Labs), C3 (Capable/Biomatter), C4 (Orakl/Rivercell) — **12 of 40 startups**.
- **Gap Today:** Rehearsal twins for Opentrons OT-2 and SiLA 2; DNA-only biosecurity screening.
- **What to Build:**
  - **Synthesis & Foundry Adapters:** $\chi$DL chemical synthesis transpiler (*Chemify*), CFPS + microfluidic SPR async MCP webhooks (*Adaptyv* / *BigHat*), and split-pool synthesis → purification → QC lineage DAGs.
  - **Embodied VLA Telemetry & Interlocks:** Adapter for Vision-Language-Action robot arms (*Medra* / *Warp*) with vision-verified post-conditions, force/exotherm safety interlocks, and synchronized video/tactile traces inside PROV-O `.zip` bundles.
  - **Chemical Precursor Biosecurity Gate:** Extend `sdl_biosecurity_screening` from DNA sequences to regulated small-molecule chemical precursors and dual-use toxins.

### P0-6 · Multimodal Patent/Literature Evidence Graph & Multi-Regime Compliance Packs (`sdl_compliance_graph`)
- **Unlocks Clusters:** All 8 clusters (**40 of 40 startups**).
- **Gap Today:** Text citation verification and FDA Part 11-inspired sign-off trails.
- **What to Build:**
  - **Table/Markush/CDR-Aware Patent & Paper Extractor** (*Albert Valence* / *Converge Patent Extractor* pattern) preserving 0.1% formulation deltas and numeric assay tables.
  - **Modular Compliance Cert Packs** on top of our existing offline-verifiable RO-Crate ledger: **Nagoya Protocol / ABS** bio-origin ledgers (*Basecamp*), **GDPR patient-organoid consent** (*Orakl*), **AS9100 / DO-178C / ISO 26262 / JEDEC** engineering sign-off packs (*PhysicsX*, *Vinci*, *JuliaHub*).

---

## 4. Phased Build-vs-Partner Roadmap (Token- & Capital-Efficient)

| Phase | Target Primitives | What We Build in `SDL-OS` | What We Plug In (Don't Rebuild) | Immediate Beachhead Customers |
| :--- | :--- | :--- | :--- | :--- |
| **Phase 1 (0–90 days)** | `P0-2` (Live Lean 4 worker) + `P0-3` (Tiered autonomy + Jupyter sandbox) + `P0-5` (Chemical precursor screen + async MCP webhooks) | Real Lean 4 `.olean` attestation, tiered auto-verify vs. human-pause policies, chemical hazard gate, webhook callbacks | External LLM providers, open-source Lean 4 / Mathlib | Research agent startups (C1), AI biotech teams using Claude/Cursor |
| **Phase 2 (3–6 months)** | `P0-1` (GPU Runner Mesh) + `P0-4` (SPR/BLI, `.mzML`, `.h5ad`, wt% BOM adapters) | Containerized GPU dispatch with budget caps, `SCAPE`/`EFFECT` anti-leakage holdout gates, rich analytical parsers & fitters | Open weights (`Boltz-2`, `Chai-1`, `Orb-v3`, `OpenDDE-v2`, `OpenMM`) | Biomolecular, small-molecule, virtual-cell & materials startups (C2, C3, C4, C6) |
| **Phase 3 (6–12 months)** | `P0-4` (3D CAD/Mesh/Zarr) + `P0-5` (χDL + VLA telemetry) + `P0-6` (Patent graph + Nagoya/DO-178C packs) | 3D residual OOD gate, VLA safety interlocks + video PROV-O, multi-regime compliance cert packs | Ansys/Siemens/OpenFOAM solvers, physical robot OEMs, cloud foundries (Adaptyv/Chemify) | Autonomous wet labs, aerospace/chip engineering & weather/digital-twin teams (C5, C7, C8) |

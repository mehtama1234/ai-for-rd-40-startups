# Cluster 5: Autonomous Wet Labs & Robotic Chemistry — Synthesis

## 1. Cluster Overview & Shared SOTA

| Rank | Startup | Funding | Primary Modality | Core Wet-Lab Execution Paradigm |
| :--- | :--- | :--- | :--- | :--- |
| #10 | **Warp Sciences** | $215M Series A | Small-molecule chemistry | Custom robotic synthesis/purification workcells + human wearable teleop data capture |
| #19 | **BigHat Biosciences** | $75M Series B | Antibodies / biologics | In-house CFPS barcoded plates + liquid-handling robotics + Octet BLI (`Milliner™`) |
| #21 | **Chemify** | $70M Series B ext | Small-molecule chemistry | $\chi$DL compiler (`Chempiler`) -> modular `ChemPU`/`Curie` manifolds (`Chemifarm`) |
| #26 | **Medra** | $52M Series A | General wet-lab / bio | Vision-Language-Action ("Physical AI") arms operating ~75% of standard benchtop tools |
| #29 | **Adaptyv Biosystems** | $40M Series A | Proteins / binders | Nanoliter CFPS + microfluidic SPR foundry exposed via REST & MCP for AI agents |

**Shared SOTA Shifts:**
1. **Cell-Free & Miniaturized Biology (BigHat, Adaptyv):** Replacing multi-week cellular expression with overnight **Cell-Free Protein Synthesis (CFPS)** and microfluidic/BLI/SPR kinetic readouts compresses design-build-test cycles from months to ~1 week or days.
2. **Compilation vs. Embodied Generalism in Chemistry & Benchwork (Chemify vs. Medra/Warp):** Chemify compiles abstract chemical graphs ($\chi$DL) to dedicated plumbing manifolds; Medra and Warp bet on **Physical AI / multimodal teleoperation** (vision + touch/force) to manipulate standard glassware, solids, and legacy benchtop instruments without custom vendor APIs.
3. **Agent-Native Cloud Foundries (Adaptyv, Chemify):** Exposing physical synthesis/testing over **MCP / APIs** (Adaptyv × Anthropic) and **LLM-to-$\chi$DL** literature pipelines (Chemify) closes the loop directly from frontier reasoning models to wet-lab execution.

## 2. Key Papers, Benchmarks & IP Signals

- **Chemputation & LLM-to-Synthesis:** Chemify / Lee Cronin foundational Chemputer & $\chi$DL papers (*Science*, *Nature*), plus 2026 validation trilogy in *PNAS*, *Nature Communications Chemistry* (LLM literature-to-$\chi$DL verification), and *Nature Communications Biology* (KRAS candidates); patents covering air/water-sensitive vacuum/anhydrous reaction manifolds.
- **ML-Guided Antibody Optimization:** BigHat publications at ICLR/NeurIPS/PMLR (*Generative Humanization*, *Bayesian Optimization Informed by a Generative Model*, *Guided Sequence-Structure Generative Modeling*, *Simplicial Diffusion*); composition-of-matter patents for BHB810 (anti-CDH17 ADC) and BHB299 (pH-selective anti-CD3).
- **Multimodal Manipulation & VLA Heritage:** Medra CEO Michelle Lee's SAIL papers (*Making Sense of Vision and Touch*, ICRA Best Paper; *See, Hear, and Feel*; *Variable Impedance Control*); Warp Sciences captures similar visual + tactile traces via chemist wearable sensors (trade secret).
- **Open Protein Benchmarks:** Adaptyv's public EGFR (bioRxiv), RBX1 (ICLR 2026), and Anthropic × Adaptyv competitions anchor cross-model wet-lab ground truth.

## 3. Common Platform Needs vs. Our SDL-OS (`ai-for-sciences-gh`)

**What SDL-OS Already Covers Well:** Hardware-neutral protocol DAGs (`protocol_dsl.py`, `protocol_graph.py`), nanoliter-to-milliliter normalization, SiLA 2/gRPC + MCP 2.x tool exposure (`prepare_protocol`), OR-Tools scheduling, blocking schedule-bound human authorization (`authorization.py`), idempotent `DeviceExecutionLedger`, PROV-O RDF lineage, Benchling exports, DNA screening, and plate absorbance QC.

**Top Shared Missing Platform Primitives:**
1. **Rich Domain Instrument & Assay Primitives (Beyond SBS Absorbance):** Native protocol ops and normalized observation schemas for **time-series binding kinetics** (Octet BLI, microfluidic SPR sensorgrams), **organic synthesis manifolds** ($\chi$DL transpilation, reflux/vacuum/inert-purge/rotavap/HPLC purification), and **analytical chemistry QC** (LC-MS purity integration, NMR).
2. **Embodied Robotics & Physical Telemetry Bridge:** A VLA/robot-skill adapter layer for non-API legacy benchtop instruments (Medra/Warp), adding **vision-verified physical post-conditions** (tip/cap/plate seating), real-time **kinematic/force-torque/exotherm interlocks**, and synchronized video/tactile telemetry inside PROV-O bundles.
3. **Chemical Biosecurity & Multi-Tenant Agentic Governance:** Extending DNA sequence screening to **regulated small-molecule precursor/chemical-hazard checks** (Chemify/Warp), plus **policy-tiered human sign-off**, cross-tenant carryover/wash gates, and async agent callback webhooks for external MCP callers (Adaptyv).

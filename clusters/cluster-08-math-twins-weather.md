# Cluster 08 — Formal Math, Digital Twins, AI Physicists & Weather Forecasting

## 1. Cluster Roster & Capital Concentration

| Rank | Startup | Funding / Stage | Core Wedge | Public Transparency |
| :--- | :--- | :--- | :--- | :--- |
| `#11` | **Tomorrow.io** | $210M Series F | DeepSky Ka-band radar + TMS CubeSats, ICGen/FOCUS AI weather | High (NOAA/NASA evals, AMS/QJRMS papers) |
| `#12` | **Axiom Math** | $200M Series A ($1.6B val.) | AxiomProver + AXLE Lean 4 formal theorem proving | High (AXLE open-sourced, Putnam 12/12) |
| `#22` | **JuliaHub** | $65M Series B | Dyad 3.0 digital twin agents, SciML / ModelingToolkit, DO-178C C | High (open SciML/MTK stack & papers) |
| `#23` | **Physical Superintelligence** | $58M Seed (BEV-led) | Emmy virtual physicists, GPD open-source, Lean + multiphysics | Medium (GPD open, Emmy closed) |
| `#31` | **WindBorne Systems** | $37M Series B ($250M val.) | Atlas smart balloons (>600) + WeatherMesh AI DA & ensembles | High (WM-3 arXiv, Scripps, US11845527B1) |

## 2. Shared SOTA & Technical Convergence

1. **Verifiable Ground-Truth Loops Eliminate Hallucination:** Cluster 8 splits into two rigorous grounding paradigms—**kernel-verified formal math** (*Axiom Math*'s Lean 4 `AxiomProver`/AXLE; *PSI*'s Lean-verified Aaronson-Ambainis proof & GPD physical constraint checks) and **physical-sensor/solver grounding** (*Tomorrow.io*'s TMS/radar radiances + CRTM; *WindBorne*'s Atlas radiosonde-validated profiles; *JuliaHub*'s symbolic-numeric DAE/UDE conservation).
2. **AI-Native Data Assimilation & Latent Surrogates:** Both weather leaders bypass 6-hour legacy NWP assimilation bottlenecks via sub-hourly ML assimilation (**ICGen** score-based diffusion DA; **WindBorne AI DA** ±15-min windows + **WM-3** latent rollout at >100,000x speedup), mirroring *JuliaHub*'s **JuliaSimSurrogates** (>300x speedup via CTESNs/neural operators).
3. **Closed-Loop Sensor-to-Model Sovereignty:** *Tomorrow.io* (6U CubeSats) and *WindBorne* (>600 steerable GSBs) both vertically integrate proprietary hardware constellations with custom AI models, proving software-only forecasting hits an oceanic/cloud observation ceiling.
4. **Compiler & Verification Infrastructure as Core Product:** *Axiom* built **AXLE** (parallel Lean 4 cloud engine) and *JuliaHub* built **ModelingToolkit.jl** (symbolic index reduction/tearing → embedded C), showing agentic reasoning scales only when paired with fast, deterministic compiler/verifier runtimes.

## 3. Key Public Papers, Patents & IP Posture

- **Formal Verification & AI Physics:** *Axiom Math* — **AXLE** (arXiv) + Lean 4 formalizations of Putnam 2025 (12/12), *Stacks Project*, and 246 prime-gap bound. *PSI* — **Get Physics Done (GPD)** (GitHub) + Lean-verified proof of the **Aaronson-Ambainis conjecture**.
- **Symbolic-Numeric SciML:** *JuliaHub* — Ma et al. (2021, `arXiv:2103.05244`) on **ModelingToolkit.jl**; Rackauckas et al. (2021) on **JuliaSim / CTESNs**; Universal Differential Equations (*MLST*/SIAM); proprietary Dyad agent prompts & DO-178C toolchains.
- **Weather Hardware & Assimilation:** *Tomorrow.io* — **ICGen** score-based DA, 2026 all-sky TMS cloud DA parity with NOAA ATMS (QJRMS/AMS), SmallSat payload papers, calibration/downlink IP. *WindBorne* — **WeatherMesh-3** (arXiv Mar 2025), Scripps radiosonde validation (arXiv), and granted balloon venting patent **US11845527B1**.

## 4. Common Platform Gaps vs. Our SDL-OS (`ai-for-sciences-gh`)

SDL-OS (`ai-for-sciences-gh`) already provides **FormalGen contract checks** (`formalgen_verifier_v90.py`), **programmatic ODE model trees + falsification** (`_PROGRAMMATIC_STORE`, `sdl_hypothesis_falsifier`), **1D heat PDE & 2-layer climate EBM verifiers** (`sciml_pde.py`, `climate.py`), **closed-loop twin calibration** (`sdl_lab_digital_twin`), **fleet ops** (`sdl_fleet_ops`), and **signed RO-Crate `.zip` receipts** (`sdl_reproducibility_ledger`). Three shared platform gaps block Cluster 8 parity:

1. **Live Lean 4 Kernel & Symbolic-Numeric DAE Execution:** `frontier_router.py` explicitly notes FormalGen Lean 4 contracts are *"not run through proof tool"*, and `sciml_pde.py` covers 1D regular grids only—SDL-OS needs an **AXLE-style parallel Lean 4 / Mathlib worker** plus **acausal symbolic DAE/UDE compilation** (index reduction, tearing, adjoint stiff solvers, Noether/asymptotic oracles).
2. **4D Geospatial Assimilation & Ensemble Skill Benchmarking:** `climate.py` stops at a 0D/2-layer global mean EBM—SDL-OS lacks **Zarr/NetCDF/GRIB2 4D tensor contracts**, **all-sky radiative transfer / ±15-min streaming AI DA adapters**, and **probabilistic ensemble scoring (RMSE, CRPS, spread-skill)** for satellite/balloon observations.
3. **Safety-Critical Codegen & Lagrangian Fleet Contracts:** To match *JuliaHub*, *Tomorrow.io*, and *WindBorne*, `sdl_fleet_ops`, `sdl_governance_cert`, and `sdl_reproducibility_ledger` need **Lagrangian atmospheric/orbital telemetry schemas** and **DO-178C / ISO 26262 embedded codegen + `.olean` proof-certificate attestation**.

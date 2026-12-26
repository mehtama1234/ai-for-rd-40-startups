# 08 — PhysicsX

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#08` · `08-physicsx` |
| **Funding & Stage** | Tracked at $300M; public filings show $135M Series B (mid-2025, Atomico + $20M NVentures) & $300M Series C (June 2026, Temasek) |
| **Implied Valuation** | ~$1B (Series B ext.) → ~$2.4B (Series C, June 2026) |
| **Domain** | AI-accelerated engineering simulation, Large Physics Models (LPMs), generative design |
| **Founders** | Jacomo Corbo (Co-Founder & CEO), Robin Tuluie (Chairman); ex-Formula 1 engineers |
| **Backers** | Temasek, Atomico, Siemens, NVIDIA (NVentures), General Catalyst, Standard Investments |
| **Website / Sources** | [physicsx.ai](https://www.physicsx.ai) · AWS case studies, Verdantix, Vestbee, PitchBook |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Flagship Models** | **LGM-Aero** (~100M params, >25M 3D meshes, >10B vertices), *PX Transformer Neural Field* | Exact layer hyperparameters, loss weights, and closed model checkpoints |
| **Reference Apps** | **Ai.rplane** (zero/few-shot aerospace aerodynamics & structural stress) | Customer-specific enterprise fine-tuned deployments and SLAs |
| **Data Factory** | **PXNetCar** & AWS Batch/EKS pipelines generating tens of thousands of RANS CFD runs | Automated mesh-repair heuristics and internal solver convergence filtering |
| **Ecosystem Stack** | Siemens Xcelerator CFD/FEA integration, AWS compute, NVIDIA acceleration | Internal API schemas and proprietary CAD-to-tensor preprocessing code |
| **IP & Papers** | Technical blogs on OOD scaling and hybrid CAE-AI workflows | Open-weight releases (none); core IP held via trade secrets & patents |

### Architecture, Simulation & SOTA Status
- **Large Physics Models (LPMs) & Neural PDEs:** Learns continuous physical field operators mapping arbitrary 3D engineering shapes and boundary conditions directly to velocity, pressure, stress, temperature, and scalar forces (lift, drag).
- **LGM-Aero Scale:** Pre-trained on >25M diverse 3D meshes (>10B vertices) paired with high-fidelity Siemens Xcelerator CFD/FEA data, compressing concept exploration from months to hours.
- **Industrial Data Factory:** Generates massive synthetic RANS CFD datasets (*PXNetCar*) on AWS EKS/Batch because public academic datasets lack industrial geometric diversity.
- **Public Papers / Patents / SOTA:** Prioritizes commercial IP and software licensing over academic publishing; demonstrates SOTA zero/few-shot generalization on out-of-distribution (OOD) 3D meshes across aerospace, auto, marine, and renewables.

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **25M+ Mesh Data Corpus** | Proprietary *Data Factory* yields geometric and physics diversity unreachable without millions of automated CFD/FEA runs. |
| **Siemens Strategic Lock-In** | Siemens equity + Xcelerator/Simcenter integration embeds PhysicsX inside global industrial digital-twin workflows. |
| **F1 Engineering Pedigree** | Ex-F1 founders understand mesh sensitivity, turbulence modeling limits, and real aerodynamic design tolerances. |
| **Hybrid Solver Verification** | Keeps high-fidelity numerical solvers as final signoff gates while LPMs accelerate upstream generative exploration. |

### What It Takes to Build It
- **Cloud Solver Orchestration:** AWS Batch/EKS + OpenFOAM/Simcenter pipelines executing tens of thousands of automated RANS/FEA simulations.
- **Mesh-Agnostic Neural Fields:** Neural operators and point/graph transformers scaling stably across 10B+ vertices.
- **Spatial OOD Fallbacks:** Per-element uncertainty estimators triggering automatic fallback to full numerical CFD/FEA on novel geometries.
- **Multi-Physics Boundary Generalization:** Accurate conditioning across Mach/Reynolds regimes, turbulence closures, and coupled thermal-structural loads.
- **Enterprise CAE Deployment:** Seamless NX/Simcenter plugins enabling aerodynamicists to query surrogates inside existing CAD sessions.
- **Verification Benchmarks:** Standardized blind test suites comparing surrogate force/moment accuracy against wind-tunnel and high-order CFD data.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **PDE Benchmarks** | `sciml_pde.py` verifies 1D/2D FTCS/Crank-Nicolson CFL stability and exact $L_2 / L_\infty$ error | 3D surface/volumetric field schemas, force integration ($C_L, C_D$), and 3D RANS residual checks |
| **OOD & Uncertainty** | `sdl_uncertainty_shift` calibrates split-conformal coverage under covariate shift | Node/element-level 3D spatial OOD gating that auto-triggers full CFD/FEA solver fallback |
| **Compute Orchestration** | Queue routing (`cpu_analytics`, `eda_cad_sim`) in `sdl_registry` | Containerized HPC/cloud batch orchestrator for OpenFOAM, Simcenter, and CalculiX data factories |
| **Pre-Flight Safety** | `sdl_verifier_suite` enforces FormalGen unit/range bounds before job launch | 3D mesh topology validity, watertightness, and Reynolds/Mach regime range verifiers |
| **Audit & Receipts** | `sdl_reproducibility_ledger` produces offline-verifiable `.zip` / RO-Crate study records | Provenance hashing for multi-gigabyte VTK/CGNS mesh fields and surrogate model versions |

### Summary Assessment
- **Already Strong:** Gated PDE residual verification, split-conformal shift calibration, and signed RO-Crate study receipts map cleanly onto PhysicsX's hybrid AI-plus-solver verification loop.
- **Primary Gaps:** Needs 3D VTK/CGNS mesh field contracts, cloud CFD/FEA batch orchestration, and spatial OOD fallback triggers.

### Priority SDL-OS Extensions for PhysicsX-Class Workflows
- **Mesh & Field Schema:** Support CGNS/VTK surface and volumetric fields plus automated force/moment integration checks ($C_L, C_D, C_M$).
- **Data Factory Runner:** Add containerized `eda_cad_sim` / `cfd_batch` execution adapters for OpenFOAM, CalculiX, and Siemens Simcenter on cloud clusters.
- **Spatial Conformal Gate:** Generalize `sdl_uncertainty_shift` from scalar covariates to per-vertex field uncertainty that escalates uncertain shapes to RANS.
- **Watertightness FormalGen:** Enforce pre-flight boundary-layer $y^+$ range, Mach/Re regime, and surface mesh closure checks before GPU surrogate inference.
- **Mass & Momentum Conservation:** Verify surface/volume flux conservation on LPM outputs prior to downstream aerodynamic optimization.
- **Siemens Xcelerator Adapter:** Log Simcenter simulation inputs, solver versions, and mesh quality metrics into `sdl_reproducibility_ledger`.
- **Zero-Shot Benchmark Suite:** Add standardized DrivAer/Ahmed-body/wing OOD benchmark baselines into `sdl_live_benchmarks`.
- **Multi-Fidelity Routing:** Route cheap LPM screening vs. expensive RANS verification via `sdl_multifidelity` cost-accuracy policies.
- **Artifact Deduplication:** Store SHA-256 content-addressed mesh manifests inside `.zip` RO-Crate receipts without bloating bundle size.
- **Human Signoff Hooks:** Pause generative design sweeps for engineer approval whenever predicted structural safety factors fall near threshold.

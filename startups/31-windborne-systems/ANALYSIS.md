# 31 — WindBorne Systems

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#31` · `31-windborne-systems` |
| **Funding & Stage** | $37M Series B ($250M val., co-led by Khosla Ventures & Galvanize; >$62M total raised) |
| **Domain** | Autonomous weather balloons (*in-situ* sensing) + AI data assimilation & global forecasting |
| **Key Assets** | **Atlas** Global Sounding Balloon (GSB) constellation (>600 active), **WeatherMesh (WM-2/3/6)**, **AI DA** |
| **Website / Sources** | [windbornesystems.com](https://windbornesystems.com) · arXiv (WM-3, Scripps), USPTO (`US11845527B1`), TNW, AMS |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Balloon Hardware** | **Atlas** GSBs (>600 active): autonomous altitude-controlled, multi-week/month flights profiling 1–20 km (T, P, RH, wind); patented venting (`US11845527B1`) | Unit manufacturing BOM, fleet attrition/recovery rates, and active steering/route-planning algorithms |
| **AI Forecasting Models** | **WeatherMesh-2**, **WM-3** (latent rollout; 14-day 0.25° global forecast in 12s on 1× RTX 4090, up to 37.7% RMSE reduction), **WM-6** (128-member ensemble, `WM-6-3km` 15-min CONUS) | Closed WM-3/WM-6 model weights, exact neural architectures, and training corpus curation details |
| **Data Assimilation** | End-to-end **AI Data Assimilation (AI DA)** ingesting ±15-min windows of GSB + satellite/radar/surface feeds | AI DA loss functions, observation-error covariance models, and real-time operational pipeline code |
| **Validation & Customers** | Side-by-side radiosonde validation with **Scripps**; U.S. Navy, U.S. Air Force, NOAA integration; energy/ag/trading buyers | Contract values, SLA accuracy guarantees, and proprietary commercial customer feeds |

### Architecture, Assimilation & SOTA Status
- **Global Sounding Balloons (GSBs):** Address the ~85% oceanic/remote *in-situ* observation gap by actively controlling altitude via gas venting/ballast (`US11845527B1`), capturing vertical profiles unattainable by drifting balloons or coarse satellite retrievals.
- **WeatherMesh Latent Rollout & Ensembles:** **WM-3** (arXiv March 2025) eliminates encode-decode bottlenecks via direct latent-space rollouts, achieving >100,000x speedup vs. physics NWP (12s on 1× RTX 4090). **WM-6** adds a 128-member probabilistic ensemble (SOTA CRPS claims) and 3 km CONUS regional 15-min updates.
- **Public Papers / Patents / SOTA:** arXiv preprints for **WeatherMesh-3** (*"WeatherMesh-3: Fast and accurate operational global weather forecasting"*) and **Scripps radiosonde validation**; granted patent **US11845527B1** (*"Atmospheric measuring techniques with balloons having venting system that vents gas with diminished balloon elasticity"*).

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Proprietary *In-Situ* Oceanic Data** | >600 active GSBs capture real-time vertical profiles over oceans where pure-software AI weather models are blind. |
| **Hardware + AI DA Flywheel** | End-to-end AI Data Assimilation ingests proprietary ±15-min balloon feeds directly into WM-6 without waiting for ECMWF/GFS analyses. |
| **Patented Long-Duration Flight** | Granted IP (`US11845527B1`) and field-proven multi-month balloon ops create a multi-year physical barrier for software-only rivals. |
| **Defense & Sovereign Pull** | U.S. Navy, Air Force, and NOAA adoption funds fleet scaling while validating sensor accuracy via Scripps. |

### What It Takes to Build It
- **Autonomous Stratospheric Hardware:** Lightweight, low-cost, steerable balloons with reliable satellite telemetry, power, and calibrated radiosonde-grade sensors.
- **Fleet Trajectory & Airspace Ops:** Automated wind-layer altitude routing, NOTAM/airspace compliance, and global launch/logistics networks.
- **Observation-Native AI DA:** Neural assimilation architectures ingesting irregular, asynchronous Lagrangian balloon tracks alongside gridded radar/satellite fields.
- **Sensor Calibration & Drift QC:** Continuous cross-checking against reference radiosondes (Scripps-class) to reject faulty sensor packets before assimilation.
- **High-Throughput Latent Inference:** Optimized GPU serving executing 14-day global rollouts in seconds with minimal compute overhead.
- **Probabilistic Ensemble Serving:** Sub-minute 128-member ensemble inference (`CRPS`-calibrated) for extreme-event and energy-market customers.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Autonomous Fleet Ops** | `sdl_fleet_ops` & `sdl_lab_robotics` coordinate multi-device schedules and safety boundaries | **Lagrangian atmospheric fleet routing**, wind-layer altitude control, and airspace/geofence safety gates |
| **Atmospheric Physics** | `climate.py` models global mean 2-layer radiative balance ODEs | 3D/4D global gridded atmospheric state schemas (0.25° global / 3 km CONUS) and vertical sounding profiles |
| **Uncertainty & Ensembles** | `sdl_uncertainty_shift` calibrates split-conformal intervals under covariate shift | Spatiotemporal **128-member ensemble CRPS/Brier scoring** and extreme-tail calibration for probabilistic weather |
| **Streaming Assimilation** | `sdl_lab_digital_twin` updates twin states from sequential lab sensor cycles | Asynchronous **±15-min multi-modal AI Data Assimilation** fusing sparse Lagrangian balloons with gridded fields |
| **Provenance & Receipts** | `sdl_reproducibility_ledger` produces tamper-evident RO-Crate `.zip` bundles | Verifiable telemetry-to-forecast lineage linking raw GSB sensor packets (`US11845527B1`-class) to ensembles |

### Summary Assessment
- **Already Strong:** `sdl_fleet_ops`, `sdl_lab_digital_twin`, conformal uncertainty (`sdl_uncertainty_shift`), and signed RO-Crate receipts align well with WindBorne's closed-loop sensor-to-forecast pipeline.
- **Primary Gaps:** SDL-OS lacks **Lagrangian sensor-network ingestion**, **gridded 4D atmospheric data assimilation**, and **ensemble meteorological skill benchmarks (RMSE/CRPS)**.

### Priority SDL-OS Extensions for WindBorne-Class Workflows
- **Lagrangian Sounding Schema:** Add vertical-profile contracts (`T, P, RH, u, v` vs. altitude/time/lat/lon) into `sdl_common`.
- **4D Atmospheric Grid Support:** Support 0.25° global and 3 km regional Zarr/NetCDF forecast tensors alongside 1D/2D `sciml_pde.py` grids.
- **Streaming AI-DA Adapter:** Extend `sdl_lab_digital_twin` to ingest ±15-min asynchronous *in-situ* + satellite/radar observation windows.
- **Fleet Trajectory & Airspace Gates:** Add wind-layer altitude planning and geofence/NOTAM safety checks to `sdl_fleet_ops` and `formalgen_verifier_v90.py`.
- **Ensemble Weather Benchmarks:** Implement CRPS, spread-skill ratio, and extreme-quantile scoring inside `sdl_live_benchmarks`.
- **Radiosonde QC Gate:** Automate sensor-drift and outlier quarantine checks modeled on Scripps side-by-side validation protocols.
- **Telemetry-to-Forecast Lineage:** Link individual balloon packet hashes to ensemble forecast runs inside `sdl_reproducibility_ledger`.
- **Energy & Extreme-Event Alerts:** Add conformal tail-risk triggers in `sdl_uncertainty_shift` for grid and defense downstream consumers.
- **Observation-Impact Attribution:** Track marginal RMSE/CRPS improvement per balloon sounding batch inside `sdl_live_benchmarks`.
- **Multi-Modal Window Sync:** Align ±15-min Lagrangian balloon telemetry with geostationary/radar streams via unified timestamp contracts.

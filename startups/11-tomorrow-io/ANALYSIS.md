# 11 — Tomorrow.io

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#11` · `11-tomorrow-io` |
| **Funding & Stage** | $210M Series F ($175M initial + $35M extension; Pitango, Harel Insurance, Stonecourt, HarbourVest) |
| **Domain** | Space-based weather intelligence, proprietary satellite constellation & AI forecasting |
| **Key Assets** | **DeepSky** constellation (`Tomorrow-R1/-R2` Ka-band radars + `TMS` microwave sounders), **ICGen**, **FOCUS** |
| **Website / Sources** | [tomorrow.io](https://www.tomorrow.io) · NOAA/NESDIS, NASA CDSA, SmallSat, AMS/QJRMS, Seraphim |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Space Hardware** | 6U CubeSat constellation (**DeepSky**): active Ka-band radars (`Tomorrow-R1/-R2`, ~35.5–36 GHz) + 12-channel passive **TMS** microwave sounders (~91–204 GHz across W/F/G-bands) | Exact unit manufacturing costs, constellation attrition rates, and launch manifest schedules |
| **Data Assimilation** | All-sky radiance assimilation in **JEDI-FV3** / **CRTM v3.1+** with symmetric/asymmetric cloud-impact (SCI) error models; **ICGen** score-based diffusion DA | Proprietary calibration coefficients and real-time operational quality-control weights |
| **AI Models** | **FOCUS** observation-driven architecture; deep CNN multi-sensor precipitation retrievals (~4 km, 5-min refresh) | Closed FOCUS model weights, training dataset mix, and inference serving SLAs |
| **Validation & Trials** | NASA CDSA evaluation task order; NOAA/NESDIS OSEs/OSSEs into UFS-ATM; moisture impact parity with NOAA ATMS | Commercial enterprise retention metrics and defense/aviation contract pricing |

### Architecture, Assimilation & SOTA Status
- **Hybrid Radar + Sounder Constellation:** Active Ka-band spaceborne radars (`Tomorrow-R1/-R2`, calibrated against NEXRAD) pair with sun-synchronous/inclined **TMS** passive microwave sounders (91 GHz window, 118.75 GHz $O_2$ temperature, 183/204 GHz $H_2O$ bands) targeting sub-hourly global refresh.
- **All-Sky & Score-Based Assimilation:** Peer-reviewed 2026 findings demonstrate all-sky TMS radiance assimilation through clouds with moisture impact comparable to NOAA ATMS. **ICGen** (*"ICGen: A method to generate initial conditions from Tomorrow.io's constellation of microwave sounders using score based data assimilation"*) uses score-based diffusion models to convert high-cadence satellite feeds into NWP initial conditions without 6-hour synoptic lag.
- **Public Papers / Patents / SOTA:** SmallSat papers on payload calibration/FOC; QJRMS/AMS & ESS Open Archive papers on cloud-affected DA and 4 km CNN precipitation retrievals. Patent filings center on space-based radar/microwave calibration, radiometer payloads, downlink architectures, and ML-driven assimilation pipelines (exact patent numbers undisclosed in public summaries).

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **Proprietary Space Sensors** | Owning 6U Ka-band radar + 12-channel TMS CubeSats fills oceanic/cloud-covered gaps legacy government satellites miss. |
| **All-Sky DA Parity** | Proven JEDI/CRTM + score-based **ICGen** assimilation unlocks value from raw L1B-TBR radiances inside operational NWP. |
| **Sub-Hourly Observation Loop** | Rapid, observation-driven **FOCUS** updates bypass delayed 6-hour government NWP cycles for aviation, defense, and energy. |
| **Institutional Credibility** | NASA CDSA and NOAA/NESDIS JEDI/UFS evaluations validate commercial L1B data quality for sovereign buyers. |

### What It Takes to Build It
- **Spaceflight & RF Engineering:** Miniaturized Ka-band software-defined radars and 91–204 GHz radiometers surviving 6U CubeSat thermal/power budgets.
- **Radiative Transfer & All-Sky DA:** Custom CRTM observation operators with cloud-impact error models and score-based diffusion DA pipelines.
- **Global Ground & Downlink Ops:** Low-latency orbital telemetry ingestion feeding 5-minute precipitation and atmospheric-state updates.
- **Cross-Calibration Pipelines:** Continuous radiance bias correction and radar reflectivity matching against NEXRAD and ATMS benchmarks.
- **Sovereign Data Integration:** Packaging L1B-TBR and precipitation products into NOAA JEDI/UFS and NASA CDSA schemas.
- **Enterprise Resilience Workflows:** Translating gridded atmospheric states into automated decision triggers for airlines, utilities, and defense.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Climate & Atmospheric Physics** | `climate.py` integrates 2-layer Held/Geoffroy radiative energy-balance ODEs (`energy_balance_radiative_forcing`) | 3D atmospheric radiative transfer (CRTM), microwave brightness-temperature operators, and 4D/score-based DA |
| **PDE & Numerical Verification** | `sciml_pde.py` checks 1D PDE CFL stability and analytical Fourier errors | Global spherical/cubed-sphere (FV3) conservation and forecast skill scoring (RMSE, CRPS, anomaly correlation) |
| **Pre-Flight Contracts** | `formalgen_verifier_v90.py` enforces unit/range contracts prior to execution | Satellite L1B radiance bounds, channel frequency/noise-equivalent $\Delta T$ checks, and orbital ephemeris gates |
| **Digital Twins & Telemetry** | `sdl_lab_digital_twin` runs sensor-calibrated closed-loop fault monitoring | High-throughput orbital/geospatial ingestion (NetCDF/Zarr/GRIB2) and sub-hourly streaming DA windows |
| **Provenance & Receipts** | `sdl_reproducibility_ledger` creates signed RO-Crate `.zip` audit bundles | Content-addressed lineage for multi-TB L1B satellite swaths, initial-condition ensembles, and forecasts |

### Summary Assessment
- **Already Strong:** Provenance receipts (`sdl_reproducibility_ledger`), pre-flight FormalGen unit contracts, and closed-loop twin telemetry patterns provide an auditable shell.
- **Primary Gaps:** SDL-OS lacks **geospatial tensor/GRIB2/Zarr contracts**, **radiative-transfer observation operators (CRTM/all-sky DA)**, and **probabilistic weather skill verification (CRPS/RMSE ensembles)**—currently limited to a 0D/2-layer climate EBM.

### Priority SDL-OS Extensions for Tomorrow.io-Class Workflows
- **Geospatial Tensor Schemas:** Add NetCDF/Zarr/GRIB2 contracts for cubed-sphere and lat-lon atmospheric state tensors.
- **Radiative Transfer Gate:** Integrate column/all-sky CRTM observation-operator residual checks alongside `climate.py`.
- **L1B Calibration Contracts:** Enforce microwave channel frequency, brightness-temperature bounds, and calibration-target checks in `formalgen_verifier_v90.py`.
- **Streaming DA Windows:** Extend `sdl_lab_digital_twin` to ingest asynchronous satellite swaths for sub-hourly initial-condition updates.
- **Weather Skill Benchmarks:** Add 500 hPa geopotential RMSE, moisture impact, and ensemble CRPS scoring to `sdl_live_benchmarks`.
- **Orbital Telemetry Provenance:** Store content-addressed swath manifests and model weights in `sdl_reproducibility_ledger` RO-Crates.
- **Sovereign Agency Adapters:** Package JEDI/UFS-compatible OSE/OSSE evaluation artifacts for NOAA/NASA audit workflows.
- **Compute Queue Routing:** Add GPU-accelerated diffusion-DA and inference profiles to `sdl_registry` scheduling policies.
- **All-Sky Cloud Flagging:** Verify symmetric/asymmetric cloud-impact (SCI) observation error bounds prior to radiance ingestion.
- **Enterprise Alert Contracts:** Emit deterministic aviation/grid threshold triggers wrapped in signed RO-Crate decision receipts.

# Cluster 07 — Engineering, Physics Simulation & Hardware Design AI

## 1. Cluster Roster & Capital Concentration

| Rank | Startup | Funding / Stage | Core Wedge | Public Transparency |
| :--- | :--- | :--- | :--- | :--- |
| `#01` | **Project Prometheus** | $6.2B + $12B Series B (~$41B val.) | "Artificial General Engineer" physical world models | Very low (stealth; trade secrets) |
| `#08` | **PhysicsX** | $135M B / $300M C (~$2.4B val.) | LGM-Aero, Large Physics Models, RANS Data Factory | Medium (model names, case studies) |
| `#09` | **Vinci** | $250M Series B ($1.5B val.) | Multi-scale IC/HBM thermal & warpage physics AI | Medium (vertical, Universal Meshes) |
| `#14` | **Dulo** | $130M Seed | Hardware foundation models ("Eng. Superintelligence") | Very low (stealth; no papers) |
| `#17` | **Neural Concept** | $100M Series C | Geodesic 3D deep learning & Engineering Intelligence | High (EPFL papers, OEM logos) |

## 2. Shared SOTA & Technical Convergence

1. **Geometry-Conditioned Physics Foundation Models:** All five move beyond text-only LLMs toward continuous 3D spatiotemporal models—neural operators and *PX Transformer Neural Fields* (*PhysicsX*), geodesic manifold CNNs (*Neural Concept*), and physics-grounded world models (*Prometheus*, *Vinci*, *Dulo*).
2. **Breaking the CAD-to-Mesh Bottleneck:** Legacy FEA/CFD stalls on raw industrial B-reps and multi-scale chip packages. SOTA divides into **mesh-invariant manifold operators** (*GeodesicMeshConv*, *DeepGeo*, *MeshSDF*) and **automated conforming meshing** (*Universal Meshes* from Kabaria's Stanford thesis; *PhysicsX*'s 25M-mesh / 10B-vertex pre-training corpus).
3. **Solver-Grounded Data Factories & Hybrid Signoff:** Pure neural surrogates hallucinate unphysical stresses or break conservation laws. Leaders compute petabyte/multi-million-mesh synthetic datasets from numerical solvers (Siemens Xcelerator, OpenFOAM, RANS) and retain first-principles PDE checks or certified solvers as verification gates.
4. **Firewall-Isolated IP & Vendor Ecosystem Embedding:** Semiconductor and aerospace OEMs require zero-data-leakage deployment (*Vinci*'s zero-customer-training-data on-prem inference) and deep interoperability with Siemens, Ansys, NVIDIA, and AWS.

## 3. Key Public Papers, Lineage & IP Posture

- **Neural Concept / EPFL CVLab (Open SOTA):** *Geodesic Convolutional Shape Optimization* (ICML), *Geodesic CNNs on Riemannian Manifolds*, *DeepGeo* (AIAA Best Student Paper), *MeshSDF* (NeurIPS), and *DEBOSH* (Deep Bayesian Shape Optimization).
- **Vinci / Stanford (Meshing SOTA):** Hardik Kabaria & Adrian Lew's *Universal Meshes* (Stanford PhD, 2015) for conforming tetrahedral meshing across complex/moving boundaries.
- **PhysicsX (Industrial Scaling SOTA):** *LGM-Aero* (100M params, 25M+ meshes, 10B+ vertices), *PXNetCar* (industrial RANS dataset), and *PX Transformer Neural Field*; IP protected via trade secrets and commercial software licensing.
- **Project Prometheus & Dulo (Stealth IP):** No published papers or indexed corporate patents; rely on massive capital ($18.2B and $130M Seed) for compute clusters, data factories, and trade-secret architectures.

## 4. Common Platform Gaps vs. Our SDL-OS (`ai-for-sciences-gh`)

SDL-OS (`ai-for-sciences-gh`) already provides **1D/2D PDE conservation/CFL verifiers** (`sciml_pde.py`), **9-corner CMOS PVT & ngspice compilation** (`analog_circuits.py`), **FormalGen unit/range gates** (`sdl_verifier_suite`), **conformal covariate-shift coverage** (`sdl_uncertainty_shift`), **MuJoCo workcell twins** (`sdl_mujoco_workcell`), and **offline tamper-evident `.zip`/RO-Crate receipts** (`sdl_reproducibility_ledger`). To serve Cluster 7 engineering workflows, SDL-OS needs three shared primitives:

1. **3D B-Rep CAD, EDA & Unstructured Mesh Kernel:** Native data contracts and parsers for STEP/IGES/GDSII/ODB++/VTK/tetrahedral meshes plus GD&T tolerance graphs (extending beyond 1D/2D regular grids and SPICE netlists).
2. **3D Neural Surrogate & Solver-Residual Gate:** GPU-backed neural operator runtime with field-level conservation checks (Navier-Stokes mass/momentum, thermo-mechanical equilibrium) and spatial OOD uncertainty triggers that auto-escalate to certified CFD/FEA solvers.
3. **Industrial CAE/EDA Connectors & Engineering Cert Packs:** Bi-directional adapters for Siemens Simcenter/NX, Ansys, OpenFOAM, and 2.5D/3D IC thermal-warpage stacks, paired with AS9100 / DO-178C / ISO 26262 signoff templates alongside existing FDA 21 CFR Part 11 trails.

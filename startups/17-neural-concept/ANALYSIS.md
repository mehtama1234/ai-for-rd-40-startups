# 17 — Neural Concept

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank & Slug** | `#17` · `17-neural-concept` |
| **Funding & Stage** | $27M Series B (2024); $100M Series C (led by Goldman Sachs Alternatives) |
| **Implied Valuation** | Undisclosed |
| **Domain** | 3D Geometric Deep Learning, Engineering Intelligence, CAE/CFD/FEA acceleration & generative CAD |
| **Founders** | Dr. Pierre Baqué (CEO), Théophile Allard, Thomas von Tschammer, Dr. Jonathan Donier (EPFL CVLab, 2019) |
| **Backers** | Goldman Sachs Alternatives, Forestay Capital, Alven, HTGF, D.E. Shaw Ventures, Aster Capital |
| **Website / Sources** | [neuralconcept.com](https://www.neuralconcept.com) · EPFL CVLab papers, Goldman Sachs release, Vestbee |

## 2. What They Do & Technical Approach

### Public vs. Undisclosed
| Dimension | Publicly Confirmed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Core Math** | **Geodesic CNNs / GeodesicMeshConv** on Riemannian manifolds; *DeepGeo*, *MeshSDF*, *DEBOSH* | Proprietary production encoders and multi-physics loss scaling |
| **Product Platform** | *Neural Concept Shape* / Engineering Intelligence Platform + generative CAD roadmap | Internal cloud/on-prem runtime benchmarks and model weight checkpoints |
| **Named Customers** | GM, Renault Group, Airbus, Safran, Leonardo, GE Vernova, multiple Formula 1 teams | Proprietary OEM geometry/CFD training datasets and contract values |
| **Vendor Stack** | Integrations with **Nvidia, Siemens, Ansys, Microsoft, AWS** | Specific private connector APIs and solver-plugin licensing terms |
| **Impact Claims** | 10x–75% compression of product development cycles; millisecond surrogate inference | Detailed out-of-sample error bounds across classified OEM benchmarks |

### Architecture, Simulation & SOTA Status
- **Geodesic Convolutional Neural Networks (GCNNs):** Processes raw, unstructured 3D CAD/CAE surface meshes via local geodesic polar coordinate patches along curved manifolds, avoiding Euclidean voxelization and manual parameterization.
- **Real-Time Surrogates & Gradient Optimization:** Predicts dense surface/volumetric fields (pressure, velocity, temperature, stress) and global scalars (drag) in milliseconds, enabling closed-loop gradient-descent shape optimization.
- **Generative CAD & Engineering Copilots:** Series C funding expands physics-aware copilots and generative CAD layers across automotive, aerospace, and energy engineering teams.
- **Public Papers / Patents / SOTA:** Strongest open academic lineage in Cluster 7 (with Prof. Pascal Fua, EPFL): *Geodesic Convolutional Shape Optimization* (ICML), *Geodesic CNNs on Riemannian Manifolds*, *DeepGeo* (AIAA Best Student Paper), *MeshSDF* (NeurIPS), and *DEBOSH* (Deep Bayesian Shape Optimization).

## 3. Competitive Moat & What It Takes to Build It

| Moat Pillar | Current Advantage & Required Execution |
| :--- | :--- |
| **7-Year OEM Production Base** | Embedded inside live pipelines at GM, Renault, Airbus, Safran, Leonardo, GE Vernova, and F1 teams. |
| **Mesh-Invariant Manifold Math** | Geodesic convolutions + *DeepGeo* / *MeshSDF* generalize across arbitrary CAD topology edits without re-meshing. |
| **Cross-Vendor Intelligence Layer** | Partnering across **Ansys, Siemens, Nvidia, AWS, Microsoft** avoids single-CAE lock-in. |
| **ECO Reduction & CAE Signoff** | Cuts late-stage Engineering Change Orders (ECOs) while leaving final regulatory signoff to certified CFD/FEA solvers. |

### What It Takes to Build It
- **Mesh-Invariant Operators:** Manifold-aware 3D GNN/GCNN kernels invariant to triangulation density and vertex ordering.
- **Differentiable CAD Parameterization:** Implicit/iso-surface modules (*MeshSDF*-style) enabling constrained gradient-based shape optimization.
- **Bidirectional CAE Connectors:** Adapters for Ansys, Siemens NX/Simcenter, and OpenFOAM synchronizing geometry revisions with solver histories.
- **Multi-Objective Tradeoff Loops:** Bayesian acquisition (*DEBOSH*) balancing conflicting targets like drag, downforce, thermal cooling, and structural stiffness.
- **Generative CAD Synthesis:** Translating optimized surface meshes back into editable parametric B-rep CAD solids for downstream manufacturing.
- **Enterprise Change Governance:** Role-based model sharing, uncertainty flags, and solver-verified signoff workflows across distributed OEM engineering teams.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### Coverage vs. Missing Primitives
| Capability Area | What SDL-OS Already Covers | Missing Platform Primitives |
| :--- | :--- | :--- |
| **Active Optimization** | `CONJECTURE_VERIFY_BENCH` picks next experiments where top valid models disagree (analogous to *DEBOSH*) | Differentiable 3D shape deformation & multi-objective geometric optimization (`sdl domain optimize` is scalar/vector) |
| **3D Geometry & Meshes** | Molecular 3D conformers (`sdl_3d_docking_strain`) and MuJoCo XMLs (`sdl_mujoco_workcell`) | Unstructured surface/volume CAE meshes, geodesic polar operators, and differentiable SDF extraction |
| **PDE Benchmarking** | `sciml_pde.py` verifies exact $L_2 / L_\infty$ solver residuals on 1D/2D benchmarks | 3D surface pressure/velocity/thermal field error metrics against reference Ansys/OpenFOAM runs |
| **CAE Integrations** | Benchling, SiLA 2, OT-2, and ngspice compilers (`analog_circuits.py`) | Bidirectional connectors for Ansys, Siemens Simcenter/NX, OpenFOAM, and STEP/STL pipelines |
| **Audit & Provenance** | `sdl_reproducibility_ledger` emits signed `.zip` / RO-Crate study dossiers | Multi-revision CAD-to-surrogate lineage tracking for OEM Engineering Change Order (ECO) audits |

### Summary Assessment
- **Already Strong:** Model-disagreement experiment selection (*DEBOSH* analogue), exact PDE residual scoring, and signed study dossiers match Neural Concept's closed-loop optimization flow.
- **Primary Gaps:** Needs unstructured 3D manifold mesh primitives, differentiable shape optimization loops, and bidirectional Ansys/Siemens/OpenFOAM adapters.

### Priority SDL-OS Extensions for Neural Concept-Class Workflows
- **Manifold Mesh Primitive:** Support unstructured triangular/tetrahedral meshes, geodesic neighborhood descriptors, and SDF iso-surface contracts.
- **3D Shape Optimization Loop:** Extend `sdl domain optimize` beyond scalar vectors to bounded 3D shape perturbations with packaging/clearance constraints.
- **CAE Vendor Bridges:** Build bidirectional adapters for Ansys, Siemens Simcenter/NX, and OpenFOAM to log training simulations and verify optimized shapes.
- **ECO Provenance Receipts:** Link baseline CAD, surrogate predictions, Bayesian acquisition steps, and final CFD validation into `.zip` ECO dossiers.
- **Geodesic Quality Checks:** Add pre-flight mesh-quality checks (skewness, aspect ratio, non-manifold edges) before GCNN inference.
- **Gradient Bounds FormalGen:** Constrain shape-optimization steps with minimum wall-thickness, draft-angle, and curvature continuity rules.
- **Bayesian Acquisition Sync:** Connect `CONJECTURE_VERIFY_BENCH` active-learning policies with *DEBOSH*-style multi-objective Pareto tracking.
- **Surface Field Residual Audit:** Compute per-patch pressure/heat-flux errors when comparing neural surrogate predictions against reference CFD.
- **B-Rep Export Verification:** Verify that generative CAD / *MeshSDF* iso-surfaces re-export to watertight STEP solids without self-intersections.
- **Multi-Team RBAC & Audit:** Map OEM engineering roles onto Postgres 16 RLS workspaces for traceable cross-supplier design reviews.

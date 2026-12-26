# 37 — Converge Bio

## 1. Snapshot

| Field | Details |
| :--- | :--- |
| **Rank / Slug** | `#37` / `37-converge-bio` |
| **Funding** | **$25M Series A** ($30M total) |
| **Investors** | Bessemer Venture Partners (lead), TLV Partners, Vintage, Saras Capital, Meta/OpenAI/Wiz angels; Gates Foundation grant |
| **Domain** | Generative AI platforms for biopharma drug discovery: antibody design, target/biomarker ID, protein expression/CMC, plant genomics |
| **Founders & HQ** | Dov Gertz (CEO), Oded Kalev (CTO), Dr. Iddo Weiner (CSO) · Boston, MA & Tel Aviv, Israel |
| **Website / Sources** | https://www.converge-bio.com · bioRxiv preprints (May 2026), Hugging Face (`ConvergeBio`), company whitepapers |

## 2. What They Do & Technical Approach

Converge Bio builds integrated generative AI workflows trained on DNA, RNA, protein, and single-cell sequences to bridge in-silico model predictions and wet-lab therapeutic development across oncology, immunology, neurodegeneration, and agriculture.

### Platforms, Papers & Open Artifacts
- **ConvergeAB™ (Antibody Engineering):** Target-aware generative optimization across heavy/light chains, humanization, de-immunization, and multi-parameter developability.
  - *bioRxiv (May 2026):* *"Zero-Shot Design of a Biobetter Cetuximab: Enhanced EGFR Affinity with Preserved Developability"* (Iddo Weiner).
  - *Whitepaper Benchmark:* Evaluated `ConvergeAB™` leads on developability/manufacturability against FDA-approved blockbusters (Keytruda, Humira).
- **ConvergeCELL (Single-Cell Transcriptomics):** Patient-level foundation model trained on **>20 million cells** across thousands of patients.
  - *bioRxiv (May 2026):* *"ConvergeCELL: An end-to-end platform from patient transcriptomics to therapeutic hypotheses"* (Shahar et al.), recovering targets in lupus, multiple myeloma, and sepsis.
- **Converge Patent Extractor:** OCR + computer-vision pipeline parsing US, EP, AU, and WO patent PDFs into evidence graphs of antibody sequences, CDRs, affinity, and stability metrics for biobetter and FTO analysis.
- **Open-Source (Hugging Face):** `OAS-unpaired` streaming antibody dataset and Apache-2.0 `virtual-cell-patient` / `virtual-cell-distil-bulk` weights.
- **Domain Expansion:** Beyond human therapeutics (oncology, immunology, neurodegeneration), Converge applies long-context genomic models to crop resilience under a Gates Foundation grant.

### Public vs. Undisclosed

| Dimension | Publicly Disclosed | Undisclosed / Proprietary |
| :--- | :--- | :--- |
| **Models & Data** | `ConvergeCELL` (>20M cells), `virtual-cell-*` Apache-2.0 weights, `OAS-unpaired` | Commercial `ConvergeAB™` weights, CMC expression yield models, plant genomics models |
| **Preprints & Benchmarks** | May 2026 bioRxiv preprints (Cetuximab biobetter, ConvergeCELL), blockbuster whitepaper | Raw wet-lab validation datasets across dozens of commercial biopharma programs |
| **IP & Patents** | *Patent Extractor* workflow for US/EP/AU/WO FTO & CDR mining | Internal platform patent filings and client-owned therapeutic asset IP |
| **DFT / ELN** | Sequence/transcriptomic ML focus; integrates with partner wet-lab assays | Not a standalone ELN/LIMS SaaS vendor; proprietary biopharma assay pipelines |

## 3. Competitive Moat & What It Takes to Build It

### Core Defensibility
- **Translational + IP-Aware Stack:** Linking patient single-cell target ID (`ConvergeCELL`), zero-shot developable antibody generation (`ConvergeAB`), and automated patent FTO mining (`Patent Extractor`) solves practical pharma pipeline bottlenecks.
- **Manufacturing (CMC) Yield Focus:** Jointly optimizing protein expression titers alongside binding affinity differentiates from pure structure-scoring vendors.

### What It Takes to Build a Competing Stack
- **Harmonized Single-Cell + Antibody Data:** >20M-cell patient scRNA-seq atlas paired with streaming antibody corpora (`OAS`).
- **Multi-Objective Biologics Oracle:** Joint scoring of affinity, thermostability, aggregation, immunogenicity, and expression titer.
- **Patent PDF-to-CDR Pipeline:** High-precision OCR/VLM extraction of CDR sequences and assay tables from heterogeneous global patent PDFs.
- **Wet-Lab Assay Feedback Loop:** Rapid SPR/BLI binding, thermal shift (DSF), and mammalian expression validation to re-train generative models.

## 4. Fit with Our SDL-OS (`ai-for-sciences-gh`)

### What SDL-OS Already Covers
- **Benchling / LIMS Exports:** Benchling is native to biologics workflows, giving SDL-OS a direct ingestion/export bridge.
- **Multi-Tenant Postgres RLS:** Isolates sensitive biopharma target, sequence, and assay datasets per client.
- **40 Calculators (Partial Fit):** Architecture supports pluggable deterministic scoring, though current calculators target materials/electrolytes rather than biologics.

### Missing Platform Primitives

| Primitive | Priority | Gap Description |
| :--- | :--- | :--- |
| **Multimodal Bio Data Plane** | **P0** | AnnData/H5AD single-cell matrices, paired heavy/light FASTA/PDB, assay lineage |
| **Biologics & Developability Calculators** | **P0** | IMGT/Chothia CDR numbering, pI/charge-patch, aggregation, scRNA QC metrics |
| **Bio Foundation Model Inference** | **P1** | GPU serving adapters for pLMs, antibody diffusion, and single-cell models |
| **Patent-to-Evidence Graph** | **P1** | OCR/VLM PDF parser linking patented sequences/formulations to assay tables |
| **CMC Expression Tracking** | **P2** | Titer, purification yield, and manufacturability gate tracking in LIMS exports |

### Concrete SDL-OS Integration Path
- **Benchling Bridge:** Leverage SDL-OS's existing Benchling/LIMS export layer to synchronize antibody sequences, plasmids, and assay plates.
- **Bio Calculator Pack:** Add deterministic sequence/structure developability checks alongside the existing 40 materials calculators.
- **Shared Patent Engine:** Build one OCR/VLM patent-extraction microservice serving both biologics (CDRs/affinity) and chemistry formulations (wt%/properties).
- **Model Serving:** Wrap Apache-2.0 `virtual-cell-*` and open pLMs behind tenant-scoped inference endpoints with Postgres RLS audit logs.
- **Multi-Objective Gates:** Enforce developability and FTO clearance thresholds before wet-lab synthesis sign-off.

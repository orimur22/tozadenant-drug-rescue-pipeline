# Phase 4: Multi-Objective Validation & Translational Showcase — Tozadenant Rescue

## 1. Executive Summary

Starting from **Tozadenant** (`CHEMBL2105747`), a Phase 3 $A_{2A}$R antagonist for Parkinson's disease halted due to idiosyncratic agranulocytosis (`NCT03051607`, `NCT02453386`), we localized its computational liability to a single RDKit PAINS alert (`anil_di_alk_C(246)`) on the electron-rich *para*-methoxy-morpholino-aniline ring.

Using constrained surgical remodeling that preserves the **2-aminobenzothiazole-urea-4-hydroxy-4-methylpiperidine** $A_{2A}$R pharmacophore (`PDB: 5NM4`), we generated **10 bioisosteric/electronically tuned analogs**, of which **8 are 100% clean** across PAINS, Brenk, and NIH structural alert filters with `0` Lipinski Ro5 violations.

## 2. Multi-Objective Pareto Ranking (`PAINS-Clean` Series)

Evaluated via `pareto_frontier_optimizer.py` (Maximize `CNS_MPO`, Maximize `QED`, Minimize `SA_Score`), with 2D Morgan (`r=2, 2048-bit`) and 3D `O3A`-aligned Shape Tanimoto similarity to Parent Tozadenant:

| Rank | Candidate ID | Strategy | CNS MPO (/ 6.0) | QED | SA_Score | Morgan Sim | 3D Shape Sim | PAINS / Brenk / NIH |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **`TZ-03_Fluoro_Block`** | Fluoro deactivation (`-F` for `-OMe`) | **4.93** | **0.8189** | **2.74** | **0.767** | 0.562 | **Clean** |
| 2 | **`TZ-01_Pyridyl_Aza`** | Aza-benzothiazole core (`N` in ring) | 4.83 | 0.8017 | 2.83 | 0.730 | 0.582 | **Clean** |
| 2 | **`TZ-06_THP_C_linked`** | C-linked tetrahydropyran (no aniline `N`) | 4.10 | 0.8155 | 2.79 | 0.719 | **0.844** | **Clean** |
| 2 | **`TZ-10_THP_Pyridyl`** | Dual C-linked THP + aza-benzothiazole | 4.45 | 0.8134 | 3.04 | 0.632 | 0.749 | **Clean** |
| 2 | `TZ-08_N_Me_Pyrazole` | C-linked 1-methylpyrazol-4-yl | 4.54 | 0.7036 | 2.77 | 0.618 | 0.551 | **Clean** |
| 2 | `TZ-09_THP_Fluoro` | Dual C-linked THP + fluoro block | 4.05 | 0.8157 | 2.87 | 0.543 | 0.551 | **Clean** |
| 3 | `TZ-04_Cyano_EWG` | Cyano EWG (`-CN` for `-OMe`) | 4.62 | 0.8012 | 2.87 | 0.730 | 0.737 | **Clean** |
| 3 | `TZ-05_Sulfone_EWG` | Methylsulfonyl EWG (`-SO2Me`) | 4.09 | 0.7286 | 2.85 | 0.730 | 0.657 | **Clean** |

*(Note: `TZ-02_OCF3_Block` and `TZ-07_Morpholinone` were excluded because they still triggered `anil_di_alk_C(246)` in RDKit PAINS screening.)*

![Top Rescued Leads vs Parent Tozadenant](top_leads_comparison.png)

## 3. 3D $A_{2A}$R Orthosteric Pocket Alignment (`PDB: 5NM4`, `CrippenO3A` + `MMFF94s`)

All top leads were embedded as 25-conformer `ETKDGv3` ensembles, `MMFF94s`-minimized, and aligned to the crystal antagonist `ZM241385` (`ZMA`) inside `5NM4` ([run_3d_pocket_check.py](run_3d_pocket_check.py), [3d_pocket_interactions.csv](3d_pocket_interactions.csv)):

| Candidate ID | `ZMA` 3D Shape Sim | Min Protein Dist (Å) | `ASN358` / N253 H-Bond (Å) | `GLU178` / E169 H-Bond (Å) | `PHE177` / F168 $\pi$-Stack (Å) | Clash-Free |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Parent_Tozadenant` | `0.490` | `2.30` | `3.11` | `3.38` | `3.81` | **Yes** |
| **`TZ-03_Fluoro_Block`** | `0.437` | `2.12` | **`3.10`** | **`2.34`** | `4.40` | **Yes** |
| **`TZ-01_Pyridyl_Aza`** | **`0.517`** | `2.44` | **`3.23`** | `3.54` | **`3.81`** | **Yes** |
| **`TZ-10_THP_Pyridyl`** | `0.500` | `2.44` | **`3.11`** | `3.61` | **`3.76`** | **Yes** |
| `TZ-06_THP_C_linked` | `0.431` | `2.35` | `3.33` | `4.64` | `4.11` | **Yes** |

## 4. Synthesis Route & Commercial Building Blocks (`TZ-03_Fluoro_Block`)

See [tz03_synthesis_plan.md](tz03_synthesis_plan.md) for the full 2- to 3-step route using verified PubChem building blocks (`CID 26597106`, `CID 8083`, `CID 15649174`, `CID 68263`) and the attested ORD urea-coupling precedent (`US07368446B2`, **78.0% median yield**).

## 5. CellGemma Transcriptomic Validation (`google/cellgemma-e4b`)

Comparing `Parent_Tozadenant` vs Pareto-optimal **`TZ-03_Fluoro_Block`** (`tahoe` A549, `cell_idx=0`, `1.0 µM`):
- **Global Perturbation Concordance:** `314` up / `146` down DEGs for `TZ-03` (vs `318` up / `139` down for Parent), with **Pearson $r = 0.639$** ($n = 113$ shared DEGs; `58` shared up, `16` shared down).
- **Attenuation of Mitochondrial OXPHOS & Iron-Stress Repression:**
  - `MT-ND4`: `-0.4454` (Parent) $\rightarrow$ **Not a DEG** (`TZ-03`)
  - `FTH1`: `-0.2725` (Parent) $\rightarrow$ **Not a DEG** (`TZ-03`)
  - `MT-CO1`: `-0.4580` $\rightarrow$ `-0.3107`
  - `MT-ND5`: `-0.3706` $\rightarrow$ `-0.2269`
  - `MT-CO3`: `-0.4889` $\rightarrow$ `-0.3863`
  - `MT-ATP6`: `-0.4341` $\rightarrow$ `-0.3394`

## 6. Recommended Translational Wet-Lab Validation Plan

1. **Primary Pharmacology & Subtype Selectivity:** Radioligand binding ($K_i$) and cAMP functional antagonism ($IC_{50}$) on human $A_{2A}$R (`ADORA2A`) vs $A_1$R, $A_{2B}$R, and $A_3$R for **`TZ-03_Fluoro_Block`**, **`TZ-06_THP_C_linked`**, and **`TZ-10_THP_Pyridyl`**.
2. **Reactive Metabolite & Neutrophil Toxicity Gate (Direct Failure-Mode Assay):**
   - **GSH / Dansyl-GSH Trapping** in human liver microsomes ($\pm$ NADPH) and **recombinant human Myeloperoxidase (MPO) + $\text{H}_2\text{O}_2$** to confirm elimination of quinone-imine adducts relative to Parent Tozadenant.
   - **Human Bone Marrow / Neutrophil CFU-GM Cytotoxicity** assay.
3. **CNS Exposure & Safety:** MDCK-MDR1 $P_{\text{app}}$ / efflux ratio, unbound brain-to-plasma partition ($K_{p,uu,\text{brain}}$), and hERG / Eurofins SafetyScreen44 panel.

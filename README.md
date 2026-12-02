# Drug Rescue & Lead Remodeling Lab (Neurodegeneration)

> **[Launch Live Interactive Compound Explorer](https://orimur22.github.io/tozadenant-drug-rescue-pipeline/04_validation_and_showcase/tozadenant_rescue_explorer.html)** | **[Launch Live 3D A2AR Pocket Viewer](https://orimur22.github.io/tozadenant-drug-rescue-pipeline/04_validation_and_showcase/tozadenant_3d_viewer.html)** — Inspect, filter, and explore all PAINS-clean Tozadenant rescue candidates in 2D and 3D directly in your browser.

An open, reproducible computational drug-discovery pipeline focused on **rescuing stalled or failed late-stage clinical candidates** ("drug rescue" and "surgical lead remodeling").

Rather than *de novo* target discovery, this project starts from **clinically validated targets** where potent small molecules failed in Phase II/III due to **fixable liabilities**—such as reactive-metabolite structural alerts or poor CNS exposure—and applies constrained medicinal chemistry, 3D target binding analysis, and transcriptomic perturbation profiling (**CellGemma**) to propose safer, synthesizable analogs.

---

## Flagship Case Study: Rescuing Tozadenant (`CHEMBL2105747`)

- **Indication & Target:** Idiopathic Parkinson's disease — selective adenosine $A_{2A}$ receptor ($A_{2A}$R / `ADORA2A`) antagonist (`Ki = 0.3–11.0 nM`, $>60\text{–}140\times$ selective over $A_1$R, $A_{2B}$R, $A_3$R).
- **Clinical Bottleneck:** Demonstrated Phase 2b efficacy and strong CNS properties (`CNS MPO = 4.91 / 6.0`, `QED = 0.8146`, `SA_Score = 2.66`), but halted in Phase 3 (`NCT03051607`, `NCT02453386`) due to idiosyncratic agranulocytosis.
- **Root-Cause Diagnosis:** RDKit PAINS screening isolates **`anil_di_alk_C(246)`** to the electron-rich *para*-methoxy-morpholino-aniline motif on the benzothiazole core—a classic bioactivation liability capable of forming reactive quinone-imine metabolites in myeloperoxidase-rich neutrophils.
- **Surgical Rescue Hypothesis:** Preserve the **2-aminobenzothiazole-urea-4-hydroxy-4-methylpiperidine** orthosteric pharmacophore (`PDB: 5NM4`, `Asn253` / `Glu169` / `Phe168`) while electronically deactivating or replacing the *p*-alkoxyaniline ring.

### Top Rescued Leads (PAINS / Brenk / NIH Clean, `0` Ro5 Violations)

| Rank | Candidate ID | Rescue Strategy | CNS MPO (/ 6.0) | QED | SA_Score | Morgan Sim | 3D Shape Sim |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **1** | **`TZ-03_Fluoro_Block`** | `-F` deactivation replacing `-OMe` | **4.93** | **0.8189** | **2.74** | **0.767** | 0.562 |
| 2 | **`TZ-01_Pyridyl_Aza`** | Aza-benzothiazole core (`N` in ring) | 4.83 | 0.8017 | 2.83 | 0.730 | 0.582 |
| 2 | **`TZ-06_THP_C_linked`** | C-linked tetrahydropyran (removes aniline `N`) | 4.10 | 0.8155 | 2.79 | 0.719 | **0.844** |
| 2 | **`TZ-10_THP_Pyridyl`** | Dual C-linked THP + aza-benzothiazole | 4.45 | 0.8134 | 3.04 | 0.632 | 0.749 |

![Top Rescued Leads vs Parent Tozadenant](04_validation_and_showcase/top_leads_comparison.png)

### 3D Pocket Fit (`PDB: 5NM4`) & Synthesis Feasibility
- **3D Orthosteric Alignment (`CrippenO3A` + `MMFF94s`):** `TZ-03_Fluoro_Block`, `TZ-01_Pyridyl_Aza`, and `TZ-10_THP_Pyridyl` all fit steric-clash-free inside `5NM4` (`Min_Dist >= 2.12 Å`) while preserving `Asn253` (`3.10–3.23 Å`) and `Glu169` (`2.34–3.61 Å`) polar contacts ([3d_pocket_interactions.csv](04_validation_and_showcase/3d_pocket_interactions.csv)).
- **2–3 Step Synthesis & Precedent:** Verified commercial PubChem building blocks (`CID 26597106`, `CID 8083`, `CID 15649174`, `CID 68263`) + attested ORD urea coupling (`US07368446B2`, **78.0% median yield**) ([tz03_synthesis_plan.md](04_validation_and_showcase/tz03_synthesis_plan.md)).

### Transcriptomic Validation (`CellGemma`, `google/cellgemma-e4b`)
- Comparing **`TZ-03_Fluoro_Block`** vs **Parent Tozadenant** (`tahoe` A549, `1.0 µM`):
  - **Core Response Preserved:** Pearson $r = 0.639$ across $n = 113$ shared DEGs (`314` up / `146` down vs `318` up / `139` down).
  - **Stress Attenuation:** Resolves `MT-ND4` (`-0.4454` $\rightarrow$ not DEG) and `FTH1` (`-0.2725` $\rightarrow$ not DEG) downregulation and attenuates mitochondrial OXPHOS repression (`MT-CO1`, `MT-ND5`, `MT-CO3`, `MT-ATP6`).

---

## Repository Structure

- `01_landscape_and_mining/` — Specialist bottleneck review and systematic triage of terminated neurodegeneration trials ([neurodegeneration_rescue_brief.md](01_landscape_and_mining/neurodegeneration_rescue_brief.md)).
- `02_failure_diagnosis/` — Quantitative post-mortem of Tozadenant: ChEMBL bioactivity, RDKit ADMET/alerts, `PDB: 5NM4` receptor prep, and CellGemma baseline ([tozadenant_failure_diagnosis.md](02_failure_diagnosis/tozadenant_failure_diagnosis.md)).
- `03_surgical_remodeling/` — Constrained bioisostere & electronic-tuning library ([candidates.csv](03_surgical_remodeling/candidates.csv), [candidates_grid.png](03_surgical_remodeling/candidates_grid.png)).
- `04_validation_and_showcase/` — Multi-objective Pareto ranking, 3D `O3A` shape similarity, CellGemma validation, interactive HTML compound explorer ([tozadenant_rescue_explorer.html](04_validation_and_showcase/tozadenant_rescue_explorer.html)), and translational wet-lab plan ([tozadenant_rescue_report.md](04_validation_and_showcase/tozadenant_rescue_report.md)).

---

## Conclusion

Our 4-layer computational pipeline concludes that **Tozadenant (`CHEMBL2105747`) is a viable candidate for surgical bioisosteric rescue**, prioritizing **`TZ-03_Fluoro_Block`** (`Fc1ccc(N2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12`) as the **Pareto-optimal lead** (with **`TZ-01_Pyridyl_Aza`** and **`TZ-10_THP_Pyridyl`** as structurally distinct backups):

1. **Liability Removed:** Replaces the PAINS-flagged *p*-methoxy-aniline (`anil_di_alk_C(246)`) with a `-F` block, clearing all PAINS/Brenk/NIH alerts (`0` Ro5 violations) while improving `CNS MPO` (`4.91` $\rightarrow$ `4.93`) and `QED` (`0.8146` $\rightarrow$ `0.8189`).
2. **3D Pocket Fit Preserved:** Aligns steric-clash-free inside `PDB: 5NM4` (`Min_Dist >= 2.12 Å`) while retaining polar contacts with `Asn253` (`3.10 Å`) and `Glu169` (`2.34 Å`).
3. **Transcriptomic & Synthetic Feasibility:** Retains the shared CellGemma transcriptional signature (`r = 0.639`, `n = 113` DEGs) while attenuating mitochondrial OXPHOS/`FTH1` repression, and maps to a 2–3 step synthesis from verified PubChem building blocks with a 78% yield ORD precedent (`US07368446B2`).

*(All findings remain in silico hypotheses awaiting experimental $A_{2A}$R binding and HLM/MPO reactive-metabolite trapping validation.)*

---

## Next Steps for Collaboration / Experimental Validation

This project is an open-source computational discovery portfolio built on a single workstation using open scientific databases (`ChEMBL`, `ClinicalTrials.gov`, `RCSB PDB`, `Open Reaction Database`) and open-source models/toolkits (`RDKit`, `OpenMM`, `Open Babel`, `CellGemma`). All results are *in silico* predictions awaiting experimental $A_{2A}$R binding and HLM/MPO reactive-metabolite trapping validation.

We welcome collaborations with medicinal chemistry, neurodegeneration, or computational drug discovery groups interested in synthesizing and testing `TZ-03_Fluoro_Block` and `TZ-06_THP_C_linked`.

---

## Author & Contact

- **Oriol Mursola** — Independent Computational Drug Discovery & AI Researcher
- **GitHub:** [@orimur22](https://github.com/orimur22)
- **LinkedIn:** [linkedin.com/in/oriolmursola](https://www.linkedin.com/in/oriolmursola/)
- **Email:** `orimursola@gmail.com`

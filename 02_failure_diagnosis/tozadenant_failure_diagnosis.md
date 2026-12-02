# Phase 2: Quantitative Failure Diagnosis — Tozadenant (`CHEMBL2105747`)

## 1. Clinical & Bioactivity Profile (`ChEMBL`)

- **Asset:** Tozadenant (`SYN-115`, `RO-4494351`, `CHEMBL2105747`, InChIKey `XNBRWUQWSKXMPW-UHFFFAOYSA-N`)
- **Canonical SMILES:** `COc1ccc(N2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12`
- **Primary Target Potency (`ADORA2A`, `CHEMBL251`, *Homo sapiens*):** $K_i = 0.3\text{–}11.0\,\text{nM}$ ($p\text{ChEMBL} = 7.96\text{–}9.52$)
- **Subtype Selectivity (*Homo sapiens*):**
  - $A_1$R (`CHEMBL226`): $K_i = 1350\text{–}1700\,\text{nM}$ ($>120\times$ selective)
  - $A_{2B}$R (`CHEMBL255`): $K_i = 700\text{–}5000\,\text{nM}$ ($>60\times$ selective)
  - $A_3$R (`CHEMBL256`): $K_i = 1570\text{–}5000\,\text{nM}$ ($>140\times$ selective)
- **Preclinical PK (`ChEMBL`):** Rat $T_{1/2} = 4.0\,\text{hr}$, $CL = 11.0\,\text{mL/min/kg}$, $V_d = 1.4\,\text{L/kg}$; Dog $T_{1/2} = 2.2\,\text{hr}$, $CL = 8.0\,\text{mL/min/kg}$, $V_d = 1.2\,\text{L/kg}$.
- **Clinical Failure Mode:** Halted in Phase 3 (`NCT03051607`, `NCT02453386`) due to idiosyncratic agranulocytosis (*"New Safety Information"*).

## 2. Physicochemical & Structural Alert Post-Mortem (`RDKit`)

| Property | Tozadenant Value | CNS Target Window | Assessment |
| :--- | :---: | :---: | :--- |
| **Molecular Weight (MW)** | `406.51` Da | $\le 450$ Da | Optimal |
| **cLogP / $\log D_{7.4}$** | `2.52` / `2.52` | $1.5\text{–}3.5$ | Optimal (neutral at pH 7.4) |
| **TPSA** | `87.2` Å² | $40\text{–}90$ Å² | Optimal |
| **HBD / HBA** | `2` / `7` | $\text{HBD} \le 3$ | Optimal |
| **Rotatable Bonds** | `3` | $\le 8$ | Optimal |
| **Fsp³** | `0.579` | $\ge 0.4$ | Strong 3D character |
| **Pfizer CNS MPO** | **`4.91 / 6.0`** | $\ge 4.0$ | High CNS probability |
| **QED** | `0.8146` | $\ge 0.67$ | High drug-likeness |
| **SA_Score** | `2.66` | $\le 4.0$ | Easy synthesis |
| **Lipinski / Veber** | `0` violations / PASS | PASS | Clean |
| **PAINS Alert** | **`anil_di_alk_C(246)`** | CLEAN | **CRITICAL LIABILITY** |
| **Brenk / NIH Alerts** | CLEAN / CLEAN | CLEAN | Clean |

![Tozadenant 2D Structure with PAINS Liability Highlighted](tozadenant_2d.png)

### Mechanistic Diagnosis of the PAINS Liability
The `anil_di_alk_C(246)` alert maps directly to the **electron-rich *para*-methoxy-morpholino-aniline** motif (`COc1ccc(N2CCOCC2)cc1`) fused to the benzothiazole core. In neutrophil myeloperoxidase (MPO) and hepatic CYP450 systems, *p*-alkoxyanilines undergo facile *O*-demethylation and two-electron oxidation to electrophilic **quinone-imine / iminium reactive metabolites**, a canonical driver of idiosyncratic agranulocytosis.

## 3. 3D Target Interaction Blueprint (`PDB: 5NM4`, 1.70 Å)

- **Template:** Human $A_{2A}$R bound to antagonist ZM241385 (`ZMA`), centroid `(0.29, 98.65, 53.41)` Å.
- **Essential Orthosteric Pharmacophore (Must Preserve):**
  - **Asn253 (6.55) / `ASN 358` & Glu169 (ECL2) / `GLU 178`:** Bidentate hydrogen-bond anchor engaging the **2-aminobenzothiazole urea** (`-c2sc(NC(=O)N...)nc12`).
  - **Phe168 (ECL2) / `PHE 177`:** $\pi$-stacking with the planar benzothiazole core.
  - **Deep Hydrophobic Subpocket (`TRP 351` / W246, `LEU 354` / L249, `HIS 355` / H250, `MET 186` / M177, `ILE 379` / I274):** Accommodates the C4/C7 aryl-morpholine-methoxy vector, while the 4-hydroxy-4-methylpiperidine urea tail projects toward the extracellular vestibule.
- **Note on Docking Binary:** Local `vina`/`smina` executables are not installed on this workstation; 3D pharmacophore preservation in Phase 3–4 will be evaluated via RDKit 3D conformer alignment (`O3A` / shape-pharmacophore overlap against `ZMA` in `5NM4`) alongside 2D Morgan/pharmacophore Tanimoto similarity.

## 4. Baseline Transcriptomic Perturbation Signature (`CellGemma`)

Run via `google/cellgemma-e4b` (`hf-space` backend, `tahoe` A549 `cell_idx=0`, `1.0 µM`):
- **DEGs Predicted:** `318` upregulated, `139` downregulated.
- **Top Upregulated (`residual` / `predicted_lfc`):** `SAMD4A` (`+0.3055` / `+0.3211`), `AHNAK` (`+0.2968` / `+0.2906`), `AHNAK2` (`+0.2856` / `+0.3004`), `MYH9` (`+0.2849` / `+0.4269`), `PLEC` (`+0.2842` / `+0.3612`), `PFKFB3` (`+0.2825` / `+0.3055`).
- **Top Downregulated (`residual` / `predicted_lfc`):** Mitochondrial OXPHOS subunits `MT-ND4` (`-0.3837` / `-0.4454`), `MT-CO1` (`-0.3361` / `-0.4580`), `MT-ND5` (`-0.3173` / `-0.3706`), `MT-CO3` (`-0.2863` / `-0.4889`), `MT-ATP6` (`-0.2842` / `-0.4341`), alongside `WSB1` (`-0.3348`), `IGFBP4` (`-0.2923`), `BTG1` (`-0.2875`), and `FTH1` (`-0.2825`).

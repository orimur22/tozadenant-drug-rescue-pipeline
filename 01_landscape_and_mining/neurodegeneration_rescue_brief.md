# Neurodegeneration Drug Rescue: Specialist Landscape & Asset Triage

## 1. Specialist Consensus on Neurodegeneration Bottlenecks

Literature synthesis from PubMed reviews highlights three primary translational bottlenecks where small-molecule **drug rescue** offers high leverage over *de novo* discovery:

1. **Blood–Brain Barrier (BBB) & Upstream Exposure Barriers** ([PMID 42815656](https://pubmed.ncbi.nlm.nih.gov/42815656/), [PMID 43104165](https://pubmed.ncbi.nlm.nih.gov/43104165/), [PMID 42721706](https://pubmed.ncbi.nlm.nih.gov/42721706/)):
   Potent peripheral inhibitors often fail to reach therapeutic free-drug concentrations in the CNS without systemic toxicity.
2. **Peripheral Dose-Limiting Toxicity on Validated CNS Mechanisms** ([PMID 37439009](https://pubmed.ncbi.nlm.nih.gov/37439009/), [PMID 40343270](https://pubmed.ncbi.nlm.nih.gov/40343270/), [PMID 38609352](https://pubmed.ncbi.nlm.nih.gov/38609352/)):
   Emerging modalities such as oral RNA splicing modulators (e.g., branaplam) can engage CNS disease biology (`mHTT` lowering and `PMS1`/somatic expansion modulation) yet fail clinically due to peripheral neuropathy.
3. **Idiosyncratic / Reactive-Metabolite Toxicity in Otherwise Optimized CNS Leads**:
   Compounds with validated human efficacy and favorable CNS physicochemical properties can still fail in Phase 3 due to specific metabolically labile or reactive substructures.

## 2. ClinicalTrials.gov + ChEMBL + RDKit Triage Summary

Screening terminated Phase 2/3 neurodegeneration trials (`ClinicalTrials.gov`) alongside `ChEMBL` structures and `RDKit` descriptors/alerts yielded three distinct rescue archetypes:

| Candidate | ChEMBL ID | Disease & Target | ClinicalTrials.gov Stop Reason | MW | cLogP | TPSA (Å²) | CNS MPO (/ 6.0) | Structural Alerts |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Tozadenant** | `CHEMBL2105747` | Parkinson's ($A_{2A}$R) | Phase 3 terminated (`NCT03051607`, `NCT02453386`): *"New Safety Information"* | 406.51 | 2.52 | 87.2 | **4.91** | **PAINS: `anil_di_alk_C(246)`** |
| **Branaplam** | `CHEMBL4290141` | Huntington's (HTT splicing) | Phase 2b terminated (`NCT05111249`): *"peripheral neuropathy"* | 393.49 | 3.93 | 96.0 | **3.52** | Clean (`HBD = 3`) |
| **Nilotinib** | `CHEMBL255863` | Parkinson's (c-Abl) | Repurposed; poor CSF/plasma & cardiac/QTc risk | 529.53 | 6.36 | 97.6 | **2.25** | Clean (2 Ro5 violations) |

## 3. Selected Flagship Case Study: Tozadenant

**Tozadenant** was selected as the primary rescue case study because:
- It reached **Phase 3** clinical development with human proof-of-concept for $A_{2A}$R antagonism in Parkinson's disease.
- Its CNS drug-likeness is already strong (`CNS MPO = 4.91 / 6.0`, `QED = 0.8146`, `SA_Score = 2.66`, `0` Lipinski Ro5 violations).
- Its primary computational liability is sharply localized to a single RDKit PAINS alert (`anil_di_alk_C(246)`), enabling a clear, testable **surgical bioisostere / electronic-deactivation remodeling** hypothesis.

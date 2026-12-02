"""Align top Tozadenant rescue leads to crystal ZMA in PDB 5NM4 and check orthosteric contacts."""

import csv
import math
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolAlign, rdShapeHelpers

ROOT = Path(__file__).resolve().parent.parent
PDB_PATH = ROOT / "02_failure_diagnosis" / "structures" / "pdb_00005nm4.pdb"
OUT_CSV = ROOT / "04_validation_and_showcase" / "3d_pocket_interactions.csv"
OUT_SDF = ROOT / "04_validation_and_showcase" / "5nm4_aligned_leads.sdf"

LEADS = [
    ("Parent_Tozadenant", "COc1ccc(N2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12"),
    ("TZ-03_Fluoro_Block", "Fc1ccc(N2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12"),
    ("TZ-01_Pyridyl_Aza", "COc1cnc(N2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12"),
    ("TZ-06_THP_C_linked", "COc1ccc(C2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12"),
    ("TZ-10_THP_Pyridyl", "COc1cnc(C2CCOCC2)c2sc(NC(=O)N3CCC(C)(O)CC3)nc12"),
]


def load_zma_and_pocket(pdb_path: Path):
    zma_lines = []
    prot_atoms = []
    key_atoms = {"ASN358": [], "GLU178": [], "PHE177": []}
    for line in pdb_path.read_text().splitlines():
        if line.startswith("HETATM") and line[17:20].strip() == "ZMA":
            zma_lines.append(line)
        elif line.startswith("ATOM") and line[21] == "A":
            resnum = int(line[22:26])
            resname = line[17:20].strip()
            atomname = line[12:16].strip()
            xyz = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
            if not atomname.startswith("H"):
                prot_atoms.append(xyz)
            if resnum == 358 and atomname in ("ND2", "OD1"):
                key_atoms["ASN358"].append(xyz)
            elif resnum == 178 and atomname in ("OE1", "OE2"):
                key_atoms["GLU178"].append(xyz)
            elif resnum == 177 and atomname in ("CG", "CD1", "CD2", "CE1", "CE2", "CZ"):
                key_atoms["PHE177"].append(xyz)
    zma_block = "\n".join(zma_lines) + "\nEND\n"
    zma_mol = Chem.MolFromPDBBlock(zma_block, removeHs=True)
    return zma_mol, prot_atoms, key_atoms


def min_dist(pts_a, pts_b):
    best = 999.0
    for ax, ay, az in pts_a:
        for bx, by, bz in pts_b:
            d2 = (ax - bx) ** 2 + (ay - by) ** 2 + (az - bz) ** 2
            if d2 < best * best:
                best = math.sqrt(d2)
    return best


def main():
    zma_mol, prot_atoms, key_atoms = load_zma_and_pocket(PDB_PATH)
    import io
    sio = io.StringIO()
    writer = Chem.SDWriter(sio)
    rows = []

    for name, smi in LEADS:
        mol = Chem.AddHs(Chem.MolFromSmiles(smi))
        cids = AllChem.EmbedMultipleConfs(mol, numConfs=25, randomSeed=42)
        AllChem.MMFFOptimizeMoleculeConfs(mol, maxIters=300)

        best_score = -1e9
        best_cid = 0
        best_metrics = None

        for cid in cids:
            o3a = rdMolAlign.GetCrippenO3A(mol, zma_mol, prbCid=cid, refCid=0)
            o3a.Align()
            shape_sim = 1.0 - rdShapeHelpers.ShapeTanimotoDist(mol, zma_mol, confId1=cid, confId2=0)

            conf = mol.GetConformer(cid)
            heavy_xyz = []
            polar_xyz = []
            arom_xyz = []
            for idx, atom in enumerate(mol.GetAtoms()):
                if atom.GetAtomicNum() == 1:
                    continue
                pos = conf.GetAtomPosition(idx)
                xyz = (pos.x, pos.y, pos.z)
                heavy_xyz.append(xyz)
                if atom.GetAtomicNum() in (7, 8):
                    polar_xyz.append(xyz)
                if atom.GetIsAromatic():
                    arom_xyz.append(xyz)

            d_clash = min_dist(heavy_xyz, prot_atoms)
            d_asn = min_dist(polar_xyz, key_atoms["ASN358"])
            d_glu = min_dist(polar_xyz, key_atoms["GLU178"])
            d_phe = min_dist(arom_xyz, key_atoms["PHE177"])

            # Composite pocket-fit score: reward shape overlap and H-bond proximity, penalize clashes < 2.2 A
            clash_pen = max(0.0, 2.2 - d_clash) * 5.0
            score = shape_sim - 0.1 * max(0.0, d_asn - 3.5) - 0.1 * max(0.0, d_glu - 3.5) - clash_pen
            if score > best_score:
                best_score = score
                best_cid = cid
                best_metrics = (shape_sim, d_clash, d_asn, d_glu, d_phe)

        mol_no_h = Chem.RemoveHs(mol)
        mol_no_h.SetProp("_Name", name)
        mol_no_h.SetProp("ZMA_Shape_Sim", f"{best_metrics[0]:.3f}")
        mol_no_h.SetProp("Dist_ASN358_A", f"{best_metrics[2]:.2f}")
        mol_no_h.SetProp("Dist_GLU178_A", f"{best_metrics[3]:.2f}")
        writer.write(mol_no_h, confId=best_cid)

        rows.append({
            "ID": name,
            "ZMA_3D_Shape_Sim": round(best_metrics[0], 3),
            "Min_Protein_Dist_A": round(best_metrics[1], 2),
            "HBond_Dist_ASN358_N253_A": round(best_metrics[2], 2),
            "HBond_Dist_GLU178_E169_A": round(best_metrics[3], 2),
            "PiStack_Dist_PHE177_F168_A": round(best_metrics[4], 2),
            "Steric_Clash_Free": best_metrics[1] >= 2.0,
        })

    writer.close()
    OUT_SDF.write_text(sio.getvalue(), encoding="utf-8")
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("Saved 3D pocket interaction results to:", OUT_CSV)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()

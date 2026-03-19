from dotenv import load_dotenv
import os
import json

load_dotenv()
api_key = os.getenv("MP_API_KEY")

from mp_api.client import MPRester

with MPRester(api_key) as mpr:
    # Search NaCl in thermo sub-API
    docs = mpr.materials.thermo.search(
        chemsys="Na-Cl",
        fields=[
            "material_id",
            "formula_pretty",
            "energy_above_hull",
            "formation_energy_per_atom",
            "energy_per_atom",
            "equilibrium_reaction_energy_per_atom",
            "is_stable",
            "decomposition_enthalpy",
            "entries",
        ]
    )

print(f"Found {len(docs)} entries for Na-Cl system\n")

for doc in docs:
    print(f"{'='*50}")
    print(f"Material ID       : {doc.material_id}")
    print(f"Formula           : {doc.formula_pretty}")
    print(f"Stable            : {doc.is_stable}")
    print(f"E above hull      : {doc.energy_above_hull:.4f} eV/atom")
    print(f"Formation energy  : {doc.formation_energy_per_atom:.4f} eV/atom")
    print(f"Energy per atom   : {doc.energy_per_atom:.4f} eV/atom")
    if doc.equilibrium_reaction_energy_per_atom is not None:
        print(f"Eq. rxn energy    : {doc.equilibrium_reaction_energy_per_atom:.4f} eV/atom")
    if doc.decomposition_enthalpy is not None:
        print(f"Decomp. enthalpy  : {doc.decomposition_enthalpy:.4f} eV/atom")

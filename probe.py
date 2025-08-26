#!/usr/bin/env python3
"""
Fixed probe script that uses the installed thermo version
"""
import sys
import os

# Remove current directory from Python path to avoid importing local development version
current_dir = os.getcwd()
paths_to_remove = ['.', '', current_dir]
for path in paths_to_remove:
    if path in sys.path:
        sys.path.remove(path)

# Now import from the properly installed version
from thermo.chemical_package import ChemicalConstantsPackage

def test_chemical(chemical_id):
    try:
        constants, properties = ChemicalConstantsPackage.from_IDs([chemical_id])
        print(f"✅ '{chemical_id}' -> CAS: {constants.CASs[0]}, MW: {constants.MWs[0]:.2f} g/mol")
        return True
    except Exception as e:
        print(f"❌ '{chemical_id}' -> Not found or error: {str(e)[:80]}...")
        return False

# Test various identifiers
test_chemicals = [
    'methane', 'water', 'CH4', '74-82-8',  # Different ways to specify methane
    'ethanol', 'CCO', '64-17-5',           # Different ways to specify ethanol
    'benzene', 'toluene', 'acetone',       # Common organics
    'nitrogen', 'oxygen', 'carbon dioxide', # Common gases
    'ammonia', 'propane', 'butane'         # Additional test cases
]

print("Testing chemical identification with installed thermo version:")
print("=" * 60)

successful = 0
for chem in test_chemicals:
    if test_chemical(chem):
        successful += 1

print("=" * 60)
print(f"Successfully found {successful}/{len(test_chemicals)} chemicals")

# Show some properties for a successful case
if successful > 0:
    print("\nExample properties for methane:")
    constants, properties = ChemicalConstantsPackage.from_IDs(['methane'])
    print(f"  Molecular weight: {constants.MWs[0]:.3f} g/mol")
    print(f"  Critical temperature: {constants.Tcs[0]:.2f} K")
    print(f"  Critical pressure: {constants.Pcs[0]/1000:.0f} kPa")
    print(f"  Acentric factor: {constants.omegas[0]:.4f}")
    print(f"  Normal boiling point: {constants.Tbs[0]:.2f} K")

from Bio.PDB import PDBParser #odczytanie struktury z pliku PDB
from Bio.PDB.Polypeptide import is_aa 
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path 
WYKRESY = Path.cwd() / "wykresy" 
WYKRESY.mkdir(exist_ok=True) 
# 1. Wczytanie struktury białka
parser = PDBParser()
structure = parser.get_structure("protein", "4YWO.pdb")

# 2. Pobranie atomów wegla alfa
atoms = []
for residue in structure[0].get_residues():
    if is_aa(residue) and "CA" in residue:
        atoms.append(residue["CA"])

n = len(atoms)

# 3. Utworzenie macierzy
distance_matrix = np.zeros((n, n))

#obliczenie za pomoca zagniezdzonych petli for odleglosci miedzy atomami C-alfa
for i in range(n):
    for j in range(n):
        distance_matrix[i, j] = atoms[i] - atoms[j] #przeciazenie operatora minus -  

prog_odleglosci = 8.0 
contact_map = np.zeros((n, n), dtype=int)

for i in range(n):
    for j in range(n):
        if distance_matrix[i, j] <= prog_odleglosci:
            contact_map[i, j] = 1

# wykresy za pomoca Matplotlib
plt.imshow(contact_map, cmap="binary")
plt.title("Mapa kontaktów białka")
plt.savefig(WYKRESY/"contact_map.png", dpi=300)
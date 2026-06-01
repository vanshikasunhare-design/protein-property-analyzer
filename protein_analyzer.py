# Protein Property Analyzer
# Developed using Python and Biopython

# Importing necessary libraries
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import csv

# Create CSV file and write header
csv_file = open("report.csv", "w", newline="")
csv_writer = csv.writer(csv_file)
csv_writer.writerow([
    "Protein_Length",
    "Molecular_Weight",
    "Aromaticity",
    "Isoelectric_Point",
    "Instability_Index"
])

# Create output report file
output = open("report.txt", "w")

print("=" * 25)
print("PROTEIN PROPERTY ANALYZER")
print("=" * 25)

protein_sequence = input("Enter the protein sequence: ").upper()
print("Protein Sequence:", protein_sequence)
output.write("Protein Sequence: " + protein_sequence + "\n")

# Protein Length Calculation
protein_length = len(protein_sequence)
print("Protein Length:", protein_length)
output.write("Protein Length: " + str(protein_length) + "\n")

protein = ProteinAnalysis(protein_sequence)
# Molecular Weight Calculation
molecular_weight = protein.molecular_weight()
print("Molecular Weight:", molecular_weight)
output.write("Molecular Weight: " + str(molecular_weight) + "\n")

# Aromaticity Calculation
aromaticity = protein.aromaticity()
print("Aromaticity:", aromaticity)
output.write("Aromaticity: " + str(aromaticity) + "\n")

# Isoelectric Point Calculation
isoelectric_point = protein.isoelectric_point()
print("Isoelectric Point (pI):", isoelectric_point)
output.write("Isoelectric Point (pI): " + str(isoelectric_point) + "\n")

# Instability Index Calculation
# Less than 40 indicates a stable protein, while greater than 40 indicates an unstable protein.
instability_index = protein.instability_index()
print("Instability Index:", instability_index)
output.write("Instability Index: " + str(instability_index) + "\n")

# Amino Acid Composition Calculation
amino_acids = protein.count_amino_acids()
print("\nAmino Acid Composition:")
output.write("\nAmino Acid Composition:\n")
for aa, count in amino_acids.items():
    print(aa, ":", count)
    output.write(f"{aa}: {count}\n")

# Write results to CSV file
csv_writer.writerow([
    protein_length,
    molecular_weight,
    aromaticity,
    isoelectric_point,
    instability_index
])

# close the output file
output.close()
csv_file.close()

print("\nAnalysis Complete!")
print("Report Generated Successfully!")
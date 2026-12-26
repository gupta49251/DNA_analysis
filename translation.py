# Translate DNA to protein (* means stop)
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

bases = "TCAG"
amino_acids = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
codon_table = {}
number = 0
for first in bases:
    for second in bases:
        for third in bases:
            codon_table[first + second + third] = amino_acids[number]
            number = number + 1

protein = ""
for i in range(0, len(dna) - 2, 3):
    protein = protein + codon_table[dna[i:i + 3]]
print("Protein:", protein)

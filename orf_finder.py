# Find open reading frames (ATG to a stop codon) on the given strand
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

stops = ["TAA", "TAG", "TGA"]
found = 0
for frame in range(3):
    start = -1
    for i in range(frame, len(dna) - 2, 3):
        codon = dna[i:i + 3]
        if codon == "ATG" and start == -1:
            start = i
        elif codon in stops and start != -1:
            print("Frame", frame + 1, "| start", start + 1, "| end", i + 3, "|", dna[start:i + 3])
            found = found + 1
            start = -1
print("ORFs found:", found)

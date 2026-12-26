# Find a short pattern (motif) in the sequence
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

motif = input("Enter the motif to find: ").upper().strip()
positions = []
for i in range(len(dna) - len(motif) + 1):
    if motif != "" and dna[i:i + len(motif)] == motif:
        positions.append(i + 1)
print("Times found:", len(positions))
print("Positions:", positions)

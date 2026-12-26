# Count each base
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

print("Length:", len(dna))
for base in "ATGC":
    print(base, ":", dna.count(base))

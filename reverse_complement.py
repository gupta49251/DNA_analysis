# Reverse complement
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

pairs = {"A": "T", "T": "A", "G": "C", "C": "G"}
result = ""
for base in dna:
    result = pairs[base] + result
print("Reverse complement:", result)

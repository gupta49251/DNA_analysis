# GC and AT content
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

for base in dna:
    if base not in "ATGC":
        print("Invalid sequence. Please use only A, T, G and C.")
        raise SystemExit

if dna == "":
    print("Please enter a sequence.")
    raise SystemExit

gc = (dna.count("G") + dna.count("C")) / len(dna) * 100
print("GC content:", round(gc, 2), "%")
print("AT content:", round(100 - gc, 2), "%")

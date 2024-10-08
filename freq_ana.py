import cs50
from sys import argv


with open(argv[1]) as file:
    ciphertext = file.read()

frequencies = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0,
    "E": 0,
    "F": 0,
    "G": 0,
    "H": 0,
    "I": 0,
    "J": 0,
    "K": 0,
    "L": 0,
    "M": 0,
    "N": 0,
    "O": 0,
    "P": 0,
    "Q": 0,
    "R": 0,
    "S": 0,
    "T": 0,
    "U": 0,
    "V": 0,
    "W": 0,
    "X": 0,
    "Y": 0,
    "Z": 0,
}

n = 0

for c in ciphertext:
    if c.isalpha() == True:
        c = c.upper()
        frequencies[c] += 1
        n +=1

for x in frequencies:
    frequencies[x] = 100*frequencies[x]/n

for x in frequencies:
    print(f"{x}   | {round(frequencies[x],3)}%")
    
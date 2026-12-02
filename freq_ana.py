"""
Runs a letter frequency analysis on a text
and pretty prints percentages. Useful to find the E.
"""
from sys import argv
ALPHABET = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


with open(argv[1]) as file:
    ciphertext = file.read()

frequencies = {x:0 for x in ALPHABET}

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
    
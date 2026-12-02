"""
Manual solver for Caesar ciphers: given a key as CSV, decodes a text.
Argv: 1) the text, 2) the key.
"""

import csv
from sys import argv, exit



key = {}

def load_key():
    key = {}
    try:
        key_file = argv[2]
    except:
        exit(1)
    with open(key_file) as key_csv:
        reader = csv.reader(key_csv)
        for row in reader:
            key[row[0]] = row[1]
    return key

def load_text():
    with open(argv[1]) as file:
        ciphertext = file.read()
    return ciphertext

def main():

    key = load_key()
    text = load_text()
    decrypted = list(key.keys())
    decipher = ''
    print(len(decrypted))

    for c in text:
        if c in decrypted:
            decipher = decipher + key[c]
        elif c:
            decipher = decipher + c

    print(decipher)

main()
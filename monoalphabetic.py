import cs50
import csv
from sys import argv, exit

key = {}

def load_key():
    key = {}
    try:
        key_file = argv[2]
    except:
        sys.exit(1)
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
    decrypted = key.keys()
    print(decrypted)

    for c in text:
        if c in decrypted:
            c = key[c]

    print(text)

main()
import csv
from sys import argv
import re

DICT_PATH = "words.txt"

def load_text(path):
    with open(argv[1]) as file:
        ciphertext = file.read()
        ciphertext = ciphertext.upper()
    return ciphertext

def load_dictionary(path):
    """Opens a file containing a list of valid English words and returns as a set.
    """
    ans = set()
    with open(path, 'r') as words:
        data = csv.reader(words)
        for row in data:
            ans.add(row[0].upper())
    return ans

def analyze_frequency(text):
    frequencies = {"A": 0,"B": 0,"C": 0,"D": 0,"E": 0,"F": 0,"G": 0,"H": 0,"I": 0,"J": 0,"K": 0,"L": 0,"M": 0,
                   "N": 0,"O": 0,"P": 0,"Q": 0,"R": 0,"S": 0,"T": 0,"U": 0,"V": 0,"W": 0,"X": 0,"Y": 0,"Z": 0,}
    n = 0
    for c in text:
        if c.isalpha() == True:
            c = c.upper()
            frequencies[c] += 1
            n +=1

    for x in frequencies:
        frequencies[x] = frequencies[x]/n
    return frequencies

def decrypt(ciphertext, key):
    decrypted = list(key.keys())
    decipher = ''
    
    for c in ciphertext:
        if not c.isalpha():
            continue
        if c in decrypted:
            decipher = decipher + key[c]
        elif c:
            decipher = decipher + "."
    return decipher

def evaluate_key(ciphertext, key, dict):
    """"Function that takes in a key and a ciphertext
    and evaluates said key's performance based on a dict of 
    legal words.
    """
    solution = decrypt(ciphertext, key)
    # extract all words from the solution
    content = set(re.findall(r'^[A-Za-z.]+$', solution))
    length = len(content)
    correct = 0
    for word in content:
        for possible in dict:
            if len(re.findall(word, dict)):
                correct += 1
    return (correct/length)*len(key)

def improve_key(ciphertext, key, dict, frequencies):
    
    if len(key) == 26:
        return (key, evaluate_key(ciphertext, key, dict))

    #Deciding which letter to try and decrypt next based on how common it is
    undeciphered = [letter for letter in frequencies if not letter in key.keys()]
    maxf = 0
    for letter in undeciphered:
        if frequencies[letter] > maxf:
            maxf = frequencies[letter]
            next = letter

    



def main():

    words = load_dictionary(DICT_PATH)
    cipherpath = argv[1] 
    ciphertext = load_text(cipherpath)
    frequencies = analyze_frequency(ciphertext)

    # maxfreq = max(frequencies.items())

    key = {"E": max(frequencies, key=frequencies.get)}

    



main()


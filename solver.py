import csv
from sys import argv
import re

DICT_PATH = "dictionaries/google-10000-english.txt"
ALPHABET = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

def load_text():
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
    frequencies = {}
    n = 0
    for c in text:
        if c.isalpha() == True:
            c = c.upper()
            if not c in frequencies.keys():
                frequencies[c] = 1
                continue
            frequencies[c] += 1
            n +=1

    # Return the relative frequencies
    return {x:frequencies[x]/n for x in frequencies}

def decrypt(ciphertext, key):
    decrypted = list(key.keys())
    decipher = ''
    
    for c in ciphertext:
        if not c.isalpha() and not c == ".":
            decipher = decipher + c
        elif c in decrypted:
            decipher = decipher + key[c]
        else:
            decipher = decipher + "."
    return decipher

def evaluate_key(ciphertext, key, dict):
    """"Function that takes in a key and a ciphertext
    and evaluates said key's performance based on a dict of 
    legal words.
    """
    solution = decrypt(ciphertext, key)
    #print(solution)
    # extract all words from the solution
    content = re.findall(r'[A-Za-z.]+', solution)
    #print(content)
    length = len(content)
    correct = 0
    for word in content:
        for possible in dict:
            if re.match(word, possible):
                correct += 1
                break
    return (correct/length)*len(key)

def improve_key(ciphertext, key, dict, frequencies):
    """Recursive function adding letter to keys one at a time
    """

    print(decrypt(ciphertext, key))

    undeciphered = [letter for letter in frequencies if not letter in key.keys()]
    unassigned = [letter for letter in ALPHABET if not letter in key.values()]

    # Base case: all letters decoded
    if undeciphered == []:
        return [key, evaluate_key(ciphertext, key, dict)]

    maxf = 0
    # Decode the next most common letter
    for letter in undeciphered:
        if frequencies[letter] >= maxf:
            maxf = frequencies[letter]
            next = letter

    best = [key, evaluate_key(ciphertext, key, dict)]
    nextkey = key.copy()
    for s in unassigned:
        nextkey[next] = s
        current = [nextkey, evaluate_key(ciphertext, nextkey, dict)]
        print(s + str(current[1]/len(current[0])))
        if best[1] < current[1]:
            best = [nextkey.copy(), current[1]]
            

    ans = improve_key(ciphertext, best[0], dict, frequencies)
    return ans



def main():

    words = load_dictionary(DICT_PATH)
    ciphertext = load_text()
    frequencies = analyze_frequency(ciphertext)

    optkey = improve_key(ciphertext, {}, words, frequencies)

    print(optkey)
    print(decrypt(ciphertext, optkey[0]))


main()


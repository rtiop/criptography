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
    ans = ["" for i in range(46)]
    with open(path, 'r') as words:
        data = csv.reader(words)
        for row in data:
            l =  len(row[0].upper())
            ans[l] = ans[l] + "\n"+ row[0].upper()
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

def evaluate_key(ciphertext, key):
    """"Function that takes in a key and a ciphertext
    and evaluates said key's performance based on a dict of 
    legal words.
    """
    solution = decrypt(ciphertext, key)
    # Extract all words from the solution
    content = re.findall(r'[A-Za-z.]+', solution)
    length = len(content)
    correct = 0
    for word in content:
        l = len(word)
        if not re.search(word, words[l]) is None:
            #print(re.search(word, words))
            correct += 1
    return (correct/length)*len(key)

def improve_key(ciphertext, key, frequencies):
    """Recursive function adding letter to keys one at a time
    """

    print(decrypt(ciphertext, key)+'\n')

    undeciphered = [letter for letter in frequencies if not letter in key.keys()]
    unassigned = [letter for letter in ALPHABET if not letter in key.values()]

    # Base case: all letters decoded
    if undeciphered == []:
        return [key, evaluate_key(ciphertext, key)]

    maxf = 0
    # Find the next most common letter not yet decoded
    for letter in undeciphered:
        if frequencies[letter] >= maxf:
            maxf = frequencies[letter]
            next = letter

    # Evaluate the next possible keys, adding one letter
    best = [[key, evaluate_key(ciphertext, key)]]
    nextkey = key.copy()
    for s in unassigned:
        nextkey[next] = s
        current = [nextkey, evaluate_key(ciphertext, nextkey)]
        if best[0][1] < current[1] and current[1] / len(current[0]) > 0.8:
            best.append([nextkey.copy(), current[1]])

    # Remove current key from list of next ones
    best.pop(0)
    if best == []:
        return None 
    best= sorted(best, key=lambda x: x[1], reverse=True)  
    ans = None  
    i = 0
    while True:
        ans = improve_key(ciphertext, best[i][0], frequencies)
        if ans != None:
            return ans
        i+=1
        if i >= len(best):
            return None



def main():
    global words 
    words = load_dictionary(DICT_PATH)
    ciphertext = load_text()
    frequencies = analyze_frequency(ciphertext)

    optkey = improve_key(ciphertext, {}, frequencies)

    if optkey == None:
        print("No suitable key found")
        return

    print(optkey[0])
    print(f"Score: {optkey[1]/len(optkey[0])}")
    print(decrypt(ciphertext, optkey[0]))


main()


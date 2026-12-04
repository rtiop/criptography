This repository contains different Python script meant to break a simple substitution cipher in English.
## Definition: Simple substitution cipher.
Let $A$ be the set of all 26 English letter. Then a bijective function $f: A\rightarrow A$ is a simple substitution
cipher. It can be applied to a whole text, changing all alphabetical characters.
Moreover, it is fully described by a *key*, an ordered list giving the image of each letter in the alphabet.

## Solution
Given there are $26!$ possible ciphers, a brute-force attack is not possible. Instead, we proceed with a mixture
of frequency analysis and pattern-matching to a list of known English words. We create an empty decoding key to
which we then add letters one by one until all encrypted letters are decoded.

## Files
* `solve.py` is the executable automatic solver. To run it on a txt file in its same directory, run the command 
`python3 solve.py [filename]`
* `freq_ana.py` pretty-prints the frequency of all letters in a text to the terminal, useful for breaking manually a cipher.
* `monoalphabetic.py` decodes a text given a certain key encoded in a CSV. Run as `python3 monoalphabetic.py [text.txt] [key.csv]`

## Performance
Using the 10k words dictionary, the solver manages to solve nearly all texts longer than 100 words, and even some as short as
54 words. Usually the result is either a near-perfect solve, or the algorithm keeps runnning for a long time if it doesn't find
a suitable key.

## Contributing
You are welcome to fork the repository and experiment with improving the algoritm or list of words.q

## Sources
* `google-10000-english.txt` comes from the repo of the same name (https://github.com/first20hours/google-10000-english)
* `words.txt` comes from the repo of the same name(https://github.com/dwyl/english-words)


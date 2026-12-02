This repository contains different Python script meant to break a simple substitution cipher in English.
## Definition: Simple substitution cipher.
Let $A$ be the set of all 26 English letter. Then the function $f: A\rightarrow A$ is a simple substitution
cipher if it is bijective. A cipher $f$ can be applied to a whole text, changing all alphabetical characters.
Moreover, it can be fully described by an ordered list of 26 letters.

## Solution
Given there are $26!$ possible ciphers, a brute-force attack is not possible. Instead, we proceed with a mixture
of frequency analysis and pattern-matching to a list of known English words.

## Code
* `solve.py` is the executable automatic solver. To run it on a txt file in its same directory, run the command 
`python3 solve.py [filename]`
* `freq_ana.py` pretty-prints the frequency of all letters in a text to the terminal, useful for breaking manually a cipher.
* `monoalphabetic.py` decodes a text given a certain key encoded in a CSV. Run as `python3 monoalphabetic.py [text.txt] [key.csv]`

## Performance
To be evaluated.


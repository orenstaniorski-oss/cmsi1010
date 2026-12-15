import sys
from collections import Counter 

def word_frequencies(s):
    words = s.lower().split()
    words_stripped = []
    for word in words:
        word = word.strip(".?,:;")
        words_stripped.append(word)
    return Counter(words_stripped)

try:
    x = word_frequencies(sys.argv[1])
except ValueError:
    print("Must input a string")

print(x)

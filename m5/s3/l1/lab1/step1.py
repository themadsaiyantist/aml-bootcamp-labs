from collections import Counter
from text import train, val, vocab, tokenize, MAX_LEN

def split(text):
    return text.lower().split()

spaced = Counter(w for text in train["text"] for w in split(text))
print(len(spaced) + 2, len(vocab))
print([w for w in spaced if w.startswith("card")][:8], sum(1 for w in spaced if w.startswith("card")))
for name, cut, held in (("regex", tokenize, vocab), ("spaces", split, spaced)):
    tokens = [w for text in val["text"] for w in cut(text)]
    queries = sum(any(w not in held for w in cut(text)) for text in val["text"])
    print(name, len(tokens), sum(w not in held for w in tokens), queries, sum(len(cut(text)) > MAX_LEN for text in train["text"]))
# Spaces glue punctuation to words, so card, card? and card. are three
# entries: the vocabulary grows by 1,600 and validation meets twice the
# unknowns. Fewer, longer tokens per query also truncate fewer queries.

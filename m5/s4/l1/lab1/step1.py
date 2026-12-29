from encoder import tokenizer
from text import train, tokenize, vocab

words = [w for w in vocab if w not in ("<pad>", "<unk>")]
pieces = {w: tokenizer.tokenize(w) for w in words}
whole = sum(len(p) == 1 for p in pieces.values())
print(len(words), whole, len(words) - whole)
print(sorted(pieces.items(), key=lambda kv: -len(kv[1]))[:5])
n_words = sum(len(tokenize(t)) for t in train["text"])
n_pieces = sum(len(tokenizer.tokenize(t)) for t in train["text"])
print(n_words, n_pieces, round(n_pieces / n_words, 3))
# Most words of a banking query are common English, whole in a vocabulary
# of 30,522, so pieces outnumber words by under 3 percent.

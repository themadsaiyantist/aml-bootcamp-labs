raw = "  accuracy = 0.9234  "

# split, then clean both halves
name, value = [part.strip() for part in raw.split("=")]
score = float(value)

print(f"{name}: {score:.2f} ({score:.1%})")  # accuracy: 0.92 (92.3%)
print(score)                                 # 0.9234
# The stored value did not change. ':.2f' and ':.1%' are display instructions,
# so 'score' is still the full 0.9234 for every later comparison and sum.
text = "  Cat\n"

text.strip()            # computes a clean string, returns it, and nobody keeps it
print(repr(text))       # '  Cat\n'

text = text.strip()     # the same call, with the result captured
print(repr(text))       # 'Cat'
# The first line raised nothing because nothing illegal happened. 'strip' built
# the clean string exactly as asked, then the line ended and it was discarded.

word = "cat"
built = "b" + word[1:]  # slice around the character, then concatenate
print(built, word)      # bat cat

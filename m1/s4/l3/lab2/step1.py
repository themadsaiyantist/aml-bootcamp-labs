tags = ["nlp", "cv", "nlp", "rl", "cv", "nlp"]

unique_tags = set(tags)            # duplicates collapse on the way in
print(len(unique_tags))            # 3

sorted_tags = sorted(unique_tags)  # a stable, ordered list of the distinct tags
print(sorted_tags)                 # ['cv', 'nlp', 'rl']
# Print the sorted list in a report. The raw set's order is not guaranteed, so
# two runs could print the same three tags in different arrangements.

# not_a_set = {}   # this builds an empty DICTIONARY, not a set

empty = set()                      # the constructor, since '{}' is a dict
empty.add("audio")
empty.add("audio")                 # already present, so this changes nothing and does not raise
print(empty, len(empty))           # {'audio'} 1
train_tokens = ["the", "cat", "sat", "the", "mat"]
test_tokens = ["the", "dog", "ran", "fast", "the"]

train_vocab = set(train_tokens)          # dedup each list into a vocabulary
test_vocab = set(test_tokens)

print(sorted(train_vocab & test_vocab))  # ['the']
print(sorted(test_vocab - train_vocab))  # ['dog', 'fast', 'ran']
print(sorted(train_vocab - test_vocab))  # ['cat', 'mat', 'sat']
print(len(train_vocab | test_vocab))     # 7

# shared = train_vocab & test_tokens
# TypeError: unsupported operand type(s) for &: 'set' and 'list'

# The method form accepts any iterable, so the raw list needs no conversion.
# ['the']
print(sorted(train_vocab.intersection(test_tokens)))

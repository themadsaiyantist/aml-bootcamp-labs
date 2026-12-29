records = [
    {"id": 1, "label": "cat", "score": 0.91, "history": [0.2]},
    {"id": 2, "label": "dog", "score": 0.84, "history": [0.4, 0.6]},
    {"id": 3, "label": "cat", "score": 0.77, "history": []},
]

# One bracket per level: index the list, then key the dict.
print(records[0]["label"])   # cat
print(records[-1]["score"])  # 0.77

# The path reaches a list, and a nested list is still mutable.
records[1]["history"].append(0.5)
print(records[1])            # {'id': 2, 'label': 'dog', 'score': 0.84, 'history': [0.4, 0.6, 0.5]}

# print(records[0][0])  # KeyError: 0, records[0] is a dict, so it wants a key
# The loop form.
scores_loop = []
for r in records:
    scores_loop.append(r["score"])

# The same thing, compressed.
scores = [r["score"] for r in records]

print(scores_loop)  # [0.91, 0.84, 0.77]
print(scores)       # [0.91, 0.84, 0.77]
# Identical. The appended expression moved to the front, the loop stayed put.

# ['CAT', 'DOG', 'CAT']
print([r["label"].upper() for r in records])

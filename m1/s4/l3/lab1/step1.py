config = {"epochs": 10, "lr": 0.01, "optimizer": "sgd"}

config["epochs"] = 25      # key exists, so this OVERWRITES
config["batch_size"] = 64  # key is new, so this ADDS

print(config)              # {'epochs': 25, 'lr': 0.01, 'optimizer': 'sgd', 'batch_size': 64}
print(config["lr"])        # 0.01
print(len(config))         # 4
metrics = {"accuracy": 0.92, "f1": 0.88}

acc = metrics["accuracy"]             # key must exist, and it does
prec = metrics.get("precision", 0.0)  # key may be missing, fall back to 0.0
print(acc, prec)                      # 0.92 0.0

# metrics["precision"]  # KeyError: 'precision'

print(metrics.get("precision"))       # None
# 'None' is not 0.0 and not "". A '.get' with no default hands back None, and
# 'None + 1' raises TypeError, so an omitted default moves the crash later.
labels = ["spam", "ham", "spam", "eggs", "ham", "spam"]

# One running total per distinct key, the accumulator widened across keys.
counts = {}
for label in labels:
    # 0 on first sight, then +1
    counts[label] = counts.get(label, 0) + 1
print(counts)                # {'spam': 3, 'ham': 2, 'eggs': 1}

print(3 in counts)           # False
print(3 in counts.values())  # True
# 'in' on a dictionary searches KEYS. 3 is in there as a value, so the first
# line answers a question about keys correctly and it is not the question asked.

# Scan the pairs, keeping the best seen so far.
top_label = None
top_count = -1               # below any real count, so the first item always wins
for label, c in counts.items():
    if c > top_count:
        top_count = c
        top_label = label
print(top_label, top_count)  # spam 3

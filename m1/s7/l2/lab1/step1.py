import statistics                     # summary numbers over a sequence
import math                           # scalar numeric helpers

samples = [9.0, 7.5, 8.0, 10.0, 6.5]
avg = statistics.mean(samples)        # computed once, reused below

print("mean:", avg)                   # mean: 8.2
# median: 8.0
print("median:", statistics.median(samples))
print("sqrt(mean):", math.sqrt(avg))  # sqrt(mean): 2.8635642126552705
import json

config = {"learning_rate": 0.01, "epochs": 10}

text = json.dumps(config)    # 'dumps' returns a STRING, it touches no file
print(text)                  # {"learning_rate": 0.01, "epochs": 10}

restored = json.loads(text)  # 'loads' parses a string back into Python
print(restored["epochs"])    # 10
import csv

with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["model", "accuracy"])  # the header row
    writer.writerow(["svm", 0.91])
    writer.writerow(["tree", 0.87])

with open("scores.csv", newline="", encoding="utf-8") as f:
    print(list(csv.reader(f)))
# [['model', 'accuracy'], ['svm', '0.91'], ['tree', '0.87']]
# Everything comes back as a STRING, including the 0.91 that went in as a
# float. That is the same point 1.5.3 made about a field read from a file,
# and the 'csv' module does not change it, it handles quoting and separators.

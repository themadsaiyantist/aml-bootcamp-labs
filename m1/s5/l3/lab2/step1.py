with open("iris.csv", "w", encoding="utf-8") as f:
    f.write("id,label,length\n")
    f.write("1,setosa,5.1\n")
    f.write("2,versicolor,6.4\n")
    f.write("3,virginica,5.9\n")

records = []
with open("iris.csv", "r", encoding="utf-8") as f:
    # reads ONE line and advances past it
    header = f.readline().strip().split(",")
    for line in f:                       # so this loop starts at the first data row
        values = [v.strip() for v in line.strip().split(",")]
        raw = dict(zip(header, values))  # name each value by its column
        records.append({
            "id": int(raw["id"]),
            "label": raw["label"],
            "length": float(raw["length"]),
        })

print(records[0])                        # {'id': 1, 'label': 'setosa', 'length': 5.1}

# Comparing floats is fine here, we want the largest rather than an exact match.
best = records[0]
for r in records:
    if r["length"] > best["length"]:
        best = r
print(best["label"])                     # versicolor
import json

# 'dump' and 'load' take an open FILE.
with open("iris.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)

with open("iris.json", "r", encoding="utf-8") as f:
    reloaded = json.load(f)

print(reloaded == records)          # True

# 'dumps' and 'loads' take and return a STRING, the 's' is for string.
text = json.dumps(records)
print(type(text))                   # <class 'str'>
print(json.loads(text) == records)  # True
# dump/load work on files, dumps/loads work on strings. Passing a filename to
# json.load will not open it, it expects an object it can read from.

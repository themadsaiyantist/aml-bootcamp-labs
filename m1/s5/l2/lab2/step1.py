with open("raw.txt", "w", encoding="utf-8") as f:
    f.write("  setosa  \n")
    f.write("\n")
    f.write("versicolor\n")
    f.write("   \n")
    f.write("  virginica\n")

# Iterating the handle holds one line in memory at a time.
kept = 0
with open("raw.txt", "r", encoding="utf-8") as f:
    for line in f:
        clean = line.strip()  # drops the trailing '\n' and any padding
        if clean == "":       # a line of only spaces strips to empty too
            continue
        kept += 1
print(kept)                   # 3
with open("raw.txt", "r", encoding="utf-8") as src:
    cleaned = [line.strip().upper() for line in src if line.strip()]

with open("clean.txt", "w", encoding="utf-8") as out:
    for line in cleaned:
        out.write(line + "\n")

with open("clean.txt", "r", encoding="utf-8") as f:
    print(f.readlines())  # ['SETOSA\n', 'VERSICOLOR\n', 'VIRGINICA\n']
with open("joined.txt", "w", encoding="utf-8") as f:
    f.write("first")
    f.write("second")

with open("joined.txt", "r", encoding="utf-8") as f:
    print(f.readlines())  # ['firstsecond']
# Two writes were asked for and one line came back. Nothing separates two writes
# unless you write the separator yourself.

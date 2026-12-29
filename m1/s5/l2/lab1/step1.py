# "w" creates the file, or empties it if it already exists.
with open("labels.txt", "w", encoding="utf-8") as f:
    for label in ["setosa", "versicolor", "virginica"]:
        f.write(label + "\n")  # '.write' never adds the newline for you

with open("labels.txt", "r", encoding="utf-8") as f:
    for line in f:             # iterating the handle yields one line at a time
        print(line.strip())    # the trailing '\n' comes with it
# "a" keeps what is there and positions writes at the end.
with open("labels.txt", "a", encoding="utf-8") as f:
    f.write("unknown\n")

with open("labels.txt", "r", encoding="utf-8") as f:
    print(len(f.readlines()))  # 4
# "w" again, with an empty body. No write call is made.
with open("labels.txt", "w", encoding="utf-8") as f:
    pass

with open("labels.txt", "r", encoding="utf-8") as f:
    print(len(f.readlines()))  # 0
# The 'open' call emptied it. Truncation is part of opening in "w", so it had
# already happened before the body ran, and an empty body changes nothing.

with open("good.txt", "w", encoding="utf-8") as f:
    f.write("42\n")
with open("bad.txt", "w", encoding="utf-8") as f:
    f.write("n/a\n")

def read_int(path):
    f = open(path, encoding="utf-8")
    try:
        return int(f.read().strip())
    finally:
        f.close()            # runs on the success path AND while an exception is leaving
        print("cleanup done")

print(read_int("good.txt"))  # cleanup done, then 42

try:
    read_int("bad.txt")
except ValueError as err:
    print("caught:", err)    # cleanup done printed FIRST, then this
def average(values):
    if len(values) == 0:
        # our own contract
        raise ValueError("average() requires at least one value")
    return sum(values) / len(values)

print(average([2, 4, 6]))  # 4.0

try:
    average([])
except ValueError as err:
    print("caught:", err)  # caught: average() requires at least one value
def parse(text):
    return float(text)                # raises, and does NOT catch

def load(items):
    return [parse(x) for x in items]  # no handler here either

def main():
    try:
        return load(["1.0", "n/a", "3.0"])
    except ValueError as err:
        print("caught at top:", err)
        return []

print(main())
# caught at top: could not convert string to float: 'n/a'
# []
# 'parse' raised, 'main' caught, and 'load' did neither. It simply exited, and
# the partial list it was building was discarded along with it.

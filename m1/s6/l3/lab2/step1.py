def load(lines):
    out = []
    for line in lines:
        parts = line.split(",")
        out.append({"id": int(parts[0]), "score": parts[1]})
    return out

# STEP 1, shrink. One line is enough to show it, so debug on one line.
print(load(["1, 0.9"]))  # [{'id': 1, 'score': ' 0.9'}]
# STEP 2, inspect. Print the value, its repr and its type, not a description.
def load_debug(lines):
    out = []
    for line in lines:
        parts = line.split(",")
        print("DEBUG parts:", parts, "len:", len(parts))
        print("DEBUG score:", repr(parts[1]), type(parts[1]).__name__)
        out.append({"id": int(parts[0]), "score": parts[1]})
    return out

load_debug(["1, 0.9"])
# DEBUG parts: ['1', ' 0.9'] len: 2
# DEBUG score: ' 0.9' str
# The score is a STRING with a leading space. I had assumed it was a float.
# STEP 3, fix, then prove the fix rather than asserting it.
def load_fixed(lines):
    out = []
    for line in lines:
        parts = line.split(",")
        # cast it
        out.append({"id": int(parts[0]), "score": float(parts[1])})
    return out

records = load_fixed(["1, 0.9", "2,0.5"])
print(records)                             # [{'id': 1, 'score': 0.9}, {'id': 2, 'score': 0.5}]
print(type(records[0]["score"]).__name__)  # float
# The original never raised because nothing it did was illegal. Building a dict
# with a string value is fine, and 'float()' was simply never called, so nothing
# fails here, and using the score as a number later can raise or mislead.

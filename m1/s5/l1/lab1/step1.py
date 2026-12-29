labels = ["  Cat ", "DOG\n", "Bird", "cat"]

# Each method returns a NEW string, so the comprehension collects the results.
clean = [s.strip().lower() for s in labels]
print(clean)               # ['cat', 'dog', 'bird', 'cat']
print(clean.count("cat"))  # 2
print(labels)              # ['  Cat ', 'DOG\n', 'Bird', 'cat']
row = "1, cat , 0.91 "

fields = row.split(",")   # cuts at each comma, keeps whatever surrounds it
print(repr(fields))       # ['1', ' cat ', ' 0.91 ']

# 'split' does not clean, so each field is stripped separately.
cleaned = [f.strip() for f in fields]
print(cleaned)            # ['1', 'cat', '0.91']

# 'join' is called ON the separator, with the list as its argument.
print(",".join(cleaned))  # 1,cat,0.91

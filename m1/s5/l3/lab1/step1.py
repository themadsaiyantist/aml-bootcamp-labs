raw = " 7 , virginica , 6.3 \n"

line = raw.strip()                    # drops the trailing newline and the outer spaces
parts = line.split(",")               # cuts at the commas, keeps the padding
fields = [p.strip() for p in parts]   # trims each field separately
print(fields)                         # ['7', 'virginica', '6.3']

record_id = int(fields[0])            # every field arrives as text
label = fields[1]                     # this one is genuinely text
length = float(fields[2])
print(record_id, label, length)       # 7 virginica 6.3
print(type(record_id), type(length))  # <class 'int'> <class 'float'>
with open("points.csv", "w", encoding="utf-8") as f:
    f.write("1,2\n")
    f.write("3,4\n")
    f.write("5,6\n")

pairs = []
with open("points.csv", "r", encoding="utf-8") as f:
    for line in f:
        # cast, then unpack
        x, y = [int(v) for v in line.strip().split(",")]
        pairs.append((x, y))

print(pairs)                       # [(1, 2), (3, 4), (5, 6)]
print(sum([y for _, y in pairs]))  # 12
print('1,"Smith, Ada",5.1'.split(","))
# ['1', '"Smith', ' Ada"', '5.1']
# Three fields expected, four returned. The comma inside the quotes was cut too,
# because a plain split has no idea that quoting exists.

import pandas as pd

raw_rooms = pd.Series(["3", "4", "two", "5", "", "6"])
try:
    pd.to_numeric(raw_rooms)
except ValueError as err:
    print(err)
print(raw_rooms.isna().sum())
rooms = pd.to_numeric(raw_rooms, errors="coerce")
print(rooms.isna().sum())
# Lost: "two", which holds no digits, and "", which to_numeric reads
# as a gap without raising, so the raise named only "two".

print(pd.to_numeric(rooms, downcast="integer").dtype)
print(pd.to_numeric(rooms.dropna(), downcast="integer").dtype)

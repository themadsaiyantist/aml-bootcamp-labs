def safe_float(text):
    try:
        return float(text)
    except ValueError:     # the narrowest type that covers both bad inputs
        return None

print(safe_float("3.14"))  # 3.14
print(safe_float("n/a"))   # None
print(safe_float(""))      # None
# Both bad inputs raise the SAME type, ValueError. An empty string is not a
# special case to Python, it is simply another string that is not a number.
for record in ({"score": "high"}, {"count": "x"}, {"count": "5"}):
    try:
        count = int(record["count"])  # can raise KeyError, then ValueError
    except KeyError:                  # fires only when the key is absent
        print("no count field")
        continue
    except ValueError:                # fires only when the value will not convert
        print("count not numeric")
        continue
    print("count is", count)

# no count field
# count not numeric
# count is 5

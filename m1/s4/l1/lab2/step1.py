predictions = [0.91, 0.12, 0.45, 0.78, 0.33, 0.66]

# 'append' adds ONE item to the end, in place, and returns None.
predictions.append(0.5)
print(predictions)       # [0.91, 0.12, 0.45, 0.78, 0.33, 0.66, 0.5]

# 'insert' at index 0 puts the value at the FRONT, shifting the rest right.
predictions.insert(0, 0.0)
print(predictions)       # [0.0, 0.91, 0.12, 0.45, 0.78, 0.33, 0.66, 0.5]

# 'remove' deletes the first matching VALUE, not a position.
predictions.remove(0.12)
print(predictions)       # [0.0, 0.91, 0.45, 0.78, 0.33, 0.66, 0.5]
print(len(predictions))  # 7
# 'sorted' returns a NEW list. '.sort()' would have reordered the original.
ranked = sorted(predictions, reverse=True)  # reverse=True gives high to low

# A full slice is the copy idiom: a new list holding the same values.
working = predictions[:]                    # NOT 'working = predictions', that would be one list
popped = working.pop()                      # removes and returns the last item of the COPY

print(ranked)                               # [0.91, 0.78, 0.66, 0.5, 0.45, 0.33, 0.0]
print(popped, len(working))                 # 0.5 6
print(predictions)                          # [0.0, 0.91, 0.45, 0.78, 0.33, 0.66, 0.5]

i = 9                                       # imagine this was computed rather than typed
if 0 <= i < len(predictions):               # check the bound BEFORE indexing
    print(predictions[i])
else:
    print("index out of range")             # safe branch instead of an IndexError

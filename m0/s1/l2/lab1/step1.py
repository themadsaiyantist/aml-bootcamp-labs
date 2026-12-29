# volatile.py - part (a): RAM is volatile, so each run starts from scratch
score = 0
score = score + 1
print("score this run:", score)
# persist.py - part (b): write a tag to disk so it outlives this process
with open("tag.txt", "w") as f:
    f.write("model-v1")
print("wrote model-v1 to tag.txt")
# read_tag.py - a separate process reads what persist.py left on disk
with open("tag.txt") as f:
    tag = f.read()
print("tag on disk:", tag)

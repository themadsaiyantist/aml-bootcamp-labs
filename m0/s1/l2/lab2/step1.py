# progress.py
dataset = [5, 10, 15, 20]
epoch = 0
total = 0

for value in dataset:
    epoch = epoch + 1
    total = total + value
    print(f"epoch {epoch}: total={total}")

with open("progress.txt", "w") as f:
    f.write(f"{epoch},{total}")

print("the file on disk survives, the in-RAM variables vanish when this process ends")

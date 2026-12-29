# scale.py - part (a)
dataset = [10, 20, 30]
scaled = []                       # somewhere to collect results
for value in dataset:
    scaled.append(value * 2)      # multiply by 2 and store it
print("scaled dataset:", scaled)  # report the new list
# part (b)
import dis        # built-in disassembler
def double(x):    # a one-line function...
    return x * 2  # ...this single line is what we inspect
dis.dis(double)   # print the instruction list

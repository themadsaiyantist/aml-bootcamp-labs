# Lab 2: Isolate a Bug, Then Look at the Actual Values

From [Defensive Code and Systematic Debugging](https://themadsaiyantist.com/curriculum/m1/s6/l3), Lesson 1.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

You are told that `load(lines)` below produces records whose `score` is wrong, without ever raising.

```python
def load(lines):
    out = []
    for line in lines:
        parts = line.split(",")
        out.append({"id": int(parts[0]), "score": parts[1]})
    return out
```

Shrink the input first. Find the smallest list of lines that still shows the problem, and print the result so the wrongness is visible rather than described.

Then inspect. Add a print inside the loop showing `parts`, its length, and the `repr` and type of the value going into `"score"`. State in a comment what the type actually is and what you had assumed.

Then fix `load` so `score` is a float, and prove the fix by printing the repaired records and the type of one score. Add a comment on why the original never raised.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

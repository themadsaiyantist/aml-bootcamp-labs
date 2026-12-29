# Lab 1: Forgets vs Remembers

From [Memory vs Storage - Where Your Data Lives and What a Crash Destroys](https://themadsaiyantist.com/curriculum/m0/s1/l2), Lesson 0.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Covers the first half (Volatile Memory, Persistent Storage).
(a) Write `volatile.py` that sets `score = 0`, increments it once, and prints it. Run it **twice** and confirm it prints `1` both times. Explain in a comment why RAM does not remember the first run.
(b) Write `persist.py` that writes the text `model-v1` into a file `tag.txt`. Then write a **separate** script `read_tag.py` that opens `tag.txt` and prints its contents, proving disk hands data from one finished process to a brand-new one.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 1: Survive One Failure, Then Tell Two Apart

From [Handling Exceptions - try, except, finally, raise](https://themadsaiyantist.com/curriculum/m1/s6/l2), Lesson 1.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Write `safe_float(text)` that returns `float(text)` when it can and `None` when it cannot, using `try`/`except` with the narrowest type that fits. Test it on `"3.14"`, `"n/a"` and `""`, printing each result.

Then, given a record dictionary, write a block that reads `record["count"]` and converts it to an int. Give it **two separate** `except` clauses:

- one that prints `no count field` for a missing key
- one that prints `count not numeric` for a value that will not convert

Run the same block against `{"score": "high"}`, `{"count": "x"}` and `{"count": "5"}`, and print which path each took.

Add a comment naming the one exception type that `float("")` raises inside `safe_float`, and say whether it is the same type as the one `float("n/a")` raises.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

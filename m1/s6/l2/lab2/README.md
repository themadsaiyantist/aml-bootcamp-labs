# Lab 2: Cleanup That Always Runs, and an Error You Raise Yourself

From [Handling Exceptions - try, except, finally, raise](https://themadsaiyantist.com/curriculum/m1/s6/l2), Lesson 1.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Create a small file. Then write a function that opens it, reads its single line and converts it to an int inside a `try`. The function uses `finally` to close the file and print `cleanup done`. Demonstrate both paths, once with a file holding `42` and once with a file holding `n/a`. Catch the failure at the call site so the script survives. Show that `cleanup done` printed both times.

Then write `average(values)` that raises `ValueError` with a message naming the function and the requirement when handed an empty list, and returns the mean otherwise. Call it once with `[2, 4, 6]` and once with `[]`, catching the second call and printing the message.

Finally, build the three-level chain `main` calls `load` calls `parse`, where only `parse` can raise and only `main` has a handler. Print what `main` returns, and add a comment stating which function raised, which caught, and what happened to the level in between.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

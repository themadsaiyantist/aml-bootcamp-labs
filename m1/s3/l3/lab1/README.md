# Lab 1: Private Locals and the Change That Did Not Stick

From [Scope, Side Effects, and Pure Functions](https://themadsaiyantist.com/curriculum/m1/s3/l3), Lesson 1.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define `area(width, height)` that assigns a local `result = width * height` and returns it. Call it and print the result. Then add a commented-out `print(result)` outside the function, and a comment stating which error it would raise and why.

Then create a global `total = 0`. Write `add_wrong(x)` whose body is `total = total + x` followed by `return total`, leave the call commented out, and note in a comment which error it raises and what Python decided about the name `total`. Finally write `add_right(current, x)` returning `current + x`, use it as `total = add_right(total, 5)`, and print `total` to show the update actually landed.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

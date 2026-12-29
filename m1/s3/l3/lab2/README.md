# Lab 2: Pure Core, Documented Shell

From [Scope, Side Effects, and Pure Functions](https://themadsaiyantist.com/curriculum/m1/s3/l3), Lesson 1.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Write a pure `discount(price, percent)` that returns the price after subtracting `percent` percent of it, and give it a docstring stating what it returns and that it is pure.

Then write `discount_report(price, percent)` that calls `discount` and prints a formatted line. Give it its own docstring that names its side effect explicitly and states what it returns. Call both, print the value `discount` returns, and add a comment identifying which of the two is pure and which of the two conditions of purity the other one fails.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 2: Compose It Two Ways, Then Build a Pipeline

From [Decomposition and Composition - Building With Functions](https://themadsaiyantist.com/curriculum/m1/s3/l4), Lesson 1.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Using `add_ten(x)` returning `x + 10` and `halve(x)` returning `x / 2`, compute the result for `30` twice, once by nesting the two calls on one line and once step by step with an intermediate variable. Print both and confirm in a comment that they match, and that the nested form runs the *inner* call first.

Then write four single-purpose functions, `clean(raw)`, `parse(text)`, `normalize(number)` returning `(number - 50) / 10`, and `label(value)` returning `"high"` when `value >= 0` and `"low"` otherwise. Write `pipeline(raw)` that composes all four step by step and returns the label, then print `pipeline("  73 ")` and `pipeline("  40 ")`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

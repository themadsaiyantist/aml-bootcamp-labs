# Lab 1: Break It Apart and Name It Honestly

From [Decomposition and Composition - Building With Functions](https://themadsaiyantist.com/curriculum/m1/s3/l4), Lesson 1.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

You are given one function `process(raw)` whose body strips a string, converts it to a float, and doubles it. Decompose it into three single-responsibility functions: `clean`, `to_number` and `double`. Call them in sequence on `"  21 "` and print the final result.

Then write a second function `prep(raw)` that deliberately does all three jobs in one body, and add a comment giving it the honest name it would need if the name had to describe everything it does. State in that comment what the honest name reveals about the design.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

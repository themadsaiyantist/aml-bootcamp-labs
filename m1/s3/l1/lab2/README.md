# Lab 2: Return Versus Print, Then Reuse

From [Defining and Calling Functions](https://themadsaiyantist.com/curriculum/m1/s3/l1), Lesson 1.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Two parts in one file.

First, write `add_print(a, b)` that **prints** `a + b`, and `add_return(a, b)` that **returns** `a + b`. Call each with `4` and `6`, store both calls' results in variables, and print those two variables. Add a comment stating why one of the stored variables is `None`.

Then define `weighted_score(score, weight)` that returns `score * weight`. Next define `final_grade(midterm, final)`, which **calls** `weighted_score` twice, midterm at weight `0.4` and final at weight `0.6`. It returns the sum of the two returned values. Print `final_grade(70, 90)`. The multiplication must appear exactly once in your file.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

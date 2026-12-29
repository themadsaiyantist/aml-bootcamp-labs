# Lab 2: Defaults That Bend, and Mixed Calls

From [Arguments in Depth - Positional, Keyword, and Default](https://themadsaiyantist.com/curriculum/m1/s3/l2), Lesson 1.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define `make_split(size, train_frac=0.8, shuffle=1)` returning the three values as a tuple. Call it four times and print each result:

- once with only `size`
- once overriding `train_frac` positionally
- once overriding `shuffle` by keyword while leaving `train_frac` at its default
- once supplying all three positionally

Then, without running them, write two more calls as **comments** that would each fail, one breaking the positional-before-keyword rule and one binding `size` twice. Name the error each would raise in the comment beside it.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

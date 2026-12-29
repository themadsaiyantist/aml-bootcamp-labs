# Lab 1: Count the Gaps Two Ways

From [Missing Data](https://themadsaiyantist.com/curriculum/m2/s5/l1), Lesson 2.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Build a DataFrame of five listings in code with three columns:

- `price` holding 310000, None, 275000, 248000 and None,
- `rooms` holding 3, 4, 2, None and 5,
- `condition` holding "good", "fair", None, "good" and "poor".

Print the frame and its dtypes. Then print how many prices `== np.nan` finds and how many `isna()` finds. Add a comment saying why the two numbers differ.

Then load `housing.csv` and print one small report holding, for every column, the number of missing values and the share missing rounded to three places. Finish by printing how many listings hold at least one gap and how many hold none.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```

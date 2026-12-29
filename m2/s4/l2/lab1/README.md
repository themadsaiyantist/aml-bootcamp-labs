# Lab 1: Features, Labels and Positions

From [Selection, Assignment and Copy-on-Write](https://themadsaiyantist.com/curriculum/m2/s4/l2), Lesson 2.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `select_lab.py`, load `housing.csv`. Take `price` as the target and `area_sqm`, `rooms` and `year_built`, in that order, as the features, and print the features' shape and column list.

Select the price and neighborhood of the listings labeled 10 to 14 with `.loc`, and the same two columns at positions 10 to 14 with `.iloc`, written with the same numbers. Print how many rows each returned, and say in a comment why the counts differ.

Then keep only the Downtown listings in `downtown`. Print its first four labels. Then print the price and room count of `downtown.loc[0:30]` and of `downtown.iloc[0:3]`. Say which of the two is "the first three Downtown listings" and what the other one is.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

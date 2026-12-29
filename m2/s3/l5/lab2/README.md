# Lab 2: Fit the Rooms Table Three Ways

From [Rank, Linear Independence and Collinear Columns](https://themadsaiyantist.com/curriculum/m2/s3/l5), Lesson 2.3.5 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Fit price on the five-column table from Lab Exercise 1. Run `np.linalg.solve` on its normal equations inside `try` and `except`, and print whether it raised. Fit the same table with `np.linalg.lstsq` and print the rank and the sum of squared residuals it reports. Then fit the reduced four-column table.

Show that the weights from `solve`, from `lstsq` and from the reduced fit all give the same predictions, while the weights themselves disagree. Print both sets of `lstsq` weights to four decimals and the reduced table's condition number, and add a comment saying which weights you would report.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

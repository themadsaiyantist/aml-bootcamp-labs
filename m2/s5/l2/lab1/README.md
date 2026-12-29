# Lab 1: Read the Types, Then Cast Them

From [Data Types and Conversion](https://themadsaiyantist.com/curriculum/m2/s5/l2), Lesson 2.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Load `housing.csv` and print its dtypes. Then, for `rooms` and for `price` in turn, try `astype(int)` inside a `try`. When the cast works, print the column name with the resulting dtype. When it fails, print the column name with the error's class name.

Convert `price` to the dtype that holds whole numbers and keeps its 20 gaps, assign it back, and print the column's dtype and its gap count. Finally, make a text version of `year_built` with `astype(str)` and print its first three values and its dtype.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

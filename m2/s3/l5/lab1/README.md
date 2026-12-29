# Lab 1: Audit the Rooms Table

From [Rank, Linear Independence and Collinear Columns](https://themadsaiyantist.com/curriculum/m2/s3/l5), Lesson 2.3.5 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

The five listings' rooms split into bedrooms, 1, 2, 2, 3 and 3, and other rooms, 1, 1, 1, 1 and 2, and a teammate's table keeps both parts beside the total. Build `X` from a column of ones, the areas, the bedrooms, the other rooms and the room totals. Then print its shape, its rank and whether it has full column rank.

Find a weight vector `v` that proves the dependence and print `X @ v`. Drop the room totals, then print the new rank and the full-rank check.

Finally, keep only the first three listings of the reduced table, print its shape and rank, and add a comment explaining the rank it reports.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

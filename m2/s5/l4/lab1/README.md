# Lab 1: A Key That Removes Too Much, and a Rule Report

From [Duplicates, Tidy Structure, Outliers and Range Validation](https://themadsaiyantist.com/curriculum/m2/s5/l4), Lesson 2.5.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Load `housing.csv`.

(a) Print the number of rows, the number of extra copies `duplicated` finds, the number of rows involved in any repeat, and the number of rows `drop_duplicates()` leaves.

(b) A teammate deduplicates on `["price", "listing_date"]`. Print how many rows that key flags and how many rows it leaves. Then print the rows that are equal on the key but are not repeats of each other, with their price, neighborhood and listing date. Say in a comment why the count disagrees with (a).

(c) On the table `drop_duplicates()` returns, report two rules with their broken and unknown counts: `rooms` from 1 to 10, and `year_built` from 1950 to the listing's year. Print the rows that break either rule, with their rooms, year built and neighborhood.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

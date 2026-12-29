# Lab 1: A Condition Report

From [Aggregation - GROUP BY and CTEs](https://themadsaiyantist.com/curriculum/m2/s1/l3), Lesson 2.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Run `build_housing_db.py` first. Then:

- In one query, print the number of listings, how many have a known condition, how many distinct conditions appear, and the first and last listing dates.
- Print one row per condition, the missing one included, most expensive condition first. Each row shows the condition's number of listings, their average area to one decimal and their average price rounded to a whole number.
- Print how many listings have a price beside the total of the per-condition counts. Say in a comment why the total is 12 when the averages covered 11 prices.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

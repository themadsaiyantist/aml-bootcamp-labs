# Lab 2: Neighborhood Leaders

From [Aggregation - GROUP BY and CTEs](https://themadsaiyantist.com/curriculum/m2/s1/l3), Lesson 2.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Run `build_housing_db.py` first. Then:

- Print the neighborhoods with at least two priced listings and an average price per square meter above 3500, with that average to one decimal.
- With a CTE, print every listing whose price per square meter is above its own neighborhood's average, both numbers to one decimal.
- With `ROW_NUMBER` in a CTE, print the newest listing in each neighborhood. A tie in date is broken by the higher id.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

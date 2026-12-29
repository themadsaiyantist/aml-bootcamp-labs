# Lab 2: Filter, Count, Then Write a Band

From [Selection, Assignment and Copy-on-Write](https://themadsaiyantist.com/curriculum/m2/s4/l2), Lesson 2.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `filter_lab.py`, load `housing.csv`. Count the listings in Southgate or Northend that have 2 to 4 rooms, using `isin` and `between`.

Count the listings priced under 250,000 and the ones priced at 250,000 or more. Print both and their sum, and print how many listings have a price at all. Say in a comment where the missing listings went.

Then add a column `price_band`. It is `"low"` under 250,000, `"high"` at 250,000 or more, and `"unknown"` where the price is missing. Use `.loc` for every write into chosen rows, and print the column's counts. Finally, try to set the band of the listings priced over 1,000,000 to `"extreme"` with two brackets in a row, and print how many listings are now `"extreme"`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

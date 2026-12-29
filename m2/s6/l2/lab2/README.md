# Lab 2: A Feature, a Two-Level Index and a Grid

From [GroupBy, Aggregation, the MultiIndex and Reshaping](https://themadsaiyantist.com/curriculum/m2/s6/l2), Lesson 2.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start another script with the same opening block.

1. Add `area_vs_nb`, each listing's area divided by its neighborhood's median area, with `transform`. Print the first three values rounded to two decimals, the number missing, and how many listings sit above, below and exactly on their neighborhood's median.
2. Compute the median area by `neighborhood` and `condition` with `groupby`. Print the number of index levels and entries, the Riverside and poor entry rounded to one decimal, and the number of empty cells after `unstack()`.
3. Build a grid of listing counts with `pivot_table`, neighborhoods as rows and `rooms` as columns, empty pairs filled with 0. Print it and its total. Then `melt` it into rows named `rooms` and `listings`, and print the shape and every row holding 8 or more listings.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

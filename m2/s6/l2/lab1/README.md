# Lab 1: Counting by Condition

From [GroupBy, Aggregation, the MultiIndex and Reshaping](https://themadsaiyantist.com/curriculum/m2/s6/l2), Lesson 2.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start a new script in this folder with the loading and cleaning block that opens the Theory, then group the listings by `condition`.

1. Print `size()` and the `count()` of `price` side by side in one frame, then their two totals and `len(df)`. Add a comment explaining each gap.
2. Group again with `dropna=False` and print the group sizes.
3. Build a report with named aggregation, grouped with `dropna=False`: `listings`, `priced`, `mean_price` and `median_price`, rounded to whole numbers. Print it, and print whether `listings` adds up to `len(df)`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 1: Four Features, One Guard

From [Apply and Element-wise Transformation](https://themadsaiyantist.com/curriculum/m2/s6/l1), Lesson 2.6.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start a new script in this folder with the loading and cleaning block that opens the Theory, then build four columns and print what each one cost.

1. `price_per_room`, the price divided by the number of rooms, as one vectorized expression. Print how many values are missing and the first three, rounded to one decimal.
2. `rooms_band` with `np.select`: `"compact"` for 1 or 2 rooms, `"standard"` for 3 or 4, `"large"` otherwise. Print the counts.
3. `zone`, by mapping `neighborhood` through `{"Downtown": "central", "Riverside": "central", "Hillcrest": "north", "Northend": "north", "Eastgate": "east", "Lakeview": "west"}`. Print how many listings got no zone and which neighborhood they belong to.
4. `listing_year`, the year of `listing_date` as a number, through `apply` and a named function that returns `None` for a missing date. Print the column's dtype, then convert it with 2.5.2's `astype("Int64")` and print its counts with the gaps included.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

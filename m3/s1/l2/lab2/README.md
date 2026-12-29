# Lab 2: Shares by Neighborhood, Spread by Seed

From [The Split, and What a Held-Out Set Is For](https://themadsaiyantist.com/curriculum/m3/s1/l2), Lesson 3.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `neighborhood_split.py`, draw the Theory's 200-listing sample from the listings that have an area.

Split the whole sample twice, once without `stratify=` and once with `stratify=sample["neighborhood"]`. For each split, print every neighborhood's share of the training rows and of the held-out rows side by side, rounded to three decimals.

Then build the Theory's `q1` to `q4` price band on the sample. For the seeds 0 to 19, compute `LinearRegression`'s held-out error on `area_sqm` and `distance_km`, once without `stratify=` and once with the band. Print the smallest and the largest error of each. Say in a comment whether stratifying on the band narrowed the spread, and why it could not remove it.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

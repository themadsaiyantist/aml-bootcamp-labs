# Lab 1: A Memorizer on One Column

From [The Split, and What a Held-Out Set Is For](https://themadsaiyantist.com/curriculum/m3/s1/l2), Lesson 3.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `one_column.py`, load `listings.csv`, drop the listings with no area, and split with `area_sqm` alone as the features and `price` as the target.

Print the four shapes. Then prove in code that no listing sits on both sides and that the two sides together hold every listing.

Fit the `Memorizer` from `memorizer.py` and a `LinearRegression` on the training rows, and print each one's error on its training rows and on the held-out rows. Print how many prices the memorizer's dictionary holds and how many held-out listings it found in it. Say in a comment why its training error is far from 0 this time.

Finally, print the first held-out listing's area, its price and `LinearRegression`'s prediction for it, each one taken by position. Say in a comment what `y_test.loc[0]` does and why.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

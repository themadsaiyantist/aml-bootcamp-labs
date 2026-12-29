# Lab 1: Year and Distance on the Training Rows' Scale

From [Scaling and the Transformer API](https://themadsaiyantist.com/curriculum/m3/s2/l1), Lesson 3.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `year_scale.py` in this folder, load `listings.csv`, keep the listings that have a `year_built`, and split `year_built` and `distance_km` against `price` with `test_size=0.2` and `random_state=42`.

Create a `StandardScaler`, fit it on the training rows and scale them in one call, then scale the test rows. Print `mean_` and `scale_` rounded to two decimals, and check both against NumPy's `mean` and `std` of the training rows. For each side, print the scaled columns' means and standard deviations rounded to three decimals.

Undo the scaling of the test rows and check that the years and distances come back. Then scale a new listing, built in 2024 and 6.0 kilometers out, once with the fitted scaler and once with a scaler fitted on that listing alone. Say in a comment which of the two a model should receive.

Finally, split the whole table, gaps included, with the same seed, and fit a scaler on the training rows' `year_built` alone. Print how many years it learned from, how many training rows have no year, and how many `nan` values its output holds.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

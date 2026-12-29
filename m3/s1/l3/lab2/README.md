# Lab 2: Eastgate Under Two Losses

From [Loss Functions - What You Are Actually Minimizing](https://themadsaiyantist.com/curriculum/m3/s1/l3), Lesson 3.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `eastgate_loss.py` in this folder, on the Eastgate listings that have an area.

Scan one price for every listing, 0 to 2,000,000 in steps of 1,000, under mean absolute error, and print the best candidate and the median. At 500,000, count the listings at or below the candidate and above it, and show that moving the candidate to 501,000 changes the loss by what the counts predict.

Fit `LinearRegression` and `QuantileRegressor(quantile=0.5, alpha=0.0)` on `area_sqm`, and print each fit's slope, intercept, mean squared error and mean absolute error. Drop the three highest prices, refit both, and print each new slope and how far it moved. Finally:

- Split the listings with `test_size=0.2` and `random_state=42`.
- Fit both models on the training rows.
- Print the squared-error model's training loss and each model's mean absolute error on the test rows.
- Add a comment saying which numbers go to the pricing team.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python eastgate_loss.py
```

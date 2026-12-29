# Lab 1: Distance to the Center, in Currency

From [Regression Metrics and Reading a Residual](https://themadsaiyantist.com/curriculum/m3/s1/l4), Lesson 3.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `distance_metrics.py` in this folder. Load `listings.csv`, keep the listings that have an area, and split `area_sqm` and `distance_km` against `price` with `test_size=0.2` and `random_state=42`. The split shuffles the same 2,875 rows with the same seed as the Theory, so its test rows are the Theory's 575 listings. Fit a `LinearRegression`.

Check that the training residuals average zero up to float error. Print the test residuals' sum and mean in whole units, with a comment saying which way the model leans on new listings.

Print MAE, MSE and RMSE from `sklearn.metrics`, the same three by hand from the residuals, and the gap between RMSE and MAE. In a comment, compare them with the area model's 87,952, 116,753 and 28,802.

Finally, count the test listings this model misses by more than 300,000, and print MAE, RMSE and their gap without them.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python distance_metrics.py
```

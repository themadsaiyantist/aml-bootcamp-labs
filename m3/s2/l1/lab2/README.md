# Lab 2: Three Scalers in Front of Two Models

From [Scaling and the Transformer API](https://themadsaiyantist.com/curriculum/m3/s2/l1), Lesson 3.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `three_scalers.py`, keep the listings that have both an area and a year, and split `area_sqm`, `distance_km` and `year_built` against `price` with the lesson's seed and test size.

Fit a `LinearRegression` on the unscaled training rows, and print its test R² and its weights in whole units.

Then, for each of `StandardScaler`, `MinMaxScaler` and `RobustScaler`:

- Set pandas output, and scale the training and test rows.
- Fit a `LinearRegression` and an `SGDRegressor(random_state=42)` on the scaled training rows.
- Print on one line the scaler, the linear model's weights in whole units, whether its test predictions match the unscaled model's, and the `SGDRegressor`'s test R² to three decimals.

Fit an `SGDRegressor(random_state=42)` on the unscaled training rows and print its test R² in scientific notation with three decimals. Print the feature names the last linear model recorded. End with a comment saying which of the four sets of weights you would show a pricing team that asks which feature moves a price most, and why.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

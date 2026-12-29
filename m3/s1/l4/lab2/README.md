# Lab 2: What Distance Explains, and What It Leaves

From [Regression Metrics and Reading a Residual](https://themadsaiyantist.com/curriculum/m3/s1/l4), Lesson 3.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `distance_check.py` in this folder, with the rows and split of Lab Exercise 1.

Fit price on `distance_km` alone and fit a `DummyRegressor`. Print each one's test R² to six decimal places and its MAE in whole units, with a comment on what distance explains on its own.

Fit Lab Exercise 1's two-feature model and print its test R² from `r2_score` and from `.score()`. Draw its residual plot the way the Theory did, save it as `distance_residuals.png`, and print how many points and lines it holds. Print the residual standard deviation in each quarter of the predictions and the residual mean per neighborhood, lowest first.

Finish with the model's MAPE as a percentage with one decimal, and a comment saying whether distance removed the fan and the neighborhood pattern.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python distance_check.py
```

# Lab 1: Price and Distance, as a Line and as a Chance

From [Logistic Regression and the Probability It Returns](https://themadsaiyantist.com/curriculum/m3/s4/l1), Lesson 3.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `two_columns.py` in this folder, load `listings.csv` and split `price` and `distance_km` against `sold_in_30_days` with the Theory's test size, seed and stratifying. Neither column has a gap, so each model below is a pipeline of a `StandardScaler` and the model.

Fit `LinearRegression` on the target as 1 and 0, and print how many test listings it puts below 0 and the lowest value, rounded to three decimals. Fit `LogisticRegression` on the target and print its two weights and its intercept, rounded the same way.

Then take the first five test listings:

- Scale the two columns with the pipeline's fitted scaler.
- Compute each listing's score from the weights and the intercept, and its probability from the score.
- Print both, rounded.
- Check the probabilities against `predict_proba` and the scores against `decision_function`.
- Finally print the first listing's odds and log-odds beside its score.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

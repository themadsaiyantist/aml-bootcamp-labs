# Lab 2: A Random Search for the Tree, and a Threshold for F1

From [Hyperparameter Search](https://themadsaiyantist.com/curriculum/m3/s6/l3), Lesson 3.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `tree_random.py`, search the Theory's tree pipeline at random. Draw `max_depth` from `randint(3, 26)` and `min_samples_leaf` from `randint(1, 51)`. Use 20 candidates, as many as the grid had, with the lesson's folds and `random_state=42`. Print:

- how many distinct depths and leaf sizes it tried
- the four best candidates with their means and standard deviations
- the winner's settings
- its `best_score_`, its test score and the gap between the two

Add a comment setting them beside the grid's.

Then, in `alert_f1.py`, importing from `sold_split.py`, hand `TunedThresholdClassifierCV` the Theory's logistic pipeline at `C=10.0` with `scoring="f1"` and the stratified folds. Print its threshold and `best_score_`. Score the test rows once by the number of alerts, precision, recall and F1. Say in a comment why F1's threshold sits above the cost's.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```

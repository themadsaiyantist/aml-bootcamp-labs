# Lab 2: XGBoost for `sold_in_30_days`, Stopped on Validation Rows

From [Gradient Boosting, and Why It Is Not Averaging](https://themadsaiyantist.com/curriculum/m3/s5/l3), Lesson 3.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `sold_boost.py`:

- Split the listings for `sold_in_30_days` as Section 3.4 does, with `price` among the numeric columns.
- Carve a validation set from the training rows the way Lesson 3.1.2's Assignment does, stratified on the label like the split.
- Print the three sizes.
- Hand `XGBClassifier` the raw fit rows inside a `try`, printing only the part of its message after `Invalid columns:`.
- Fit the tree preparation on the fit rows.
- Fit `XGBClassifier` with at most 1,000 rounds, a learning rate of 0.1 and a patience of 50, watching the validation rows.
- Print the best round counted from 1, the rounds it kept, its `classes_`, the probabilities' dtype and the first three test probabilities to three decimals.
- Score the test rows once, ROC AUC and average precision.
- Say in a comment what the comparison with the logistic pipeline's 0.642 and 0.306 can and cannot show.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

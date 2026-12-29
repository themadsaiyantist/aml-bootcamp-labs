# Lab 2: The Label's Two Models on One Set of Folds

From [Cross-Validation](https://themadsaiyantist.com/curriculum/m3/s6/l2), Lesson 3.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `sold_compare.py`, importing from Lesson 3.4.3's `sold_split.py`. Lesson 3.5.2 set the logistic pipeline beside a random forest classifier, `RandomForestClassifier(random_state=42)`. The forest sits behind a preparation that passes the six numeric columns through, gaps included, and encodes the rest as Section 3.4 does.

Cross-validate both models with `cross_validate` on the Theory's stratified five folds, scoring average precision and ROC AUC, and keep the fitted copies. For each of the two metrics, print:

- the logistic pipeline's five scores
- the forest's five scores
- the logistic pipeline's lead on each fold
- the number of folds it leads on

Then, fold by fold, print the mean price the logistic copy's scaler learned beside the mean price of that fold's fit rows and of its validation rows, and say in a comment what the three columns show.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python sold_compare.py
```

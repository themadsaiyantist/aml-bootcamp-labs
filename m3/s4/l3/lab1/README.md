# Lab 1: Price and Distance Alone

From [Thresholds, ROC, Class Weights and Imbalanced Classes](https://themadsaiyantist.com/curriculum/m3/s4/l3), Lesson 3.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `two_column_thresholds.py`, split the listings as `sold_split.py` does, and fit a pipeline of a `StandardScaler` and a `LogisticRegression` on two columns alone, `price` and `distance_km`. Neither column has a gap.

Print the median probability of the test listings that sold and of those that did not, then the lowest and the highest probability any test listing gets. For the thresholds 0.1, 0.15, 0.2, 0.25 and 0.3, print how many test listings each calls sold, its precision and its recall.

At 0.2, print the four cells of the confusion matrix, then precision and recall computed from the cells by hand, beside what `precision_score` and `recall_score` return.

Finally, print how many thresholds the precision-recall curve holds and its first point, then the average precision beside the share of test listings that sold. Draw the curve with `PrecisionRecallDisplay` and its chance level, and save it as `two_columns_pr.png`. Print how many lines the Axes holds and the curve's label. Add a comment on why the curve holds fewer thresholds than there are test listings.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

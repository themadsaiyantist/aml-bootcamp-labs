# Lab 2: Sweeping the Classifier's Rate

From [SGD, Adam and the Learning-Rate Sweep](https://themadsaiyantist.com/curriculum/m4/s3/l4), Lesson 4.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `classifier_sweep.py`, import Lesson 4.3.2's table and label from `sold_prep.py`, for all three sets. The table is the 18 columns of `prep_net.py` with the fit rows' standardized price as the 19th. The label is `sold_in_30_days` as a float32 `(n, 1)` tensor. Print the fit table's shape, the label's, and the validation and test rows' share of sales to three decimals.

Write the classifier as Lesson 4.3.2 built it: `nn.Linear(19, 32)`, `nn.ReLU()` and `nn.Linear(32, 1)` after the seed. Add a validation pass under both switches for `nn.BCEWithLogitsLoss`, and the loop that records both losses per epoch. Sweep the five rates for SGD and Adam, 200 epochs each from a fresh classifier, and time the ten fits with `time.perf_counter()`. Print one line per run: optimizer, rate, final training loss, final validation loss, lowest validation loss and its epoch.

Draw the ten validation curves on two log-scaled Axes and save the figure as `classifier_sweep.png`. Print how many lines each Axes holds and the epoch of the lowest point of Adam's 0.1 line. Pick the run with the lowest final validation loss and print it. Then print its validation AUC, its largest validation probability and the number of validation listings it calls a sale at 0.5. Score the test rows once with accuracy at 0.5 and AUC. Print the test rows' majority share and how many test listings the model calls a sale. Say in a comment which runs showed the gap, and which rate won compared with the regression sweep's.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

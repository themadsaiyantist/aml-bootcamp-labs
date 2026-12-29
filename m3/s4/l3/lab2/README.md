# Lab 2: The Featured Slot, Chosen on Validation Rows

From [Thresholds, ROC, Class Weights and Imbalanced Classes](https://themadsaiyantist.com/curriculum/m3/s4/l3), Lesson 3.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

The featured-slot team of Lesson 3.4.2 fills its paid featured slots on the home page, and a wrong pick costs the slot. Its rule, fixed before any threshold is tried: feature as many listings as possible while at least 35 percent of them sell within 30 days.

In `featured_slot.py`, import the split and `make_prep` from `sold_split.py`, and carve the validation rows as the Theory did. Fit the plain pipeline and one with `class_weight="balanced"` on the fit rows. For each model print:

- its validation AUC from `roc_auc_score`
- its validation AUC from a function of your own that counts pairs
- its mean validation probability

Then print the share of validation listings that sold.

Then, in this order:

- Apply the team's rule to the plain model. Among the thresholds `precision_recall_curve` returns for its validation probabilities, keep the lowest one whose precision is at least 0.35. Print it with the number of validation listings it features and their precision.
- Fit the plain pipeline on all the training rows, and score the test rows once at that threshold. Print how many listings it features, the precision and the recall.
- Print how many validation listings the weighted model would feature at the same threshold, with a comment saying why.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

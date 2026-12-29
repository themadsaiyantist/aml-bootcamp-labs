# Lab 1: Two Trees on Five Folds, and Folds Sorted by Area

From [Cross-Validation](https://themadsaiyantist.com/curriculum/m3/s6/l2), Lesson 3.6.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `tree_folds.py` in this folder, importing from `price_models.py`. On its one validation carve, Lesson 3.5.1 scored a tree with at least 5 listings per leaf at 0.794 and a tree held to depth 5 at 0.731.

Cross-validate both trees on the 2,400 training rows with the Theory's five shuffled folds, and print each tree's five scores, their mean and their standard deviation.

Then build a ten-fold splitter with the same shuffle and seed, print the number of validation rows in each of its folds, and prove with `np.bincount` that every training row validates exactly once.

Finally sort the training rows by `area_sqm`. Cross-validate the leaf-size tree on the sorted rows with `cv=5` and with the five shuffled folds. Print each integer fold's smallest area, largest area and number of listings with no area. End with a comment saying what the integer folds measured.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python tree_folds.py
```

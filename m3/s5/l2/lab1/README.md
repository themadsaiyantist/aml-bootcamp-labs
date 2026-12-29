# Lab 1: Odd and Even Rows, and Two Ways for Trees to Differ

From [Random Forests, and Why Averaging Works](https://themadsaiyantist.com/curriculum/m3/s5/l2), Lesson 3.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `differ.py` in this folder, build the Theory's split, carve and tree preparation. Grow one fully grown tree on the fit rows at even positions, `X_fit.iloc[::2]`, and one on those at odd positions, `X_fit.iloc[1::2]`. Print:

- each tree's validation R² and the averaged prediction's
- the number of validation listings the two miss on opposite sides
- the check that the averaged prediction's squared miss is the trees' average squared miss less their spread
- the spread in R² units

Then grow four forests of 100 trees on the fit rows: `bootstrap` at `True` and at `False`, each with `max_features` at `1.0` and at `0.5`. For each forest, print the two settings and the Theory's three numbers: the forest's validation R², its trees' average R² and their spread. End with a comment saying which of the two ways to make trees differ did more on these rows.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

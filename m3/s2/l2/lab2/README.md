# Lab 2: Energy Ratings in Order, as Columns, and Unknown

From [Encoding Categorical Features](https://themadsaiyantist.com/curriculum/m3/s2/l2), Lesson 3.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `ratings.py`, with the rows and split of Lab Exercise 1, encode `energy_rating` three ways.

First, as ordinal codes in the real order from G, the lowest, to A, the highest, with room for the gap. Print the codes for G, D, A and a missing rating. Then fit `LinearRegression` on area and the codes inside a `try` and print the first line of the message. Say in a comment what has to happen before the fit.

Second, one-hot, dense, with pandas output and `drop="first"`. Print the feature names, fit price on area and the rating columns, and print the weights and the test MAE. Say in a comment which rating the weights are measured from and where the gap's weight falls among the ratings'.

Third, a teammate fits the same one-hot encoder on the training listings that have a rating, and on nothing else. Transform the test rows with it inside a `try` and print the message. Then send a listing of 85.0 square meters rated `"A+"`, a grade no listing has, through your own one-hot encoder, and print that message too.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

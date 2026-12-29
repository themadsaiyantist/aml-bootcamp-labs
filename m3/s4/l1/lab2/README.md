# Lab 2: Condition Under Three Costs

From [Logistic Regression and the Probability It Returns](https://themadsaiyantist.com/curriculum/m3/s4/l1), Lesson 3.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `condition_costs.py`, rebuild the Theory's split and its preparation, scaler included, and fit the section's pipeline. Print `classes_`, then the mean probability of a sale among the test listings that sold and among the ones that did not.

Print the condition weight and its odds factor. Take the first test listing in poor condition and raise it one level to fair. Print its index label, its probability before and after, and the factor its odds were multiplied by. Do the same for the first test listing in excellent condition, moved down to poor. Then print the exponential of minus three times the condition weight, and say in a comment why the two numbers match.

Then fit the pipeline at `C` of 0.05, 0.5 and 5, and for each fit print the column with the largest weight in size, that size, and the condition weight. Finally fit the absolute cost with `saga` at `C=0.05` and `random_state=42`, and print how many weights it holds at 0 and the ones it keeps, by name. End with a comment saying what the condition weight claims about a listing, and what `C` did to it.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

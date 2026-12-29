# Lab 1: Accuracy by Neighborhood

From [The Confusion Matrix, and Choosing a Metric That Matches the Question](https://themadsaiyantist.com/curriculum/m3/s4/l2), Lesson 3.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `hood_accuracy.py` in this folder. Rebuild the Theory's split, model and baseline. Then build one frame of the test listings that holds, for each listing:

- its neighborhood
- its true label
- the model's prediction and the baseline's
- a column for each of the two predictions saying whether it was right

Print, per neighborhood, with the shares to three decimals:

- the number of test listings
- the share that sold within 30 days
- how many the model called fast sales
- the model's accuracy and the baseline's

Say in a comment what sets each neighborhood's baseline accuracy, and why the model's lands beside it.

Then take Downtown's test listings alone. Print their confusion matrix, unpack its four cells, and check that the diagonal over the number of listings gives the model's Downtown accuracy. Save the matrix as `downtown_confusion.png` with `ConfusionMatrixDisplay`, with a title. Print the title, the counts the display holds and the text in its cells.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python hood_accuracy.py
```

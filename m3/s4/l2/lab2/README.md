# Lab 2: The Price, Kept or Dropped

From [The Confusion Matrix, and Choosing a Metric That Matches the Question](https://themadsaiyantist.com/curriculum/m3/s4/l2), Lesson 3.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A teammate proposes dropping `price` from the model. Keeping a column or dropping it is a choice, so it is made on validation rows. Work in `no_price.py`. Split as the Theory did. Then carve the validation rows out of the training rows as Lesson 3.1.2's Assignment does: a quarter of the training rows, with `stratify=y_train`.

Fit two pipelines on the remaining fit rows: the Theory's, and the same pipeline with `price` left out of its numeric group. For each pipeline, print on the validation rows:

- how many listings it calls fast sales
- its precision, recall and F1 to three decimals
- its confusion matrix

Compute precision so that a pipeline that calls nothing a fast sale reports `nan`. Then print the classification report of the pipeline without the price, with three digits, reporting `nan` the same way.

Then write down which metric each team's question reads, before printing anything more, and print what the two pipelines score on it. End with a comment on what the validation rows can and cannot say about dropping the price.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python no_price.py
```

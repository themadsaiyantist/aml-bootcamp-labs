# Lab 2: The Numbers Alone, and a Listing Far From the Center

From [Decision Trees, and Why They Overfit, carrying the kNN exposure](https://themadsaiyantist.com/curriculum/m3/s5/l1), Lesson 3.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `numbers_tree.py`. Build a tree pipeline whose `ColumnTransformer` passes the five numeric columns through, gaps included, and nothing else. Fit it fully grown on the fit rows, and print its depth, its number of leaves and its R² on the fit rows and on the validation rows.

Choose `min_samples_leaf` from 1, 5, 10, 20, 50 and 100 on the validation rows. Refit the chosen tree on the 2,400 training rows and score it once on the test rows. Add a comment comparing its best validation score with the Theory's 0.794.

Finally, refit the Theory's linear pipeline on the 2,400 training rows. Print the largest distance among the training rows. Then price the first test listing by both models, with its distance set to 4.9, 12.0, 20.0 and 40.0 kilometers. Say in a comment what each model does past that largest distance.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python numbers_tree.py
```

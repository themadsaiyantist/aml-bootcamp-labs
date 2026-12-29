# Lab 1: Price per Room Through the Origin

From [Projection, Orthogonality and Least Squares](https://themadsaiyantist.com/curriculum/m2/s3/l4), Lesson 2.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

The five listings in this lesson have 2, 3, 3, 4 and 5 rooms. Project their price vector onto the rooms vector to get a price per room for a model with no intercept. Then print that price per room and the five fitted prices, both to two decimals.

Compute the residual and test its dot product with the rooms vector twice, once with `==` and once with `np.isclose`, and add a comment explaining why the two tests disagree.

Finally, show that your price per room is the closest choice: print the length of the residual for it, for 10 thousand more per room and for 10 thousand less.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

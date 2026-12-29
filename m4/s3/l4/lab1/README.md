# Lab 1: The Sweep Done Wrong, Then With Momentum

From [SGD, Adam and the Learning-Rate Sweep](https://themadsaiyantist.com/curriculum/m4/s3/l4), Lesson 4.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `shared_sweep.py`, import `network` and `run` from `train_loop.py` and sweep the Theory's five rates for SGD and for Adam twice:

- First with a fresh `network()` for every run, keeping each final validation loss.
- Then with one `network()` for each optimizer, built before the loop over rates. Build a new optimizer on that same model at every rate, and take the rates in increasing order.

Print the ten runs as one table: optimizer, rate, the fresh number and the shared number. Say in a comment which shared numbers sit below the fresh ones and what a shared number measures.

Then sweep the five rates for SGD with `momentum=0.9`, a fresh network per run. For each rate print the plain SGD number, the momentum run's final validation loss, its lowest and that value's epoch, through `np.nanargmin`. Pick momentum's best rate by its final validation loss among the finite endings, with `min` and a dictionary's `get`. Print it with its loss, and compare it with plain SGD's best in a comment.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

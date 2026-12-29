# Lab 2: Three Image Sizes, Frozen

From [Freeze and Fine-Tune on EuroSAT](https://themadsaiyantist.com/curriculum/m5/s2/l2), Lesson 5.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `sizes.py`, resize the tiles to 64, 160 and 224 pixels through `weights.transforms`. For each size, compute the frozen backbone's training and validation features, through `Subset` on `sat.py`'s indices, and time each size's pair of passes in the same script. Train a head on each size's features exactly as the second subtitle did, and print the size, the seconds and the validation accuracy after twenty epochs. Say in a comment what the larger size buys, at what cost, and why 64 is not the free choice it looks like.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

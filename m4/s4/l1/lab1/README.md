# Lab 1: The Ladder on 100 Listings

From [Overfitting on Purpose - Capacity and Weight Decay](https://themadsaiyantist.com/curriculum/m4/s4/l1), Lesson 4.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `ladder_100.py`:

1. Take the first 100 rows of `prep_net`'s fit tensors as the rows to memorize. Print their shape and their mean scaled price to three decimals.
2. Print the validation loss of pricing every validation listing at that mean.
3. Build the ladder on them: for widths 1, 8, 32, 128 and 512, fit `network(width)` for 3,000 epochs at 0.1 with the `fit` of `slice_loop`. Print the width, the parameter count, the parameters per row to one decimal, the three numbers and the end over the lowest to two decimals.
4. Score the 512-unit network with `score` on its 100 rows and on the validation rows, and print its last four validation losses.
5. Say in a comment where the gap opens on 100 rows and how this ladder differs from the Theory's on 200.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 2: Rooms, Counted and Shuffled

From [Installing PyTorch and the Tensor](https://themadsaiyantist.com/curriculum/m4/s1/l1), Lesson 4.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `rooms_stats.py`, drop the listings without an area and build three float32 tensors: `rooms`, `price`, and a two-column `X` of rooms and bathrooms. Print the shape and `ndim` of `rooms` and of `X`, and `X`'s `numel()` beside its `len`.

Take the mean of `rooms` and print the scalar tensor, its shape, its `.item()` and that value rounded to two decimals, then the sum of the rooms as a whole number. Build a mask of the listings with five rooms or more, and print its dtype, how many listings it selects and their mean price to the unit. Convert `rooms` to `int64` and print the dtype and the sum.

Then seed PyTorch with 42, draw a permutation of the row positions with `torch.randperm`, and print its first five entries and its dtype. Draw a weight pair with `torch.randn(2)` and print it. Seed again with 42 and print the first five entries of a new permutation, to show that they repeat.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 1: Standardize Area and Rooms by Hand

From [Tensor Operations and the Device Pattern](https://themadsaiyantist.com/curriculum/m4/s1/l2), Lesson 4.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `standardize.py`:

- Build the `(2875, 2)` float32 table `X` of `area_sqm` and `rooms` from the listings with an area, and print its shape and dtype.
- Compute one mean per column and print it.
- Print the standard deviation per column twice, with PyTorch's default and with `correction=0`.
- Say in a comment which of the two follows Lesson 3.2.1's `StandardScaler` and why.

Standardize the table, `(X - mean) / std` with the `correction=0` spread. Then:

- Print its shape and its first two rows.
- Prove with `torch.allclose` and `atol=1e-4`, the absolute difference it allows, that every column's mean is now zero.
- Print every column's `correction=0` spread.
- Count the listings more than 3 standard deviations from the mean in each column.

Then make two mistakes on purpose:

- Subtract the per-listing mean, `X.mean(dim=1)`, inside a `try` and print the message.
- Repeat it with `keepdim=True` on both the mean and the spread, which runs. Print the result's shape and its first two rows, and say in a comment what the two numbers in every row are.

Finally compute the means in float64 with `X.double().mean(dim=0)` and standardize with them. Print the dtype of the result, bring it back to float32, and prove with `torch.allclose` that it matches your float32 result.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

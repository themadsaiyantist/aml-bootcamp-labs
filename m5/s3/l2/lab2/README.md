# Lab 2: Proving the Masks on a Batch

From [Self-Attention - Built From Matmuls](https://themadsaiyantist.com/curriculum/m5/s3/l2), Lesson 5.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `masks.py`, seed 42, build a 32-dimension embedding with `padding_idx=0` and three projections, and take the first 64 validation queries from `val_set`. Print the batch's shape and the shortest and longest real length in it.

Run `attention` with the padding mask and print the total weight any query gives a pad. Run each of the 64 queries alone, cut to its own real length and with no mask, and print whether every real token's output agrees with the batch's within `1e-6`. Then print whether the batch agrees with `F.scaled_dot_product_attention` given the right mask.

Join a causal mask to the padding mask. Print:

- the joined mask's shape
- whether every query's first output equals that position's value within `1e-6`
- whether the result agrees with PyTorch's function

Finish with the bytes the batch's weights hold, and the bytes they would hold at 512 tokens a query.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

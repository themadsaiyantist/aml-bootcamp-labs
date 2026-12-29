# Lab 1: Attention by Loops

From [Self-Attention - Built From Matmuls](https://themadsaiyantist.com/curriculum/m5/s3/l2), Lesson 5.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `loops.py`, tokenize the Banking77 query "My card never arrived.", seed 42, and build `nn.Embedding(len(vocab), 8, padding_idx=0)` and three `nn.Linear(8, 8)` projections, in that order. Compute `q`, `k` and `v` without a graph.

For the token `card`, compute its row of weights with Python alone: its query's dot product with each key as `(q[0, i] * k[0, j]).sum().item()` → divided by `math.sqrt(8)` → passed through `math.exp` → each divided by their total. Compute its output as the sum of each weight times that token's value. Print:

- the tokens and `card`'s position
- the five weights to four decimals and their sum
- whether the matrix products give the same row and output
- the token `card` weights most

Then rebuild only the embedding and the query and key projections at 8 and at 512 dimensions, each after `torch.manual_seed(42)`, and print the largest weight in `card`'s row unscaled and scaled at each size.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

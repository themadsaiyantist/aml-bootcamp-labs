# Lab 1: A Head Split Without the Transpose

From [The Transformer Block](https://themadsaiyantist.com/curriculum/m5/s3/l3), Lesson 5.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `heads.py`, subclass `MultiHead` from `transformer.py` as `Unsplit`. Its `split` returns `h.view(b, self.heads, s, d // self.heads)` with no `transpose`, which reaches the shape attention needs in one call. Seed 42, then build:

- an `nn.Embedding(len(vocab), 64, padding_idx=0)`
- a `MultiHead(64, 4)`
- an `Unsplit(64, 4)` loaded with the `MultiHead`'s weights

Encode "why was my card payment declined" and "why was my card payment approved" as one batch. For each layer print:

- its output's shape
- whether it matches `nn.MultiheadAttention(64, 4, batch_first=True)` given the same weights and `key_padding_mask`
- how far each of the six real tokens' outputs moves between the two queries

Then, for the `Unsplit` layer alone, replace each word of the first query in turn with "transfer" and print how far the real tokens' outputs move. Say in a comment what the broken split lets a token read, and why no shape caught it.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

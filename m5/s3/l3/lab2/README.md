# Lab 2: Six Blocks Without the Shortcut

From [The Transformer Block](https://themadsaiyantist.com/curriculum/m5/s3/l3), Lesson 5.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `depth.py`, subclass `Block` as `Plain`. Its `forward` returns `ffn(norm2(attn(norm1(h))))`, the same parts with no residual connection. Build each encoder with a function that seeds 42, reseeds `order` and builds `Encoder(len(vocab), len(intents), depth=depth)`. For the broken version, the function also replaces `model.blocks` with an `nn.ModuleList` of `Plain(64, 4, 128)` blocks.

At depth 6, with and without the shortcut, print:

- the `spread` of the first training batch's first query after each block
- the gradient norm one batch's loss leaves on the first and last blocks' query projections

Then train depths 2 and 6, with and without the shortcut, for three epochs each at Adam's 0.001. For each one print:

- the last epoch's training loss
- the validation accuracy
- how many different intents the model calls across the validation queries

Say in a comment what the shortcut changes at each depth, and what the broken deep encoder predicts.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

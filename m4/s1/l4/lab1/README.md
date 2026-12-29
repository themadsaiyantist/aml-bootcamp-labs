# Lab 1: The Rooms Model's Graph, Checked by Hand

From [Autograd - Checked Against Your Own Derivative](https://themadsaiyantist.com/curriculum/m4/s1/l4), Lesson 4.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `rooms_graph.py`.

- Load `listings.csv` and build float64 tensors of every listing's `rooms` and `price`. That is all 3,000 rows, since no listing lacks a room count.
- Create two leaves, `w` at `80000.0` per room and `b` at `100000.0`, both float64 with `requires_grad=True`.
- Compute the squared-error loss in five named steps: `scaled`, `pred`, `residual`, `squared` and `loss`.
- Print each step's `grad_fn.name()` beside its `is_leaf`, then the loss in whole units with a thousands separator.
- Get the two gradients first with `torch.autograd.grad`. Print the tuple it returns, then what `w.grad` and `b.grad` hold afterwards.
- Build the loss again, call `backward()`, and print both gradients to three decimals.
- Check each gradient against Lesson 4.1.3's hand formulas computed in NumPy, `mean(-2 * rooms * (price - (w * rooms + b)))` and `mean(-2 * (price - (w * rooms + b)))`, with `torch.allclose`.
- End with the two refusals, a second `backward()` on the same loss and a `backward()` on `pred`. Catch each and print its message.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python rooms_graph.py
```

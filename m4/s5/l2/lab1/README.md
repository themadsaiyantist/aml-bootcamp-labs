# Lab 1: A Wider Network at Its Seeded Start

From [MLP on Images - Flatten and Train](https://themadsaiyantist.com/curriculum/m4/s5/l2), Lesson 4.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `wide_start.py`, take the first batch of `val_loader` and print its two shapes. Then, in this order:

- Flatten the batch three ways: with `flatten(1)`, with `nn.Flatten()` and with `view` given the batch's length and `-1`.
- Print the shape once, and whether the three results are equal.
- Prove that row 14 of the first image is positions 392 to 419 of its flat row.
- Print the message a `nn.Linear(784, 256)` raises for the batch unflattened.

Then build `nn.Sequential(nn.Flatten(), nn.Linear(784, 256), nn.ReLU(), nn.Linear(256, 10))` after `torch.manual_seed(42)`. Print each parameter's name, shape and count, then the total and the first layer's weight's share of it in percent to one decimal. Run the seeded network on the batch under `torch.no_grad()` and print:

- its loss beside ln 10
- the smallest and the largest probability its softmax gives
- how many of the 1,000 images it calls each class
- the share it calls right

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

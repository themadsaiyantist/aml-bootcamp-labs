# Lab 2: One Step for Two Parameters

From [Autograd - Checked Against Your Own Derivative](https://themadsaiyantist.com/curriculum/m4/s1/l4), Lesson 4.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `two_step.py`, on the 2,875 listings with an area as float64 tensors.

- Start the two-parameter model at `w = 3000.0` and `b = 50000.0`, and write `mse_wb(w, b)` for its loss.
- Print the loss in whole units, call `backward()`, and print both gradients to three decimals.
- Call `backward()` on a fresh loss without clearing anything and print both gradients again, with a comment saying what they hold now.
- Clear both with `zero_()`, printing what `zero_()` returns, and compute the gradients once more.
- Take one step for both parameters with a learning rate of `1e-5` inside `torch.no_grad()`.
- Print the new `w` and `b` to three decimals, and whether each is still a leaf.
- Print the loss after the step in whole units, computed under `no_grad` and read with `.item()`.
- Print the first three predictions after the step as a NumPy array rounded to whole units, through `detach()`.
- Run `torch.autograd.gradcheck` on `mse_wb` at the stepped parameters and print its result.
- Print both gradients once more to show what the step and the check left in `.grad`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python two_step.py
```

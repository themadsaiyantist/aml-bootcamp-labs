# Lab 1: A Layer on the Room Count

From [nn.Module and optim - the Honest Refactor](https://themadsaiyantist.com/curriculum/m4/s2/l2), Lesson 4.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `rooms_linear.py`, load `listings.csv` and use all 3,000 listings, since no listing lacks a room count. Build float32 tensors of `rooms` and `price`, standardize the rooms with their mean and `std(correction=0)`, and build `X` of shape `(3000, 1)` and `y` of shape `(3000, 1)`. Seed with 42, create `nn.Linear(1, 1)`, and print:

- the model
- its weight and bias to four decimals
- the output's shape beside the `nn.MSELoss` loss to five significant digits
- whether that loss equals `((y - out) ** 2).mean()` under `torch.equal`

Catch and print the two refusals, the one-dimensional input and the float64 input.

Then run Lesson 4.2.1's five steps on `model.parameters()` by hand, with the step inside `torch.no_grad()` and the gradients set to `None`. Run 100 epochs at a learning rate of 0.1. Print the loss at epochs 1, 20, 40 and 100 and then the fitted weight and bias to two decimals. Check the fitted values against `np.linalg.lstsq` on the standardized rooms and a column of ones with `np.allclose` at `rtol=1e-4`, and read the weight back per room. End by computing, under `no_grad`, the loss against `y` and against the `(3000,)` price, printed side by side.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

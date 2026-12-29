# Lab 2: Price Every Listing on the Device

From [Tensor Operations and the Device Pattern](https://themadsaiyantist.com/curriculum/m4/s1/l2), Lesson 4.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `price_table.py`, write the device line first and print the device. Then:

- Build the `(2875, 2)` table of area and rooms and the vector of prices as float32 tensors, and move both through `.to(device)`.
- Print whether `.to(device)` on the table returns the same object.
- Build the weights `3000.0` for the area and `10000.0` for the rooms as a `(2, 1)` column created on the device, and set the bias to `50000.0`.
- Predict every price with one matrix product, and print the prediction's shape and its first three values as a flat vector.
- Print the shape of the prediction minus the price vector and say in a comment why it is wrong.
- Compute the residual with the right shape, print that shape, and print the mean squared residual in scientific notation with four decimals.
- Multiply the table by the weights converted to float64 inside a `try` and print the message.
- Take a flat view of the weights, set its first element to `3500.0` and print the weights as a flat vector.
- Subtract `500.0` from the weights in place and print the flat view.
- Print whether the table is contiguous, call `view(-1)` on it inside a `try`, print the message, and print the first four values of `reshape(-1)` instead.
- Finally ask the prediction for `.cuda()` inside a `try`, print the message, and print the first three predictions as a NumPy array through `.cpu().numpy()`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

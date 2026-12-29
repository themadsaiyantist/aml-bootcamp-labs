# Lab 1: The 32-Unit Network in a File

From [Saving and Loading Models](https://themadsaiyantist.com/curriculum/m4/s4/l3), Lesson 4.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `save32.py`:

- Build Lesson 4.3.1's 32-unit network with `network()` and take its state dict. Print each name with its shape, then the total count.
- Fit it with `early_stop` at a patience of 100 within 2,000 epochs at `optim.SGD` 0.1.
- Print the stopping epoch, the best epoch and the best validation loss, then the first three weights of the first unit from the dictionary taken before the fit.
- Save the state dict as `price_mlp32.pt`.

Then:

- Load the file into a fresh `network()` and print the report and the validation loss.
- Try loading the Theory's `price_mlp.pt` into the same network and print the message line by line.
- Write `Wrapped`, an `nn.Module` whose `__init__` keeps `network()` as `self.layers` and whose `forward` returns `self.layers(X)`, and print its state dict's names.
- Try loading `price_mlp32.pt` into it and print the message.
- Load the file into `wrapped.layers` instead, and print the report and the validation loss.

Finally write `predict32.py`. It loads `price_mlp32.pt` into a fresh `network()`, switches it to evaluation mode, and prints the report, the first three weights of the first unit, and the validation MAE and R². It does not touch the test rows.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```

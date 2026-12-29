# Lab 1: A Fault Anywhere in the Window

From [The Architecture Map and the Boundary](https://themadsaiyantist.com/curriculum/m5/s4/l3), Lesson 5.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A pump's vibration sensor sends windows of 64 readings, and each window holds one of three faults:

- a knock: five readings rising to 2.0 and falling back
- a judder: rising to 2.0 and swinging to -2.0
- a sag: falling to -2.0 and rising back

The recorded windows all caught the fault in their first 32 readings. In service the fault can arrive anywhere.

In `faults.py`, build the data from `torch.Generator().manual_seed(42)`. For each set of windows, draw in this order: noise of `0.3 * torch.randn(n, 1, 64)` → a label from `torch.randint(0, 3, ...)` → a start position per window. Then add the fault's five values from its start. Draw 3,000 fit windows and 1,000 check windows with starts from 0 to 27, then 1,000 moved windows with starts from 32 to 59. Print the fit windows' shape and their count per fault.

Write `run(name, model)`. It trains a model for 30 full-batch epochs of Adam at 0.01 with `nn.functional.cross_entropy` and switches it to evaluation mode. Then it prints the model's name, its accuracy on the check windows and on the moved windows to four decimals, and its parameter count.

Seed 42 before each of four models:

- a linear layer on the flattened window
- an `nn.Conv1d(1, 8, 5)` with a ReLU and a linear layer on its flattened maps
- the same convolution with `nn.AdaptiveMaxPool1d(1)` before its linear layer
- the same with `nn.AdaptiveAvgPool1d(1)`

Say which assumption each model makes and which one the problem needs.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

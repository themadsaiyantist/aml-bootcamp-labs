# Lab 1: A Narrower Network, and a Third Block

From [Building the CNN - Beat Your MLP](https://themadsaiyantist.com/curriculum/m5/s1/l3), Lesson 5.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `small_cnn.py`, write `small()`, which seeds 42 and returns `nn.Sequential(conv_block(1, 8), conv_block(8, 16), nn.Flatten(), nn.Linear(16 * 7 * 7, 10))`. Trace one batch from `train_loader` through it, printing each layer's class name, output shape and parameter count, then the total. Add a third block, `conv_block(16, 32)`, after the second while keeping the head at `nn.Linear(16 * 7 * 7, 10)`, and print the error the batch raises. Say in a comment what the head should be built with and why.

Then train `small()` for three epochs with `train_epoch`, Adam at 0.001 and the subtitle's best-epoch copy, printing each epoch's training loss, validation accuracy and seconds, then the best epoch and its accuracy. Say in a comment how it compares with the CNN's 0.9077 and the fully connected network's 0.8725, and how its parameter count compares with theirs.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

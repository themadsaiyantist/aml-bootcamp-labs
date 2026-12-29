# Lab 2: Checkpoints on the Memorized Slice

From [Saving and Loading Models](https://themadsaiyantist.com/curriculum/m4/s4/l3), Lesson 4.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `slice_checkpoints.py`, fit `network(512)` at `optim.SGD` 0.1 for 3,000 epochs on `X_slice` and `y_slice`, the 200 fit rows `slice_loop.py` exports. Keep every epoch's validation loss in a list. At every epoch, save a checkpoint of the epoch, the validation loss, the model and the optimizer as `slice_latest.pt`. Save the same checkpoint as `slice_best.pt` whenever the validation loss sets a new low.

After the loop:

- For each file, print:
  - its name
  - its stored epoch and validation loss
  - the validation loss of a fresh `network(512)` loaded from it
  - that network's validation MAE in whole units
- Print the ratio of the two recomputed losses.
- Resume a fresh network and optimizer from `slice_best.pt` for 100 epochs with `slice_loop`'s `fit`. Print whether the resumed validation losses equal the original run's from the epoch after the best, and print the last of them.
- Finish by saving the resumed network whole and loading the file with the default `torch.load`. Print the exception's class name and the line of its message that names the class it refused.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

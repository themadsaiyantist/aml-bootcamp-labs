# Lab 2: The Loop at 32, Read Right

From [Dataset and DataLoader - Mini-Batches](https://themadsaiyantist.com/curriculum/m4/s3/l3), Lesson 4.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `loop32.py`, build one optimizer before any clock starts. Then run the restructured loop at a batch size of 32 for 30 epochs, from a seeded network and a loader seeded 42, timed with `time.perf_counter()`. Keep the epoch's training loss in evaluation mode, the validation loss, the MAE and every batch's loss. Print:

- the three per-epoch numbers at epochs 1, 10 and 30
- the epoch of the lowest validation loss, with that loss and its MAE
- the number of batch losses
- the last batch's loss beside the last epoch's training loss
- the first five and the last batch losses of epoch 30, with their smallest, largest, mean and `np.std`
- the updates and seconds of the run

Draw the batch losses against the update number. Place the epoch's training and validation losses at the end of each epoch. That makes three labelled lines on one log-scaled Axes, saved as `batch32_curve.png`. Print how many lines the Axes holds, how many points each has, and the epoch at which the validation line is lowest. Then time 500 full-batch epochs from a fresh seeded network and print its validation loss, MAE, updates and seconds. Finish with the 30-epoch loop at 32 on generators seeded 0 and 1, printing each run's validation loss and MAE. Say in a comment what the three runs at 32 and the full batch agree on.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

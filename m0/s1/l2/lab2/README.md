# Lab 2: Saving Process State

From [Memory vs Storage - Where Your Data Lives and What a Crash Destroys](https://themadsaiyantist.com/curriculum/m0/s1/l2), Lesson 0.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Covers the second half (Memory vs Storage Distinction, Process State, Crash).
Write `progress.py` that:

- holds in-RAM state (`epoch` and `total`) over the dataset `[5, 10, 15, 20]`
- prints the state at each epoch
- **after** the loop, writes the final `epoch,total` to `progress.txt`

End the script by printing one sentence stating which part of the run survives the process ending and which part does not.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

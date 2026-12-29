# Lab 1: Batches of 32, Counted and Read Back

From [Dataset and DataLoader - Mini-Batches](https://themadsaiyantist.com/curriculum/m4/s3/l3), Lesson 4.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `batches32.py`, on the table `prep_net.py` builds:

- Print the batches an epoch holds at a batch size of 32 and the size of the last one, by arithmetic.
- Build the `TensorDataset` and a loader over it at 32 with `shuffle=True` and a generator seeded 42, then print `len(loader)`, the first three batch sizes, the last one and their sum.
- Build the indexed dataset with a third tensor of row numbers and a loader like the first, and run one epoch. Print how many batches equal their slices of `X_fit` and `y_fit`, how many batches there were, and whether the row numbers of the epoch sorted are every row once.
- Build two loaders from generators seeded 7, then print the first three row numbers each opens on, then the first three the first loader's second epoch opens on.
- Print how many batches a `drop_last=True` loader at 32 holds and how many rows they cover.

Then write one epoch by hand at 32 with `torch.randperm` from a generator seeded 42, counting its updates. Print the count, the last slice's size, and the validation loss and MAE after it. Run 54 full-batch epochs from a fresh seeded network and print the same two numbers. Say in a comment which comparison each pair of numbers answers.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

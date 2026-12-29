# Lab 1: A Config, Two Ways to Look Up, and a Tally

From [Dictionaries and Sets - Lookup, Uniqueness, and Membership](https://themadsaiyantist.com/curriculum/m1/s4/l3), Lesson 1.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Create a dictionary `config` holding `"epochs": 10`, `"lr": 0.01` and `"optimizer": "sgd"`. Overwrite `"epochs"` to `25`, add `"batch_size": 64`, then print the dictionary, the value of `"lr"` and the number of entries.

Then, given `metrics = {"accuracy": 0.92, "f1": 0.88}`, read `"accuracy"` with `[]` and `"precision"` with `.get()` defaulting to `0.0`, and print both. Add a commented-out `[]` read of `"precision"` naming the exact error it would raise, then print `.get("precision")` with no default and comment on why that value is dangerous in arithmetic.

Finally, given `labels = ["spam", "ham", "spam", "eggs", "ham", "spam"]`, build a `counts` dictionary of frequencies with the `.get(key, 0) + 1` idiom and print it. Print `3 in counts` and `3 in counts.values()` with a comment on why they differ, then scan `counts.items()` to print the most frequent label with its count, without sorting anything.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

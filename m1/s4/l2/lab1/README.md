# Lab 1: Build Fixed Records, Then Try to Break One

From [Tuples, Immutability, and Unpacking](https://themadsaiyantist.com/curriculum/m1/s4/l2), Lesson 1.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Create a tuple `coord` for the point `(4, 9)`, a one-item tuple `single` holding just `42`, and a three-field record `sample` holding `"versicolor"`, `6.4` and `True`. Print `type(single)` to prove it is a tuple rather than an integer, then print the first and last fields of `sample` by indexing and print `len(sample)`.

Then, starting from `config = (10, 0.01, 32)`, write two commented-out lines that would each fail, one reassigning `config[0]` and one calling `config.append(64)`, and name the exact error each would raise in a comment beside it. Build a NEW tuple `config2` that is `config` with `64` added, print both, and show `config` is unchanged.

Finally, given `mixed = ("a", [1, 2])`, append `3` to the inner list and print `mixed`. Add a comment explaining why that is allowed when the two lines above are not.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

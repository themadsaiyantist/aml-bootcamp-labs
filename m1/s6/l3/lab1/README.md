# Lab 1: Guard the Door, Assert the Invariant, Fail Early

From [Defensive Code and Systematic Debugging](https://themadsaiyantist.com/curriculum/m1/s6/l3), Lesson 1.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Write `percent(part, whole)` returning `part / whole * 100`. Guard it:

- A `whole` of zero raises `ValueError`.
- A non-numeric argument raises `TypeError`.
- Each message names the requirement and what was received.

Test it on `(3, 4)`, `(1, 0)` and `("a", 4)`. Catch the two failures so the script survives, and print each message.

Then write two functions, each with the identical assertion that the merged length equals `len(a) + len(b)`:

- `merge_halves(a, b)` returning `a + b`.
- `buggy_merge(a, b)` returning `a + b[1:]`.

Run both, catching the second. Add a comment saying why an assertion is right here and a `raise` would not be.

Finally write `start_run(config)` that fails fast. It checks that `"epochs"` is present and positive and that `"lr"` is present and strictly between 0 and 1, and only then prints `run started`. Demonstrate one valid config and two distinct invalid ones.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```

# Lab 2: A Seeded Synthetic Batch, Laid Out as a Table

From [Installing NumPy, the ndarray and Generating Arrays](https://themadsaiyantist.com/curriculum/m2/s2/l1), Lesson 2.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Build every array below in code.

With one Generator seeded `2026`, draw:

- six room counts from 1 to 5 inclusive
- six areas from a normal distribution centered on `85` with spread `15`
- six ages spread evenly from `0` up to `50`

Print each draw.

Build a second Generator with the same seed, draw the room counts again, and print whether that draw equals the first one. Then draw room counts once more from the first Generator, print whether this draw equals the first one, and add a comment explaining the two answers.

Build the decades `1980` to `2020` inclusive with `np.arange`, and five price thresholds from `200000` to `600000` inclusive with `np.linspace`.

Finally, the twelve numbers below are `area_sqm`, `rooms` and `age` of four listings, one listing after another. Turn them into a table with one row per listing, letting NumPy work out the number of rows. Print the table and its shape. Then flatten it back and print its shape.

```python
values = [88.0, 3, 31, 142.5, 5, 6, 59.5, 2, 44, 101.0, 4, 17]
```

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
python step3.py
```

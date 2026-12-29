# Lab 1: Correct Each Source, Then Measure Each Listing

From [Broadcasting](https://themadsaiyantist.com/curriculum/m2/s2/l4), Lesson 2.2.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Here are five listings, each with three estimates in thousands from an agent, the tax office and an online service, along with the lesson's three offsets and the five sale prices:

```python
import numpy as np

est5 = np.array([[280, 255, 300],
                 [350, 310, 372],
                 [199, 180, 215],
                 [460, 400, 480],
                 [315, 290, 330]])
offset = np.array([10, -20, 15])
price5 = np.array([276, 340, 205, 450, 318])
```

Do these in order:

- Compute the offset-corrected estimates and each source's error on each listing. Beside each line, write the shape you expect before you run it.
- Print both results with their shapes.
- Name in a comment the source that misses by the most on the fourth listing.
- Last, try the sale prices as they come, `est5 - price5`, inside `try` and `except ValueError`, and print the message.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
